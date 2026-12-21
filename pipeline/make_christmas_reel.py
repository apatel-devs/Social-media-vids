"""Dharma Lock reel for Instagram - Christmas/Diwali post. 2026-12-21.
TikTok gets the carousel (auto_add_music ON); Instagram gets this, audio 1."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_reel as R, christmas_content as L
from _guard import preflight
preflight()
TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG
SLIDES = [
 (R.hook(L.HEAD, L.REEL_SUB, "BHAGAVAD GITA"), R.D_HOOK),
 (R.verse(L.V1["source"], L.V1["title"], L.V1["reference"], L.V1["gloss"],
          L.V1["devanagari"], L.V1["translit"], L.V1["translation"]), R.D_SLIDE),
 (R.verse(L.V2["source"], L.V2["title"], L.V2["reference"], L.V2["gloss"],
          L.V2["devanagari"], L.V2["translit"], L.V2["translation"]), R.D_SLIDE),
 (R.closing(L.REEL_CLOSE), R.D_SLIDE),
]
if __name__ == "__main__":
    clips = []
    for i, (h, d) in enumerate(SLIDES, 1):
        p = R.OUT / f"xm{i}.mp4"; R.clip(h, p, d); clips.append(p); print("clip", i)
    joined = R.join(clips, R.OUT / "_xm_silent.mp4")
    R.music(joined, R._REPO / "assets" / "audio" / TRACK,
            R.OUT / "dharmalock_christmas_IG.mp4")
    print("done")
