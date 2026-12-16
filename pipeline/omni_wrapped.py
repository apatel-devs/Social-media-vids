# -*- coding: utf-8 -*-
"""
@dharmalock_omnipeace - "just five more minutes." 2026-12-16.

See pipeline/wrapped_content.py for the angle and the fact check on
Gita 2.62 and 2.63.

Ships with audio 1 on both platforms, per the rule set 2026-12-11.
Struck line is 18 characters, inside the 26 the nowrap column fits.
Written out as "FIVE MORE MINUTES." rather than abbreviated to "MIN." -
there is room for the whole word and the abbreviation read as clipped.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K, dl_reel as R
from _guard import preflight

TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG

POST = dict(
    struck="FIVE MORE MINUTES.",
    correction=["Krishna already mapped",
                "where that goes."],
    reframe=["Attachment. Wanting. Anger.",
             "That's only step three."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["Dwelling on a thing breeds attachment;",
         "attachment breeds wanting; then anger (2.62)."],
        ["Then delusion. Then memory goes. Then",
         "reason goes - and then so do you (2.63)."],
    ],
    closing=["Eight steps from looking to gone.",
             "You do the first three before breakfast."],
    badge="BHAGAVAD GITA 2.62",
)

if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "wr_omni_locked.png", 4.9)
        K.shot(html, K.OUT / "wr_omni_final.png", 9.0)
        print("stills")
    else:
        silent = K.record(html, K.OUT / "_wr_omni_silent.mp4")
        R.music(pathlib.Path(silent), R._REPO / "assets" / "audio" / TRACK,
                K.OUT / "omnipeace_wrapped.mp4")
        print("recorded with audio 1")
