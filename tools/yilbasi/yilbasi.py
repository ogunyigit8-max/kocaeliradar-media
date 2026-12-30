"""Kocaeli Radar YILBAŞI ÖZEL videosu (tek kesintisiz çekim; 1080x1920, 30 fps, -14 LUFS).
3D haber tarzından bilerek FARKLI: İzmit Saat Kulesi'nin saati ilerledikçe gökyüzü/hava değişir, Kartepe'ye geçilir,
gece yarısı havai fişek patlar. Süre: 30 sn'lik video ~3-6 dk.

Kullanım: python3 tools/yilbasi/yilbasi.py spec.json          (tam video)
          python3 tools/yilbasi/yilbasi.py spec.json --kare   (yalnızca her sahneden kontrol karesi)
Örnek spec: tools/yilbasi/ornek.json
spec: {"out": "v/2026-12-30-aksam-yilbasi-hava.mp4", "source": "Kaynak: ...", "etiket": "YILBAŞI ÖZEL",
 "fisek_sahne": 3 veya [0,1],                 # bu sahnede havai fişek (gece yarısı); kapanışta her zaman var
 "scenes": [
  {"type":"kapak","title":["Yılbaşı gecesi","hava nasıl?"],"sub":"KOCAELİ · SAAT SAAT","wav":"..","words":[Speko words],"narr":"altyazı",
   "h":18.0,"yer":"kule"},              # h: kulenin gösterdiği saat (24 = gece yarısı, 32 = ertesi sabah 08); ARTAN sırada
  {"type":"saat","label":"31 ARALIK · 21.00","value":"4°","sub":"Parçalı bulutlu","note":"Yağış yok","h":21,"yer":"yan",
   "rain":0,"snow":0,"cloud":0.3, ...}],# rain/snow/cloud 0-1: YALNIZCA kaynaktaki tahmine göre
 "fisek_kapanis": true (can kaybı olan günde false),
 "outro_title":["Mutlu yıllar","Kocaeli"], "outro_wav":".."}
yer: kule (ortada yakın) | yan (kule sağda, yazı solda) | kartepe (karlı zirve) | genis (şehir + körfez) | son (kapanış)
value'da "/" KULLANMA; aralığı "2–15°" yaz. Son bilgi sahnesi gece yarısı (h 24) olsun: kapanış havai fişekle geceye bağlanır.
"""
import json, os, subprocess, sys, tempfile, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE); ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
import news  # noqa: E402
from celebrate import sfx_pop, sfx_whoosh, party_music  # noqa: E402
SR, FPS, PRE = news.SR, 30, 0.25
YER = {"kule": dict(cx=0, z=1.08, cy=20), "yan": dict(cx=-235, z=1.0, cy=0), "kartepe": dict(cx=1330, z=1.06, cy=0), "genis": dict(cx=-40, z=1.0, cy=60), "son": dict(cx=0, z=1.0, cy=230)}


def main(sp, kare=False):
    C = json.load(open(sp)); sc = C["scenes"]; t = 0.0; ses = []
    for s in sc + [None]:
        son = s is None
        if son:
            s = dict(type="outro", title=C.get("outro_title", ["Mutlu yıllar", "Kocaeli"]), h=max(24.0, sc[-1]["h"]), yer=C.get("outro_yer", "son")); sc.append(s)
            w = news.wav_read(C["outro_wav"])
        else:
            w = news.wav_read(s["wav"])
        s["t0"] = t; s["pre"] = PRE + (0.15 if son else 0); s["dur"] = s["pre"] + len(w) / SR + (1.4 if son else 0.4)
        ses.append((t + s["pre"], w)); t += s["dur"]
        for k, v in YER[s.get("yer", "yan")].items(): s.setdefault(k, v)
        for k, v in dict(rain=0, snow=0, cloud=.25).items(): s.setdefault(k, v)
        s.setdefault("ay", 0 if son or len(s.get("value", "")) > 6 else 1)
        if s.get("narr"):
            s["chunks"] = [[dict(t=a, s=b * 1000, e=c * 1000) for a, b, c in ch[3]] for ch in news.make_chunks(s["narr"], w, 0, stt=s.get("words"))]
        s.pop("words", None)
    if len(sc) > 2 and sc[-1]["h"] < sc[-2]["h"]: sc[-1]["h"] = sc[-2]["h"]
    T = C["T"] = round(t, 3); rng = np.random.default_rng(3); fs = []
    cols = ["255,210,110", "255,120,150", "120,200,255", "170,255,190", "230,170,255"]
    fz = C.get("fisek_sahne"); fz = [] if fz is None else fz if isinstance(fz, list) else [fz]
    for si in sorted(set(fz) | ({len(sc) - 1} if C.get("fisek_kapanis", True) else set())):
        a, d = sc[si]["t0"] + (-.4 if si == 0 else .7), sc[si]["dur"]; q = a
        while q < a + d - 1.0:
            fs.append([round(q, 2), int(rng.uniform(150, 930)), int(rng.uniform(560, 960)), int(rng.uniform(190, 330)), cols[int(rng.integers(5))], int(rng.integers(1e6))]); q += rng.uniform(.28, .6)
    C["fisek"] = fs
    td = tempfile.mkdtemp(prefix="yilbasi_"); js = os.path.join(td, "s.json"); json.dump(C, open(js, "w"), ensure_ascii=False)
    out = os.path.join(ROOT, C["out"]); os.makedirs(os.path.dirname(out), exist_ok=True); env = dict(os.environ)
    rj = os.path.join(HERE, "render.js"); N = int(T * FPS)
    if kare:
        ks = [0] + [int((s["t0"] + s["dur"] * .7) * FPS) for s in sc]
        for k in ks: subprocess.run(["node", rj, js, td, str(k), str(k + 1), "1"], check=True, env=env)
        print("KARELER", " ".join(os.path.join(td, f"kare_{k:05d}.jpg") for k in ks)); return
    n = int(SR * T); v = np.zeros(n); fx = np.zeros(n)

    def ek(b, x, at, g=1.0):
        i = max(0, int(SR * at)); x = np.asarray(x)[: max(0, n - i)]; b[i:i + len(x)] += x * g
    for at, w in ses: ek(v, w, at)
    for s in sc[1:]: ek(fx, sfx_whoosh(rng), s["t0"] + .1, .45)
    for f in fs: ek(fx, sfx_pop(rng), f[0], .16)
    if fz:   # gece yarısı çanı
        at = sc[fz[0]]["t0"]; tt = np.arange(int(SR * 3.2)) / SR
        ek(fx, sum(a * np.sin(2 * np.pi * 392 * m * tt) * np.exp(-tt * d) for m, a, d in ((.5, .5, 1), (1, 1, 1.3), (1.19, .5, 1.8), (2, .5, 2.4), (2.74, .3, 3.4))), at + .1, .10)
    ve = news._movavg(np.abs(v), 2205); gate = news._movavg(np.clip(ve / (ve.max() * .08 + 1e-9), 0, 1), int(SR * .35))
    tt = np.arange(n) / SR; fade = np.clip(tt / .4, 0, 1) * np.clip((T - tt) / 1.2, 0, 1)
    mus = news._speech_eq(party_music(T, bpm=92, seed=23)); mus = mus[:n] if len(mus) >= n else np.pad(mus, (0, n - len(mus)))
    au = np.clip(v + fx * (1 - .4 * np.clip(gate, 0, 1)) + mus * .2 * (1 - .6 * np.clip(gate * 1.5, 0, 1)) * fade, -1, 1)
    wp = os.path.join(td, "s.wav")
    with wave.open(wp, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((au * 32767).astype(np.int16).tobytes())
    ps = [subprocess.Popen(["node", rj, js, td, str(i), str(N), "2"], env=env) for i in (0, 1)]
    if any([p.wait() for p in ps]): sys.exit("HATA: kare üretimi başarısız")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-r", str(FPS), "-i", os.path.join(td, "kare_%05d.jpg"), "-i", wp, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high",
                    "-pix_fmt", "yuv420p", "-af", news.loudnorm_filter(wp), "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], check=True)
    import shutil; shutil.rmtree(td, ignore_errors=True); print("TAMAM", out, round(T, 1), "sn")


if __name__ == "__main__":
    main(sys.argv[1], "--kare" in sys.argv)
