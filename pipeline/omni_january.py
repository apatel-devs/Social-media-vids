# -*- coding: utf-8 -*-
"""
@dharmalock_omnipeace — "You'll quit by January." 2026-12-07.

SILENT, as always here. Avi adds the trending sound in the app.

See pipeline/january_content.py for the angle, the voice rule and the fact
check on Gita 2.40 and 12.9.

Struck line is 23 characters, inside the 26 the nowrap column fits at 62px;
omni_kit._check_struck_fits measures it and refuses to render an overlong
one rather than silently cutting the tail.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K
from _guard import preflight

POST = dict(
    struck="YOU'LL QUIT BY JANUARY.",
    correction=["Maybe you will.",
                "It still counts for you."],
    reframe=["Nothing you start on this",
             "gets thrown away."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["No effort on this path is lost, and",
         "even a little of it protects you."],
        ["Arjuna says he cannot hold his mind",
         "still. Krishna gives him an easier step."],
    ],
    closing=["You don't need a better January.",
             "You need a smaller first step."],
    badge="BHAGAVAD GITA 2.40",
)

if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "jan_omni_locked.png", 4.9)
        K.shot(html, K.OUT / "jan_omni_final.png", 9.0)
        print("stills")
    else:
        K.record(html, K.OUT / "omnipeace_january_SILENT.mp4")
        print("recorded")
