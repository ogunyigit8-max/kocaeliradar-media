#!/usr/bin/env python3
"""Reels sonuna 3D kapanış animasyonunu ekler (kullanıcı 31.12.2026'da açıkça istedi: "Reels kapanışlarına bir animasyon hazırla ve sonuna ekle").

Animasyon: tools/assets/outro3d.mp4 (3.2 sn; yeniden üretmek için python3 tools/outro/build_outro.py).
news.py (3D ve klasik), ozelgun.py ve celebrate.py bunu otomatik çağırır. Elle: python3 tools/outro_append.py <video.mp4>
Aynı videoya iki kez eklemez (mp4 'comment' etiketi). Kapatmak için: NO_OUTRO_ANIM=1.
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUTRO = os.path.join(HERE, "assets", "outro3d.mp4")
TAG = "kocaeliradar_outro3d"


def has_outro(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags=comment", "-of", "csv=p=0", path], capture_output=True, text=True)
    return TAG in r.stdout


def append_outro(path):
    if os.environ.get("NO_OUTRO_ANIM") == "1":
        print("kapanış animasyonu atlandı (NO_OUTRO_ANIM=1)"); return False
    if not os.path.exists(OUTRO):
        print("UYARI: kapanış animasyonu yok:", OUTRO); return False
    if has_outro(path):
        print("kapanış animasyonu zaten ekli:", path); return False
    tmp = path + ".outro.tmp.mp4"
    fc = ("[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v0];[1:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v1];"
          "[0:a]aformat=sample_rates=44100:channel_layouts=stereo,afade=t=out:st={fo}:d=0.12[a0];"
          "[1:a]aformat=sample_rates=44100:channel_layouts=stereo,afade=t=in:d=0.04[a1];"
          "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True).stdout.strip())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-i", OUTRO, "-filter_complex", fc.format(fo=max(0, d - 0.12)),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "44100", "-metadata", f"comment={TAG}", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, path)
    print("kapanış animasyonu eklendi:", path)
    return True


def safe_append(path):
    try:
        return append_outro(path)
    except Exception as e:  # kapanış eklenemezse video yine de kullanılabilir kalsın
        print("UYARI: kapanış animasyonu eklenemedi:", repr(e))
        return False


if __name__ == "__main__":
    for p in sys.argv[1:]:
        append_outro(p)
