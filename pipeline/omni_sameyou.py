# -*- coding: utf-8 -*-
"""@dharmalock_omnipeace - "same old me." 2026-12-30.
See sameyou_content.py for the angle and the fact check on 2.20 / 2.22.
"NEW YEAR, NEW ME." is already spent on this account. 12 chars here."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K, dl_reel as R
from _guard import preflight
TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG
POST = dict(
    struck="SAME OLD ME.",
    correction=["People say that",
                "to be cruel."],
    reframe=["Krishna says it",
             "to be kind."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["Unborn, eternal, always the same, never",
         "wearing down (2.20). Nothing is added."],
        ["You shed worn-out clothes and take new",
         "ones. The one wearing them doesn't change (2.22)."],
    ],
    closing=["Change the habit, not the self.",
             "You're not lost. You set it down."],
    badge="BHAGAVAD GITA 2.20",
)
if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "sy_omni_locked.png", 4.9); print("locked still")
    else:
        silent = K.record(html, K.OUT / "_sy_omni_silent.mp4")
        R.music(pathlib.Path(silent), R._REPO / "assets" / "audio" / TRACK,
                K.OUT / "omnipeace_sameyou.mp4")
        print("recorded with audio 1")
