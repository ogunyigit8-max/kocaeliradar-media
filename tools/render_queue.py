"""Kuyruktaki haber metinlerinden video üretir (GitHub Actions'ta çalışır; elle de çalışır).

Claude yalnızca METİN yazar: queue/<şehir>/<ad>.json  (şehir: kocaeli | beyoglu)
Bu betik her iş için: sayıları yazıya çevirir (tr_numbers) -> Speko ile seslendirir (Emre/Aylin,
cartesia:sonic-3.5, voice.json'daki sıra) -> kelime zamanlaması alır -> tools/news.py ile videoyu kurar ->
otomatik kalite kontrolü yapar -> sonucu queue/<şehir>/done/ (veya failed/) altına yazar.

İş dosyası (news.py şemasıyla aynı sahne alanları; "wav" ve "words" YAZILMAZ, betik doldurur):
{
  "out": "v/2026-12-18-ornek.mp4",          # Beyoğlu için "beyoglu/v/..."
  "category": "GÜNDEM", "source": "Kaynak: ... · 18 Aralık 2026",
  "voice": "emre|aylin",                     # isteğe bağlı; yoksa state/voice.json "next" kullanılır ve sıra ilerler
  "caption": "...",                          # paylaşım için aynen saklanır
  "scenes": [{"big": "...", "sub": "...", "narr": "Altyazı cümlesi", "tts": "(isteğe bağlı) farklı okunuş", ...}]
}
Ortam: SPEKO_API_KEY (GitHub Secret). SPEKO_BASE (varsayılan https://api.speko.dev).
Test için sahnede hazır "wav" (depo yolu) varsa seslendirme atlanır.

Kullanım: python3 tools/render_queue.py            (kuyruktaki tüm işler)
          python3 tools/render_queue.py queue/kocaeli/x.json
"""
import glob, json, os, re, shutil, subprocess, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from tr_numbers import tts_text  # noqa: E402

BASE = os.environ.get("SPEKO_BASE", "https://api.speko.dev").rstrip("/")
KEY = os.environ.get("SPEKO_API_KEY", "")
OUTRO = {"kocaeli": "Kocaeli Radar'ı takip et, hiçbir gelişmeyi kaçırma.",
         "beyoglu": "Beyoğlu Radar'ı takip et, hiçbir gelişmeyi kaçırma."}
STATE = {"kocaeli": "state", "beyoglu": "beyoglu/state"}
LUFS_MIN, LUFS_MAX = -16.0, -12.0


def log(*a):
    print(*a, flush=True)


def _post(url, data, headers, timeout=120):
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), dict(r.headers)


def synth(text, voice_id, provider, speed, dst):
    """Speko /v1/synthesize -> 16-bit mono 44.1 kHz WAV (news.py wav_read bunu okur)."""
    body = {"text": text, "intent": {"language": "tr"}, "voice": voice_id,
            "constraints": {"allowedProviders": {"tts": [provider]}}}
    if speed:
        body["speed"] = speed
    last = None
    for attempt in range(3):
        try:
            raw, hd = _post(BASE + "/v1/synthesize", json.dumps(body).encode(),
                            {"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
            ct = (hd.get("Content-Type") or hd.get("content-type") or "").lower()
            tmp = dst + ".raw"
            open(tmp, "wb").write(raw)
            # format ne gelirse gelsin (wav/mp3/pcm) ffmpeg ile standart WAV'a çevir
            src = ["-i", tmp]
            if "pcm" in ct or "l16" in ct:
                rate = re.search(r"rate=(\d+)", ct)
                src = ["-f", "s16le", "-ar", rate.group(1) if rate else "24000", "-ac", "1", "-i", tmp]
            subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-ac", "1", "-ar", "44100", "-sample_fmt", "s16", dst], check=True)
            os.remove(tmp)
            return
        except (urllib.error.HTTPError, urllib.error.URLError, subprocess.CalledProcessError, TimeoutError) as e:
            last = e
            msg = e.read().decode(errors="replace")[:300] if isinstance(e, urllib.error.HTTPError) else str(e)
            log(f"  seslendirme hatası (deneme {attempt + 1}/3): {msg}")
            time.sleep(20 * (attempt + 1))
    raise RuntimeError(f"Seslendirme başarısız: {last}")


def words_for(wav):
    """Kelime zamanlaması (altyazı senkronu). Başarısız olursa None: news.py süreyi tahmin eder."""
    try:
        raw, _ = _post(BASE + "/v1/transcribe", open(wav, "rb").read(), {
            "Authorization": "Bearer " + KEY, "Content-Type": "audio/wav",
            "X-Speko-Intent": json.dumps({"language": "tr"}),
            "X-Speko-Stt-Options": json.dumps({"wordTimestamps": True}),
            "X-Speko-Constraints": json.dumps({"allowedProviders": {"stt": ["gemini:gemini-3.5-transcribe", "gemini:gemini-transcribe-1"]}}),
        })
        done = None
        ev = None
        for line in raw.decode(errors="replace").splitlines():
            if line.startswith("event:"):
                ev = line[6:].strip()
            elif line.startswith("data:") and ev == "done":
                done = json.loads(line[5:].strip())
        ws = (done or {}).get("words") or []
        out = []
        for w in ws:
            s, e = w.get("start"), w.get("end")
            if s is None or e is None:
                continue
            out.append({"text": w.get("text") or w.get("word") or "", "start_ms": int(s * 1000), "end_ms": int(e * 1000)})
        return out or None
    except Exception as e:  # zamanlama olmadan da video üretilir
        log(f"  kelime zamanlaması alınamadı: {e}")
        return None


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                        "-of", "json", path], capture_output=True, text=True)
    return json.loads(r.stdout or "{}")


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return (float(i[-1]) if i else None), (float(p[-1]) if p else None)


def qc(mp4, qc_dir):
    """Otomatik kalite kontrolü. Hata listesi döner (boşsa geçti). Kontrol kareleri qc_dir'e yazılır."""
    errs = []
    info = probe(mp4)
    st = info.get("streams", [])
    v = [s for s in st if s.get("codec_type") == "video"]
    if not v or (v[0].get("width"), v[0].get("height")) != (1080, 1920):
        errs.append("çözünürlük 1080x1920 değil")
    if not any(s.get("codec_type") == "audio" for s in st):
        errs.append("ses akışı yok")
    dur = float(info.get("format", {}).get("duration", 0))
    if not 10 <= dur <= 90:
        errs.append(f"süre beklenmedik: {dur:.1f} sn")
    i, pk = lufs(mp4)
    if i is None or not LUFS_MIN <= i <= LUFS_MAX:
        errs.append(f"ses düzeyi {i} LUFS (beklenen {LUFS_MIN}..{LUFS_MAX})")
    if pk is not None and pk > -0.5:
        errs.append(f"tepe ses {pk} dBFS (kırpılma riski)")
    os.makedirs(qc_dir, exist_ok=True)
    for name, t in (("kapak", 0), ("orta", dur * 0.45), ("son", max(dur - 1.5, 0))):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1",
                        "-vf", "scale=540:-1", "-q:v", "4", os.path.join(qc_dir, name + ".jpg")])
    return errs, round(dur, 1), i, pk


def render(job_path):
    rel = os.path.relpath(job_path, ROOT)
    m = re.match(r"queue/(kocaeli|beyoglu)/([^/]+)\.json$", rel)
    if not m:
        raise SystemExit(f"Beklenmeyen iş yolu: {rel}")
    cty, name = m.groups()
    J = json.load(open(job_path, encoding="utf-8"))
    vj_path = os.path.join(ROOT, STATE[cty], "voice.json")
    VJ = json.load(open(vj_path, encoding="utf-8"))
    voice = J.get("voice") or VJ["next"]
    auto_voice = not J.get("voice")
    vid, provider = VJ["voices"][voice], VJ.get("provider", "cartesia:sonic-3.5")
    speed = 0.9 if voice == "emre" else None  # kullanıcı kuralı: Emre 0.9, Aylin varsayılan hız
    work = os.path.join("/tmp/render", cty, name)
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    log(f"== {rel}  ses={voice}")
    spec = {k: v for k, v in J.items() if k not in ("caption", "voice", "status", "result")}
    spec["scenes"] = []
    for n, sc in enumerate(J["scenes"], 1):
        sc = dict(sc)
        if sc.get("wav"):  # hazır ses (test)
            sc["wav"] = os.path.join(ROOT, sc["wav"]) if not os.path.isabs(sc["wav"]) else sc["wav"]
        else:
            if not KEY:
                raise RuntimeError("SPEKO_API_KEY tanımlı değil (GitHub > Settings > Secrets > Actions)")
            text = tts_text(sc.pop("tts", None) or sc.get("narr", ""))
            wav = os.path.join(work, f"s{n}.wav")
            synth(text, vid, provider, speed, wav)
            sc["wav"] = wav
            if not sc.get("words"):
                w = words_for(wav)
                if w:
                    sc["words"] = w
        sc.pop("tts", None)
        spec["scenes"].append(sc)
        log(f"  sahne {n} hazır")
    if J.get("outro_wav"):
        spec["outro_wav"] = os.path.join(ROOT, J["outro_wav"])
    elif KEY:
        cta = os.path.join(work, "cta.wav")
        synth(tts_text(OUTRO[cty]), vid, provider, speed, cta)
        spec["outro_wav"] = cta
    sp = os.path.join(work, "spec.json")
    json.dump(spec, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.makedirs(os.path.dirname(os.path.join(ROOT, J["out"])), exist_ok=True)
    env = dict(os.environ, RADAR_CITY=cty)
    subprocess.run([sys.executable, os.path.join(HERE, "news.py"), sp], check=True, env=env, cwd=ROOT)
    mp4 = os.path.join(ROOT, J["out"])
    errs, dur, i, pk = qc(mp4, os.path.join(ROOT, "queue", cty, "qc", name))
    J["result"] = {"file": J["out"], "voice": voice, "duration_s": dur, "lufs": i, "peak_dbfs": pk,
                   "rendered_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                   "words_synced": all(bool(s.get("words")) for s in spec["scenes"]),
                   "url": f"https://raw.githubusercontent.com/ogunyigit8-max/kocaeliradar-media/main/{J['out']}",
                   "qc_frames": f"queue/{cty}/qc/{name}/"}
    if errs:
        J["status"] = "failed"; J["result"]["errors"] = errs
        os.remove(mp4)  # kalite kontrolünden geçmeyen video depoya girmez
        dst = os.path.join(ROOT, "queue", cty, "failed")
    else:
        J["status"] = "ready"
        dst = os.path.join(ROOT, "queue", cty, "done")
        if auto_voice:  # sıra: bir Emre, bir Aylin
            VJ["next"] = "aylin" if voice == "emre" else "emre"
            json.dump(VJ, open(vj_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.makedirs(dst, exist_ok=True)
    json.dump(J, open(os.path.join(dst, name + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.remove(job_path)
    log(f"  {J['status'].upper()}  {dur} sn  {i} LUFS  {'; '.join(errs)}")
    return J["status"]


def main():
    jobs = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "queue", "*", "*.json")))
    bad = 0
    for j in jobs:
        try:
            if render(os.path.abspath(j)) != "ready":
                bad += 1
        except Exception as e:
            bad += 1
            log(f"HATA {j}: {e}")
            try:  # işi failed/ altına taşı ki tekrar tekrar denenmesin
                rel = os.path.relpath(os.path.abspath(j), ROOT)
                cty, name = re.match(r"queue/(\w+)/([^/]+)\.json$", rel).groups()
                J = json.load(open(j, encoding="utf-8")); J["status"] = "failed"; J["result"] = {"errors": [str(e)]}
                d = os.path.join(ROOT, "queue", cty, "failed"); os.makedirs(d, exist_ok=True)
                json.dump(J, open(os.path.join(d, name + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                os.remove(j)
            except Exception:
                pass
    log(f"Bitti: {len(jobs)} iş, {bad} sorunlu")


if __name__ == "__main__":
    main()
