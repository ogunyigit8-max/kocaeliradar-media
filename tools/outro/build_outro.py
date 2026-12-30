#!/usr/bin/env python3
"""Kocaeli Radar Reels kapanış animasyonu üretici (kullanıcı 31.12.2026'da istedi).

3D Radar Pin düşer, döner, radar taranır, kırmızı nokta yanıp söner; KOCAELİ RADAR + "TAKİP ET · @kocaeliradar41".
Çıktı: tools/assets/outro3d.mp4 (1080x1920, 30 fps, AAC 44.1 kHz stereo, ~-14 LUFS). Bir kez üretilir;
tools/outro_append.py her Reels'in sonuna bunu ekler. Yeniden üretmek: python3 tools/outro/build_outro.py
"""
import os, sys, subprocess, tempfile, time, socket, shutil, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE)
OUT = os.path.join(TOOLS, "assets", "outro3d.mp4")
FPS, T, SR = 30, 3.2, 44100

def audio(path):
    n = int(SR * T); t = np.arange(n) / SR; L = np.zeros(n); Rr = np.zeros(n)
    rng = np.random.default_rng(41)
    # 1) düşüş whoosh'u (0-0.65 sn): filtrelenmiş gürültü, yükselen-alçalan zarf
    m = int(SR * 0.7); nz = rng.standard_normal(m)
    k = np.ones(40) / 40; nz = np.convolve(nz, k, "same")
    env = np.sin(np.linspace(0, np.pi, m)) ** 2
    wz = nz * env * 0.5; L[:m] += wz; Rr[:m] += wz
    # 2) iniş "tok" sesi (0.62 sn)
    s = int(SR * 0.62); tt = t[: int(SR * 0.5)]
    thump = np.sin(2 * np.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 9) * 0.9
    L[s:s + len(tt)] += thump; Rr[s:s + len(tt)] += thump
    # 3) radar "ping"leri + yankı (0.72 ve 1.92 sn)
    def ping(st, g):
        tt = t[: int(SR * 1.0)]
        p = (np.sin(2 * np.pi * 1320 * tt) + 0.35 * np.sin(2 * np.pi * 2640 * tt)) * np.exp(-tt * 6) * g
        for dl, gg, pan in ((0, 1, 0.5), (0.24, 0.4, 0.2), (0.48, 0.16, 0.8)):
            i = int(SR * (st + dl)); j = min(n, i + len(p))
            L[i:j] += p[: j - i] * gg * (1 - pan) * 2; Rr[i:j] += p[: j - i] * gg * pan * 2
    ping(0.72, 0.28); ping(1.92, 0.18)
    # 4) sıcak akor (La majör), 0.8 sn'de girer, sonda söner
    pad = sum(np.sin(2 * np.pi * f * t) for f in (220, 277.18, 329.63, 440)) / 4
    penv = np.clip((t - 0.8) / 0.5, 0, 1) * np.clip((T - t) / 0.6, 0, 1)
    L += pad * penv * 0.22; Rr += pad * penv * 0.22
    x = np.stack([L, Rr], 1); x /= np.abs(x).max() * 1.12
    raw = path + ".raw.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    # kısa klip: loudnorm yerine ölçüp kazanç ver (-14 LUFS), sonra tepe limitörü
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", raw, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float([l for l in o.splitlines() if l.strip().startswith("I:")][-1].split()[1])
    g = -14.0 - I
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"volume={g:.2f}dB,alimiter=limit=0.85:level=false", "-ar", str(SR), path], check=True)
    os.remove(raw)

def main():
    work = tempfile.mkdtemp(prefix="outro3d_"); fr = os.path.join(work, "f"); os.makedirs(fr)
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"], cwd=TOOLS,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    env = dict(os.environ)
    try:
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    except Exception:
        pass
    N = int(round(T * FPS)); url = f"http://127.0.0.1:{port}/outro/outro.html"
    try:
        b = [0, N // 2, N]
        ps = [subprocess.Popen(["node", os.path.join(TOOLS, "news3d", "render.js"), url, str(FPS), fr, str(b[k]), str(b[k + 1])], env=env) for k in range(2)]
        for p in ps: p.wait()
        if any(p.returncode for p in ps) or len(os.listdir(fr)) < N:
            sys.exit("HATA: kapanış kareleri çizilemedi")
    finally:
        srv.terminate()
    wav = os.path.join(work, "a.wav"); audio(wav)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(fr, "f%05d.jpg"), "-i", wav,
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2", "-shortest", "-movflags", "+faststart", OUT], check=True)
    shutil.rmtree(work); print("TAMAM:", OUT)

if __name__ == "__main__":
    main()
