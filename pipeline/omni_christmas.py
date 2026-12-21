# -*- coding: utf-8 -*-
"""@dharmalock_omnipeace - "i'm a bad hindu." 2026-12-21.
See christmas_content.py for the angle and the fact check on 9.26 and 7.21.
Ships with audio 1 on both platforms. Struck line is 15 characters."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K, dl_reel as R
from _guard import preflight
TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG
POST = dict(
    struck="I'M A BAD HINDU.",
    correction=["You liked Christmas more",
                "as a kid. Everyone did."],
    reframe=["Nobody built Diwali",
             "for a kid here."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["A leaf, a flower, a fruit, some water -",
         "offered with love, he takes it (9.26)."],
        ["Whatever form you came to with faith,",
         "he says he steadied that faith (7.21)."],
    ],
    closing=["It was never about the lights.",
             "Build the one you wish you'd had."],
    badge="BHAGAVAD GITA 9.26",
)
if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "xm_omni_final.png", 9.0); print("stills")
    else:
        silent = K.record(html, K.OUT / "_xm_omni_silent.mp4")
        R.music(pathlib.Path(silent), R._REPO / "assets" / "audio" / TRACK,
                K.OUT / "omnipeace_christmas.mp4")
        print("recorded with audio 1")
