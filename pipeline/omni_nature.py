# -*- coding: utf-8 -*-
"""@dharmalock_omnipeace - "just try harder." 2026-12-28.
See nature_content.py for the angle and the fact check on 3.33 / 3.34.
"NEW YEAR, NEW ME." is already spent as a struck line on this account.
Struck line is 16 characters. Ships with audio 1 on both platforms."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K, dl_reel as R
from _guard import preflight
TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG
POST = dict(
    struck="JUST TRY HARDER.",
    correction=["You'll make it on the 1st.",
                "You'll negotiate by the 5th."],
    reframe=["You built it against",
             "your own nature."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["Even one who knows better acts out of his",
         "nature. What will repression do? (3.33)"],
        ["Liking and disliking wait at every sense -",
         "don't fall under their power (3.34)."],
    ],
    closing=["He never said give in.",
             "He said stop handing them the wheel."],
    badge="BHAGAVAD GITA 3.33",
)
if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "nt_omni_locked.png", 4.9); print("locked still")
    else:
        silent = K.record(html, K.OUT / "_nt_omni_silent.mp4")
        R.music(pathlib.Path(silent), R._REPO / "assets" / "audio" / TRACK,
                K.OUT / "omnipeace_nature.mp4")
        print("recorded with audio 1")
