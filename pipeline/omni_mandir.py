# -*- coding: utf-8 -*-
"""
@dharmalock_omnipeace — "God is not in your phone." 2026-11-29.

SILENT, as always here. Avi adds the trending sound in the app.

See pipeline/mandir_content.py for Avi's 11/29 brief and the fact check.
The binding part for this account: SIMPLE AND DIRECT, and the app is not
the destination. This post argues against screen time including its own.

Struck line is 25 characters, inside the 26 the nowrap column fits at 62px;
omni_kit._check_struck_fits measures it and refuses to render an overlong
one rather than silently cutting the tail (which is how "addicted" got
clipped on 11/19).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K
from _guard import preflight

POST = dict(
    struck="GOD IS NOT IN YOUR PHONE.",
    correction=["Your attention is.",
                "That is the whole problem."],
    reframe=["One thing pulls.",
             "The rest of you follows it."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["A boat does not drift on its own.",
         "The wind takes it. Attention is the same."],
        ["Put your mind somewhere daily and you",
         "end up living there. Pick the place."],
    ],
    closing=["Take it to the mandir.",
             "Not to your phone."],
    badge="BHAGAVAD GITA 2.67",
)

if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "mnd_omni_locked.png", 4.9)
        K.shot(html, K.OUT / "mnd_omni_final.png", 9.0)
        print("stills")
    else:
        K.record(html, K.OUT / "omnipeace_mandir_SILENT.mp4")
        print("recorded")
