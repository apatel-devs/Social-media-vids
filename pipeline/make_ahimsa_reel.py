"""Dharma Lock reel for Instagram — ahimsa post. 2026-12-15.

Platform split is unchanged (see make_feelnothing_reel.py):
  * TikTok    - the CAROUSEL (make_ahimsa_cards.py). Avi's standing rule
                since 11/13: Dharma Lock's TikTok is a carousel unless he
                says otherwise.
  * Instagram - THIS reel, carrying audio 1 (ludum-dare-30-05).

ONE DEVIATION FROM THE STANDING RULE, flagged to Avi 2026-12-15: the
carousel ships with tiktok.auto_add_music OFF. Avi's 12/07 permission -
"TikTok you can always handle as it adds the reminding music" - lets TikTok
pick a trending sound, and a trending sound under a post about a man being
shot is the wrong call. Permission, not obligation. Turn it back on for
ordinary posts.

See pipeline/ahimsa_content.py for the angle and the fact check.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_reel as R, ahimsa_content as L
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
        p = R.OUT / f"ah{i}.mp4"; R.clip(h, p, d); clips.append(p); print("clip", i)
    joined = R.join(clips, R.OUT / "_ah_silent.mp4")
    R.music(joined, R._REPO / "assets" / "audio" / TRACK,
            R.OUT / "dharmalock_ahimsa_IG.mp4")
    print("done")
