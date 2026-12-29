"""Kocaeli Radar 3D SİNEMATİK haber videosu üretici (1080x1920, 30 fps, sesli, fon müzikli).

KULLANICI KARARI (27.12.2026): "Bundan sonraki tüm Reels'leri, tüm haberleri bu tarzda yap."
Tüm Reels videoları (son dakika, sabah haberleri, spor, savunma, devlet kararı, teknoloji, özel gün)
bu araçla üretilir. tools/news.py yalnızca bu araç hata verirse YEDEK olarak kullanılır.
Ayrıntılı kurallar: state/video-stili.md

Kullanım:  python3 tools/news3d/news3d.py haber3d.json
Gerekenler: Chromium + Playwright (ortamda kurulu; Node'dan `require('playwright')`), ffmpeg, numpy.
Süre: ~0,85 sn/kare, 2 paralel tarayıcı -> 25 sn'lik video ≈ 6-8 dk.

haber3d.json şeması:
{
  "out": "v/2026-12-27-sondakika-d100-kaza.mp4",
  "set": "road | fire | city | stadium | studio",       # 3D dünya (aşağıdaki eşleştirme)
  "event": {"type": "crash|traffic|closed|none" (road) | "outage|flood|none" (city),
            "at": [x,0,z], "r": 260},                     # city: kesinti bölgesi (isteğe bağlı)
  "event_scene": 1, "event_frac": 0.6,                    # olay anı = o sahnenin %60'ı (varsayılan)
  "weather": {"rain": true, "storm": false, "snow": false, "flood": false},
  "tod": "night | day",                                   # city için
  "variant": "ai | defense | economy | info",             # studio için
  "studio_label": "YAPAY ZEKÂ", "bars": [0.4,0.6,0.8,1],   # studio
  "score_board": "GALATASARAY 1-0 ASTON VILLA", "celebrate": true,   # stadium
  "sign": ["İSTANBUL", "GEBZE  18 km"],                   # road: yön tabelası
  "category": "SON DAKİKA", "headline": "D-100'DE ZİNCİRLEME KAZA", "location": "D-100 · İSTANBUL YÖNÜ",
  "ticker": "kayan şerit metni", "ticker_label": "SON DAKİKA", "source": "Kaynak: AA",
  "temsili": true,                                        # TEMSİLİ CANLANDIRMA etiketi (olay canlandırılıyorsa true)
  "live_label": "CANLI",                                  # spor/özel günde ör. "GÜNDEM"
  "cover": {"big": "SON DAKİKA", "big_color": "red|yellow|white|green", "sub": "D-100'DE ZİNCİRLEME KAZA", "sub_style": "yellow|red"},
  "scenes": [
    {"wav": "/yol/s1.wav", "narr": "Altyazı metni (rakamlar rakam)", "words": [Speko transcribe words],
     "shot": "(isteğe bağlı) set'in çekim adı", "card": {"title": "NET ASGARİ ÜCRET", "value": "36.521 TL", "sub": "1 Ocak 2027'den itibaren"}}
  ],
  "outro_wav": "/yol/cta.wav"
}
Çekim adları: road: aerial, ground, orbit, high, side | fire: aerial, close, orbit, high |
city: aerial, street, orbit, coast, high | stadium: aerial, board, pitch, stands, goal | studio: hero, low, orbit, top.
Verilmezse set'in sırası kullanılır (road: aerial→ground(olay)→orbit→high).
"card": sayı/skor/saat gibi ana bilgiyi ekranın ortasında cam panelde gösterir; sayılar sıfırdan sayar
("count": false ile kapatılır). Skor, saat, tutar gibi değerler KAYNAKTAKİYLE BİREBİR yazılır.
"""
import json, os, re, sys, wave, subprocess, shutil, tempfile, socket, time, glob, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
import news  # noqa: E402  (ses yardımcıları: wav_read, word_times, music, _speech_eq, _movavg, whoosh)
import sounds  # noqa: E402

SR = news.SR
FPS = 30


def _fit(x, n):
    x = np.asarray(x, float)
    if x.ndim > 1:
        x = x.mean(1)
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def build_timeline(S):
    clips = [news.wav_read(sc["wav"]) for sc in S["scenes"]]
    t = 0.0
    scenes, words = [], []
    for i, (sc, c) in enumerate(zip(S["scenes"], clips)):
        off = 0.25 if i == 0 else 0.12
        dur = max(3.0, len(c) / SR + off + 0.4)
        scenes.append({"t0": round(t, 3), "t1": round(t + dur, 3), "shot": sc.get("shot"), "card": sc.get("card"),
                       **{k: sc[k] for k in ("gorsel", "dk", "v", "o") if sc.get(k) is not None}, "voff": t + off})
        narr = (sc.get("narr") or "").split()
        stt = sc.get("words") or []
        tm = news.word_times(narr, stt) if narr and stt else None
        if tm:
            for w, (a, b) in zip(narr, tm):
                words.append({"text": w, "t0": round(t + off + a, 3), "t1": round(t + off + b, 3)})
        elif stt:
            for w in stt:
                words.append({"text": w["text"], "t0": round(t + off + w["start_ms"] / 1000, 3), "t1": round(t + off + w["end_ms"] / 1000, 3)})
        elif narr:  # zaman damgası yoksa harf sayısına göre dağıt
            tot = sum(len(w) for w in narr) or 1
            a = t + off
            span = len(c) / SR
            for w in narr:
                d = span * len(w) / tot
                words.append({"text": w, "t0": round(a, 3), "t1": round(a + d, 3)}); a += d
        t += dur
    cta = news.wav_read(S["outro_wav"]) if S.get("outro_wav") else None
    od = max(3.6, (len(cta) / SR + 0.9) if cta is not None else 0)
    outro = {"t0": round(t, 3), "t1": round(t + od, 3), "voff": t + 0.25}
    return clips, cta, scenes, words, outro, t + od


def event_time(S, scenes):
    if "event_t" in S:
        return float(S["event_t"])
    st = S.get("set", "city")
    if st == "fire":
        return 0.0
    i = min(S.get("event_scene", 1), len(scenes) - 1)
    frac = S.get("event_frac", 0.6 if st == "road" else 0.35)
    if st == "road" and (S.get("event") or {}).get("type") == "closed":
        frac = S.get("event_frac", 0.1)
    return scenes[i]["t0"] + frac * (scenes[i]["t1"] - scenes[i]["t0"])


def mix_audio(S, clips, cta, scenes, outro, T, ev_t, path):
    n = int(T * SR) + 1
    t = np.arange(n) / SR
    voice = np.zeros(n)
    for c, sc in zip(clips, scenes):
        i = int(sc["voff"] * SR); voice[i:i + len(c)] += c[:n - i]
    if cta is not None:
        i = int(outro["voff"] * SR); voice[i:i + len(cta)] += cta[:n - i]
    voice = news._speech_eq(voice)
    venv = news._movavg(np.abs(voice), 2205)
    gate = news._movavg(np.clip(venv / (venv.max() * 0.08 + 1e-9), 0, 1), int(SR * 0.35))
    duck = 1 - news.DUCK_DEPTH * np.clip(gate * 1.5, 0, 1)
    music = news._speech_eq(_fit(news.music(T), n)) * news.MUSIC_GAIN * duck
    rng = np.random.default_rng(7)
    amb = np.zeros(n)
    W = S.get("weather") or {}
    st = S.get("set", "city")
    ev = (S.get("event") or {}).get("type", "none")

    def norm(x):
        x = _fit(x, n); return x / (np.abs(x).max() + 1e-9)
    if W.get("rain") or W.get("flood"):
        amb += norm(sounds.rain(T, heavy=True, thunder=bool(W.get("storm")))) * 0.10
    if W.get("snow") or W.get("storm"):
        amb += norm(sounds.wind(T)) * 0.07
    if st == "city" and not (W.get("rain") or W.get("snow")):
        hum = np.convolve(rng.standard_normal(n), np.ones(400) / 400, "same"); amb += hum / (np.abs(hum).max() + 1e-9) * 0.05
    if st == "stadium":
        cr = np.convolve(rng.standard_normal(n), np.ones(30) / 30, "same"); cr /= np.abs(cr).max() + 1e-9
        amb += cr * (0.05 + 0.04 * (np.sin(2 * np.pi * 0.13 * t) > 0.6))
    if st == "fire":
        cr = np.zeros(n)
        for i in rng.integers(0, n - 2000, int(T * 60)):
            cr[i:i + 400] += rng.standard_normal(400) * np.exp(-np.arange(400) / 60) * rng.uniform(.2, 1)
        amb += cr / (np.abs(cr).max() + 1e-9) * 0.12 + norm(sounds.wind(T)) * 0.05
    sfx = np.zeros(n)

    def burst(at, dur, decay, amp):
        i = int(at * SR); k = min(int(dur * SR), n - i)
        if k > 0:
            sfx[i:i + k] += rng.standard_normal(k) * np.exp(-np.arange(k) / (decay * SR)) * amp

    def thump(at, a):
        i = int(at * SR); k = min(int(.5 * SR), n - i)
        if k > 0:
            sfx[i:i + k] += a * np.sin(2 * np.pi * 55 * np.arange(k) / SR) * np.exp(-np.arange(k) / (0.09 * SR))
    if st == "road" and ev == "crash":
        i0, i1 = int((ev_t - .65) * SR), int(ev_t * SR); tt = np.arange(i1 - i0) / SR
        sfx[i0:i1] += (np.sin(2 * np.pi * (1800 + 300 * np.sin(2 * np.pi * 9 * tt)) * tt) * np.clip(tt / .2, 0, 1) * .35 + rng.standard_normal(i1 - i0) * .08) * .7
        for at, a in [(ev_t, 1.0), (ev_t + .6, .8)]:
            burst(at, 1.2, .12, .35 * a); thump(at, .6 * a)
    if (st == "road" and ev in ("crash", "closed")) or st == "fire":
        s0 = ev_t + (0.9 if st == "road" else 1.0)
        sir = np.where(t > s0, np.sin(2 * np.pi * np.cumsum(650 + 300 * (np.sin(2 * np.pi * 0.9 * t) > 0)) / SR), 0)
        sir *= np.clip((t - s0) / 3, 0, 1) * np.where(t < outro["t0"], 1, np.clip(1 - (t - outro["t0"]) / 1.5, 0, 1))
        sfx += sir * 0.05 * duck
    for sc in scenes[1:] + [outro]:
        wz = news.whoosh(int(sc["t0"] * 10)); i = max(0, int((sc["t0"] - .25) * SR)); k = min(len(wz), n - i)
        sfx[i:i + k] += wz[:k] * 0.35
    fade = np.minimum(1, np.minimum(t / 0.2, (T - t) / 0.6))
    mix = (voice * 0.95 + music + (amb * (0.55 + 0.45 * (1 - np.clip(gate, 0, 1))) + sfx) * fade)
    raw = path + ".raw.wav"
    sounds.save(mix, raw)
    # -14 LUFS hedef (kural: -16..-12), tepe < -1 dBFS
    def lufs(p):
        o = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = [l for l in o.splitlines() if l.strip().startswith("I:")]
        P = [l for l in o.splitlines() if l.strip().startswith("Peak:")]
        return float(I[-1].split()[1]), float(P[-1].split()[1])
    g = 0.0
    for _ in range(4):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                        f"acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume={g:.2f}dB,alimiter=limit=0.7:level=false",
                        "-ar", "44100", path], check=True)
        I, P = lufs(path)
        if abs(I + 14) <= 0.4:
            break
        g += (-14 - I)
    os.remove(raw)
    return I, P


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def main(spec_path, workers=2):
    S = json.load(open(spec_path, encoding="utf-8"))
    out = S["out"] if os.path.isabs(S["out"]) else os.path.join(ROOT, S["out"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    clips, cta, scenes, words, outro, T = build_timeline(S)
    ev_t = event_time(S, scenes)
    spec = {k: S.get(k) for k in ["set", "event", "weather", "tod", "variant", "studio_label", "bars", "score_board", "celebrate", "sign",
                                    "category", "headline", "location", "ticker", "ticker_label", "source", "temsili", "live_label", "cover", "bloom", "ilceler"] if S.get(k) is not None}
    spec.update({"scenes": [{k: v for k, v in s.items() if k != "voff"} for s in scenes], "words": words,
                 "outro": {"t0": outro["t0"], "t1": outro["t1"]}, "event_t": ev_t, "total": T})
    work = tempfile.mkdtemp(prefix="news3d_")
    job = f"_job_{os.getpid()}.html"
    html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*SPEC*/null", json.dumps(spec, ensure_ascii=False))
    open(os.path.join(HERE, job), "w", encoding="utf-8").write(html)
    wav = os.path.join(work, "mix.wav")
    I, P = mix_audio(S, clips, cta, scenes, outro, T, ev_t, wav)
    print(f"ses: {I:.1f} LUFS, tepe {P:.1f} dBFS, süre {T:.1f} sn")
    port = free_port()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"], cwd=TOOLS, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.0)
    url = f"http://127.0.0.1:{port}/news3d/{job}"
    N = int(round(T * FPS))
    frames = os.path.join(work, "f"); os.makedirs(frames)
    marks = [0.0] + [(s["t0"] + s["t1"]) / 2 for s in scenes] + [ev_t + 0.15, (outro["t0"] + outro["t1"]) / 2]
    preview = os.environ.get("NEWS3D_PREVIEW") == "1"
    env = dict(os.environ)
    try:
        npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        env["NODE_PATH"] = npm_root + (":" + env["NODE_PATH"] if env.get("NODE_PATH") else "")
    except Exception:
        pass
    t0 = time.time()
    try:
        if preview:  # yalnızca kontrol kareleri (hızlı deneme)
            idx = ",".join(str(min(N - 1, int(m * FPS))) for m in marks) + ","
            subprocess.run(["node", os.path.join(HERE, "render.js"), url, str(FPS), frames, idx, "0"], env=env)
            print("ÖNİZLEME kareleri:", frames); return
        bounds = [round(N * k / workers) for k in range(workers + 1)]
        procs = [subprocess.Popen(["node", os.path.join(HERE, "render.js"), url, str(FPS), frames, str(bounds[k]), str(bounds[k + 1])], env=env)
                 for k in range(workers)]
        while any(p.poll() is None for p in procs):
            time.sleep(15)
            print(f"  kare {len(os.listdir(frames))}/{N}  ({time.time() - t0:.0f} sn)", flush=True)
        if any(p.returncode for p in procs) or len(os.listdir(frames)) < N:
            sys.exit("HATA: kare çizimi başarısız (yukarıdaki PAGEERROR/ERR satırına bakın). Yedek: tools/news.py")
    finally:
        srv.terminate()
        try:
            os.remove(os.path.join(HERE, job))
        except OSError:
            pass
    tmp = out + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg"), "-i", wav,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    qc = os.path.join(work, "qc"); os.makedirs(qc)
    for k, m in enumerate(marks):
        shutil.copy(os.path.join(frames, f"f{min(N - 1, int(m * FPS)):05d}.jpg"), os.path.join(qc, f"qc{k:02d}_{m:.1f}s.jpg"))
    shutil.rmtree(frames)
    print(f"TAMAM: {out}  ({T:.1f} sn, {N} kare, {(time.time() - t0) / 60:.1f} dk)")
    print(f"Kalite kontrol kareleri (Read ile bak): {qc}")


# ---- KONUYA GÖRE GÖRSEL (kullanıcı 29.12.2026: "her haberde konusu ne ise görseli onun üzerinden yap") ----
# (konu, kelime kökleri). Konular tools/news3d/konular.js içinde. Metin küçük harfe çevrilip kök aranır; başlık 3, anlatım 1 puan.
KONU = [
    ("kart", r"kocaelikart|ulaşım kart|vize|kart(ı|ınız)? okut|biniş|abonman|akbil"),
    ("tunel", r"tünel|\btbm\b|metro|körfezray|kazı(ldı|lıyor)|istasyon inşa"),
    ("tramvay", r"tramvay|akçaray|raylı|\btren|\byht\b|banliyö"),
    ("otobus", r"otobüs|\bhat(tı|lar|tın)?\b|sefer|durak|minibüs|dolmuş|toplu taşıma|ulaşımpark|otogar"),
    ("yolcalismasi", r"yol çalış|asfalt|yol yapım|kaldırım|bakım onarım|şerit daral|kavşak|altyapı çalış|köprülü"),
    ("gemi", r"feribot|vapur|deniz otobüs|körfez hattı|deniz(de|e|i)?\b|iskele(si|den)?\b|tekne|yat\b"),
    ("liman", r"\bliman|konteyner|ihracat|ithalat|gümrük"),
    ("akaryakit", r"akaryakıt|benzin|motorin|mazot|\blpg\b|otogaz"),
    ("okul", r"okul|öğrenci|öğretmen|eğitim|\bders|sınav|\blgs\b|\byks\b|karne|yarıyıl|üniversite|kreş"),
    ("hastane", r"hastane|sağlık|ambulans|doktor|hekim|acil servis|hasta(lar)?\b|grip|nöbetçi|randevu"),
    ("baraj", r"baraj|yuvacık|namazgah|doluluk"),
    ("su", r"su kesinti|\bisu\b|içme suyu|susuz|sular|su fatura|su arıza|\bmusluk"),
    ("dogalgaz", r"doğalgaz|izgaz|kombi"),
    ("elektrik", r"elektrik|sedaş|enerji nakil|trafo"),
    ("kar", r"\bkar\b|kar yağ|karla|kayak|kartepe'?(de|ye) kar|buzlanma|\bdon\b|tipi"),
    ("yagmur", r"yağmur|yağış(lı|\b)|sağanak|sel\b|su baskın|gök gürült"),
    ("ruzgar", r"fırtına|rüzgar|rüzgâr|lodos|poyraz"),
    ("gunes", r"güneşli|sıcak hava|sıcaklık|hava durumu|yağış yok|açık hava"),
    ("deprem", r"deprem|\bafad\b|kandilli|artçı|sarsıntı"),
    ("lokanta", r"lokanta|restoran|kafe|pastane|fırın|sahte içki|içki|hijyen|yemek|ekmek"),
    ("market", r"market|alışveriş|fahiş|gıda|etiket|pazar(ı|da|yeri)\b|enflasyon|zabıta|ürün"),
    ("polis", r"polis|emniyet|jandarma|güvenlik|devriye|denetim|asayiş|trafik ekip|ekip artı|tedbir|radar cez|trafik ceza"),
    ("adalet", r"mahkeme|dava|adliye|yargı|hukuk|ceza kesil"),
    ("para", r"ücret|maaş|zam(mı|lı|lan)?\b|\btl\b|lira|destek|ödeme|emekli|vergi|harç|prim|bütçe|kredi|altın|dolar|euro|\bfiyat|tarife"),
    ("telefon", r"uygulama|e-devlet|internet|online|mobil|dolandır|\bsms\b|telefon|başvuru|profil(de|imiz)|çevrim ?içi|\b1(86|12|53|85|87)\b"),
    ("belge", r"karar|resmî? gazete|yönetmelik|genelge|imza|protokol|ihale|onayla|ruhsat|belge|kayıt|yasak"),
    ("insaat", r"inşaat|konut|toki|kentsel dönüşüm|bina|temel at|proje|yapım|kira\b"),
    ("fabrika", r"fabrika|sanayi|\bosb\b|üretim|istihdam|işçi|işveren|personel alım|tesis|yatırım"),
    ("etkinlik", r"konser|festival|etkinlik|sahne|gösteri|kutlama|tiyatro|sinema|fuar|yılbaşı gece"),
    ("tarim", r"tarım|çiftçi|hasat|köy|sera\b|üretici|hayvancı|fındık"),
    ("cevre", r"park\b|ağaç|fidan|çevre|orman|geri dönüşüm|temizlik|\bçöp|yeşil alan|piknik"),
    ("takvim", r"son (gün|tarih|başvuru)|tarihe kadar|\d+ (ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)|tatil|takvim|itibaren"),
    ("resmi", r"valilik|vali\b|belediye|büyükşehir|bakanlı|kaymakam|meclis|devlet|başkan"),
    ("ev", r"\bev(ler|de|i)?\b|mahalle|sokak|konutlarda"),
    ("duyuru", r"duyuru|uyarı|dikkat|açıkla(ndı|ma)"),
]
ANIM_KONU = {"fuel": "akaryakit", "price": "market", "coins": "para", "bus": "otobus", "tram": "tramvay", "school": "okul", "water": "su",
             "football": "stadyum", "cones": "yolcalismasi", "wind": "ruzgar", "snow": "kar", "calendar": "takvim", "megaphone": "duyuru",
             "quake": "deprem", "house": "insaat", "hospital": "hastane", "factory": "fabrika", "ship": "gemi", "thermo": "gunes"}
ILCE = ["İzmit", "Gebze", "Darıca", "Çayırova", "Dilovası", "Körfez", "Derince", "Gölcük", "Karamürsel", "Kandıra", "Başiskele", "Kartepe"]
AY = "OCAK ŞUBAT MART NİSAN MAYIS HAZİRAN TEMMUZ AĞUSTOS EYLÜL EKİM KASIM ARALIK".split()
ESKI_DUNYA = {"kaza", "trafik", "yolkapali", "yangin", "sehir", "stadyum", "savunma", "yapayzeka"}


def kisalt(t, n):  # kelime ortasından kesme
    return t if len(t) <= n else t[:n + 1].rsplit(" ", 1)[0].rstrip(" ·-,")


def kucuk(t):
    return (t or "").replace("İ", "i").replace("I", "ı").lower().replace("i̇", "i")


def konu_puan(bas, narr):
    import re
    b, n = kucuk(bas), kucuk(narr)
    p = {k: 3 * len(re.findall(rx, b)) + len(re.findall(rx, n)) for k, rx in KONU}
    return {k: v for k, v in p.items() if v}


def ilce_bul(t):
    import re
    t = " " + kucuk(t)
    return [i for i in ILCE if re.search(r"\b" + kucuk(i) + (r"(?!ray| hattı| köprü)(?='|\b)" if i == "Körfez" else r"(?='|\b)"), t)]


def ilce_geo():
    fs = json.load(open(os.path.join(TOOLS, "assets", "tr-districts-marmara.json"), encoding="utf-8"))["features"]
    out = []
    for f in fs:
        ad = f["properties"]["name"]
        if ad not in ILCE:
            continue
        g = f["geometry"]
        ps = [g["coordinates"][0]] if g["type"] == "Polygon" else [c[0] for c in g["coordinates"]]
        ps = [[[round(a, 4), round(b, 4)] for a, b in r] for r in ps if len(r) > 8]
        big = max(ps, key=len)
        x0, x1 = min(a for a, _ in big), max(a for a, _ in big)
        y0, y1 = min(b for _, b in big), max(b for _, b in big)
        out.append({"ad": ad, "p": ps, "c": [round((x0 + x1) / 2, 4), round((y0 + y1) / 2, 4)]})
    return out


def gorsel_ata(S, out):
    """Her sahneye KENDİ konusuna uygun 3D mekân atar. Öncelik: sahnedeki "gorsel" > sim > anim > metindeki konu > haberin genel konusu.
    Aynı konu art arda gelirse kamera açısı değişir; üst üste 2'den fazla aynı mekân kullanılmaz (yedek konu ya da ilçe haritası)."""
    import re, zlib
    sc = S["scenes"]
    cat = S.get("category") or ""
    kes = bool(re.search(r"kesinti", kucuk(cat + " " + " ".join((x.get("big") or "") + " " + (x.get("sub") or "") for x in sc))))
    genel = {}
    for x in sc:
        for k, v in konu_puan((x.get("big") or "") + " . " + (x.get("sub") or ""), x.get("narr")).items():
            genel[k] = genel.get(k, 0) + v
    for k, v in konu_puan(cat, "").items():
        genel[k] = genel.get(k, 0) + v
    tohum = zlib.crc32(str(S.get("out", "")).encode())
    say, onceki = {}, None
    ana = out.get("set")
    for i, (x, d) in enumerate(zip(sc, out["scenes"])):
        bas = (x.get("big") or "") + " . " + (x.get("sub") or "")
        tum = bas + " . " + (x.get("narr") or "")
        o = {}
        sm = x.get("sim") or []
        sm = [m for m in (sm if isinstance(sm, list) else [sm]) if isinstance(m, dict)]
        an = x.get("anim") or []
        an = [a for a in (an if isinstance(an, list) else [an]) if isinstance(a, dict)]
        p = konu_puan(bas, x.get("narr"))
        aday = []
        if x.get("gorsel"):
            aday.append(x["gorsel"])
        for m in sm:
            t = m.get("type")
            if t == "crash": aday.append("kaza")
            elif t == "road": aday.append("yolkapali" if m.get("status") == "closed" else "trafik")
            elif t == "fire": aday.append("yangin")
            elif t == "rain": aday.append("yagmur")
        if ana == "stadium": aday.append("stadyum")
        if out.get("variant") == "defense": aday.append("savunma")
        if out.get("variant") == "ai": aday.append("yapayzeka")
        for a in an:
            t = a.get("type")
            k = ANIM_KONU.get(t)
            # genel simgeler (takvim, megafon, fiyat) başlıkta daha belirgin konu varsa arkada kalır
            if k and not (t in ("calendar", "megaphone", "price", "coins") and any(v >= 3 and q not in ("takvim", "duyuru", "resmi", "ev") for q, v in p.items())):
                aday.append(k)
        genelk = {"takvim": .6, "duyuru": .4, "resmi": .7, "ev": .4, "para": .9, "belge": .8, "telefon": .9}
        aday += [k for k, v in sorted(p.items(), key=lambda q: -(q[1] + .3 * min(genel.get(q[0], 0), 6)) * genelk.get(q[0], 1))]
        aday += [k for k, v in sorted(genel.items(), key=lambda q: -q[1] * genelk.get(q[0], 1))][:4]
        ilc = ilce_bul(tum)
        if kes and not x.get("gorsel"):  # planlı kesinti: her sahne ayrı mekân
            tur = "su" if re.search(r"\bsu\b|\bisu\b", kucuk(tum + cat)) else "dogalgaz" if re.search(r"doğalgaz|izgaz", kucuk(tum + cat)) else "elektrik"
            if re.search(r"profil|liste|arıza|\b1(86|85|87)\b", kucuk(bas)): aday = ["telefon", tur]
            elif i == 0: aday = [[tur, "ev", "harita"][(tohum // 7) % 3] if tur == "elektrik" else tur, tur]
            elif ilc: aday = ["harita" if onceki != "harita" else "ev" if tur == "elektrik" else tur, tur, "ev"]
            else: aday = ["ev" if tur == "elektrik" else tur, tur, "harita"]
        if ilc and i > 0 and not aday: aday.append("harita")
        aday += ["harita", "duyuru"]
        g = aday[0]
        if not x.get("gorsel") and g not in ESKI_DUNYA:  # mekân tekrarını önle
            for k in aday:
                if k != onceki and say.get(k, 0) < 2: g = k; break
        if g in ("elektrik", "su", "dogalgaz", "ev") and kes: o["kesinti"] = True
        if g == "ev" and not kes: o["night"] = True
        if g == "harita": o["ilce"] = ilc or ilce_bul(" ".join((q.get("big") or "") + " " + (q.get("narr") or "") for q in sc))
        if g == "takvim":
            m = re.search(r"(\d{1,2}) (ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)", kucuk(tum)) or \
                re.search(r"(\d{1,2}) (ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)", kucuk(" ".join((q.get("big") or "") + " " + (q.get("sub") or "") + " " + (q.get("narr") or "") for q in sc)))
            if m: o["gun"], o["ay"] = m.group(1), AY["ocak şubat mart nisan mayıs haziran temmuz ağustos eylül ekim kasım aralık".split().index(m.group(2))]
            elif not x.get("gorsel"): g = next((k for k in aday if k != "takvim"), "duyuru")  # tarihsiz takvim yanlış gün gösterir
        if g == "para":
            m = re.search(r"%\s?\d+(?:[.,]\d+)?|\d[\d.]*(?:,\d+)?\s?(?:TL|₺|LİRA)", x.get("big") or "")
            if m: o["deger"] = m.group(0)
        if g == "baraj":
            m = re.search(r"%\s?\d+(?:[.,]\d+)?", tum)
            if m: o["deger"] = m.group(0).replace(" ", "")
        if g == "akaryakit":
            m = re.search(r"\d+,\d+", x.get("big") or "")
            if m: o["deger"] = m.group(0)
        if g == "telefon": o["baslik"] = "ARIZA HATTI" if kes and "186" in tum else "BİLGİ"
        if g == "okul" and re.search(r"tatil", kucuk(bas)): o["muhur"] = "TATİL"
        if g == "belge": o["muhur"] = "DUYURU" if not re.search(r"onayla|imza", kucuk(tum)) else "ONAYLANDI"; o["baslik"] = "RESMÎ KARAR" if "karar" in kucuk(tum) else "DUYURU METNİ"
        if g == "kart" and "indirim" not in kucuk(" ".join((q.get("narr") or "") for q in sc)): o["kartAd"] = "KOCAELİ"
        o.update(x.get("gorsel_ayar") or {})
        o["ton"] = (tohum + i) % 3
        d["gorsel"], d["o"] = g, o
        d["v"] = (tohum + say.get(g, 0)) % 3
        o["v"] = d["v"]
        d["dk"] = g if g in ESKI_DUNYA else f"{g}:{i}"
        say[g] = say.get(g, 0) + 1
        onceki = g
    if any(d["gorsel"] == "harita" for d in out["scenes"]):
        out["ilceler"] = ilce_geo()
    gs = {d["gorsel"] for d in out["scenes"]}
    if gs & {"yagmur", "kar"}:  # ortam sesi (yağmur / rüzgâr)
        W = out.setdefault("weather", {})
        if "yagmur" in gs: W["rain"] = True
        if "kar" in gs: W["snow"] = True
    if ana in ("road", "fire"):
        idx = [i for i, d in enumerate(out["scenes"]) if d["gorsel"] in ("kaza", "trafik", "yolkapali", "yangin")]
        if idx:  # olay anı, olayın gösterildiği sahnede olsun (önce kapak dışındaki kaza sahnesi)
            kz = [i for i in idx if out["scenes"][i]["gorsel"] == "kaza"]
            e = next((i for i in kz if i > 0), kz[0] if kz else next((i for i in idx if i > 0), idx[0]))
            out["event_scene"] = e
            if e == 0: out["event_frac"] = 0.5
            cek = {"kaza": ["ground", "orbit", "high", "side"], "trafik": ["orbit", "ground", "high", "aerial"], "yolkapali": ["orbit", "high", "aerial", "ground"], "yangin": ["orbit", "aerial", "high", "close"]}
            n = {}
            for i in [e] + [q for q in idx if q != e]:
                g = out["scenes"][i]["gorsel"]; out["scenes"][i]["shot"] = cek[g][n.get(g, 0) % 4]; n[g] = n.get(g, 0) + 1
    # canlandırma etiketi: 3D mekânların tümü temsilidir
    out["temsili"] = True
    print("GÖRSELLER:", " | ".join(f"{i + 1}:{d['gorsel']}" for i, d in enumerate(out["scenes"])), flush=True)


def from_news_spec(S):
    """tools/news.py şemasındaki bir spec'i 3D spec'e çevirir (sahne big/sub/narr/wav/words/sim/anim/pins)."""
    import datetime
    sc = S["scenes"]
    sims = [x.get("sim") for x in sc if x.get("sim")]
    sims = [y for x in sims for y in (x if isinstance(x, list) else [x])]
    anims = [x.get("anim") for x in sc if x.get("anim")]
    anims = [y for x in anims for y in (x if isinstance(x, list) else [x])]
    atypes = {a.get("type") for a in anims if isinstance(a, dict)}
    stypes = {m.get("type") for m in sims if isinstance(m, dict)}
    cat = (S.get("category") or "SON DAKİKA").upper()
    hour = datetime.datetime.utcnow().hour + 3
    out = {"category": S.get("category") or "SON DAKİKA", "source": S.get("source"), "out": S["out"], "temsili": bool(sims)}
    W = {}
    if "crash" in stypes or ("road" in stypes):
        out["set"] = "road"
        road = next((m for m in sims if m.get("type") == "road"), {})
        out["event"] = {"type": "crash" if "crash" in stypes else ("closed" if road.get("status") == "closed" else "traffic")}
    elif "fire" in stypes:
        out["set"] = "fire"
    elif "football" in atypes or "SPOR" in cat:
        out["set"] = "stadium"
    elif "SAVUNMA" in cat:
        out.update(set="studio", variant="defense", studio_label="SAVUNMA")
    elif "TEKNOLOJ" in cat:
        out.update(set="studio", variant="ai", studio_label="YAPAY ZEKÂ")
    elif atypes & {"coins", "price", "fuel", "gauge"} or any(k in cat for k in ("EKONOMİ", "GÜNDEM", "ZAM")):
        out.update(set="studio", variant="economy")
    else:
        out["set"] = "city"
        out["tod"] = "day" if 7 <= hour % 24 < 17 else "night"
    if "outage" in stypes:
        out["set"] = "city"; out["event"] = {"type": "outage"}; out["tod"] = "night"
    for m in sims:
        if m.get("type") == "rain":
            W["rain"] = True; W["storm"] = bool(m.get("storm"))
    if "snow" in atypes:
        W["snow"] = True
    if "water" in atypes and out["set"] == "city" and "outage" not in stypes:
        out["event"] = {"type": "none"}
    if W:
        out["weather"] = W
    if out["set"] == "city" and (W.get("rain") or W.get("snow")):
        out["tod"] = "night"
    s0 = sc[0]
    out["cover"] = {"big": s0.get("big", ""), "big_color": s0.get("big_color", "red"), "sub": s0.get("sub", ""), "sub_style": s0.get("sub_style", "yellow")}
    out["headline"] = kisalt(s0.get("sub") or s0.get("big") or "", 34)
    pins = [p for x in sc for p in (x.get("pins") or [])]
    if pins:
        out["location"] = str(pins[0][0])
    fb = next((a for a in anims if isinstance(a, dict) and a.get("type") == "football"), None)
    if out["set"] == "stadium" and fb and fb.get("teams"):
        out["score_board"] = f"{fb['teams'][0]} {fb.get('score', '')} {fb['teams'][1]}".upper()
    scenes = []
    for i, x in enumerate(sc):
        d = {"wav": x["wav"], "narr": x.get("narr", ""), "words": x.get("words")}
        if i > 0 and (x.get("big") or "").strip():
            d["card"] = {"title": x.get("sub", "") if len(x.get("sub", "")) <= 34 else "", "value": x["big"], "sub": "" if len(x.get("sub", "")) <= 34 else x.get("sub", ""),
                         "count": any(ch.isdigit() for ch in x["big"]) and not any(c in x["big"] for c in "-:/") and not re.search(r"(?<![\d.])[0-2]?\d\.[0-5]\d(?![\d.])", x["big"]) and fb is None}
        scenes.append(d)
    out["scenes"] = scenes
    out["ticker"] = "  •  ".join(t for t in [(x.get("big") or "") + (" " + x.get("sub") if x.get("sub") else "") for x in sc] if t.strip())
    if S.get("outro_wav"):
        out["outro_wav"] = S["outro_wav"]
    if not (S.get("3d") or {}).get("set"):  # elle dünya seçilmediyse her sahne kendi konusunun mekânında
        gorsel_ata(S, out)
    out.update(S.get("3d") or {})  # isteğe bağlı elle ayar: {"set": "road", "event": {...}, "weather": {...}, "location": "...", ...}
    return out


if __name__ == "__main__":
    main(sys.argv[1], int(os.environ.get("NEWS3D_WORKERS", "2")))
