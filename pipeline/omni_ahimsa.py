# -*- coding: utf-8 -*-
"""
@dharmalock_omnipeace — "Not our problem." 2026-12-15.

See pipeline/ahimsa_content.py for the angle, the fact check on Gita 16.2,
16.4 and 16.9, and the note on the objection this copy has to survive
("Krishna told Arjuna to fight").

NO APP PITCH on this one. Decided with Avi 2026-12-14: Dharma Lock is not
named anywhere in the copy.

Struck line is 16 characters, inside the 26 the nowrap column fits.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K, dl_reel as R
from _guard import preflight

TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG

POST = dict(
    struck="NOT OUR PROBLEM.",
    correction=["A nazi shot up a mosque.",
                "Some of us cheered."],
    reframe=["Krishna put ahimsa first on",
             "the list. Not harming."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["Gita 16.2 opens the list of what a godly",
         "man is made of. The first word is ahimsa."],
        ["16.9 names the other kind - given to cruel",
         "deeds, they rise as enemies of the world."],
    ],
    closing=["You don't get to call it dharma",
             "and enjoy this."],
    badge="BHAGAVAD GITA 16.2",
)

if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "ah_omni_locked.png", 4.9)
        K.shot(html, K.OUT / "ah_omni_final.png", 9.0)
        print("stills")
    else:
        silent = K.record(html, K.OUT / "_ah_omni_silent.mp4")
        R.music(pathlib.Path(silent), R._REPO / "assets" / "audio" / TRACK,
                K.OUT / "omnipeace_ahimsa.mp4")
        print("recorded with audio 1")
