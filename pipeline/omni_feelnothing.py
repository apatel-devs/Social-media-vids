# -*- coding: utf-8 -*-
"""
@dharmalock_omnipeace — "You feel nothing." 2026-12-11.

NOW SHIPS WITH AUDIO, ON BOTH PLATFORMS. Avi, 2026-12-11: "Make video for
Omni using sound 1 and post to both platforms."

Sound 1 is ludum-dare-30-05, the piano intro he pinned on 12/09 off Amy's
best post. This ends the silent-Omni rule that has held since this account
started: the point of silence was that Avi would add a trending sound by
hand, and across six weeks that mostly did not happen, so Omni posts went
out with no audio at all. A bed he chose beats silence.

See pipeline/feelnothing_content.py for the angle and the fact check on
Gita 6.34 and 6.35.

Struck line is 17 characters, well inside the 26 the nowrap column fits.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import omni_kit as K, dl_reel as R
from _guard import preflight

TRACK = "ludum-dare-30-05.ogg"   # audio 1; see amy_assemble.py MUSIC LOG

POST = dict(
    struck="YOU FEEL NOTHING.",
    correction=["That is not the test.",
                "Arjuna said it first."],
    reframe=["He told Krishna he could not",
             "hold his mind still."],
    label="WHAT THE TEXT SAYS",
    paragraphs=[
        ["Holding the mind still is harder than",
         "holding the wind. Arjuna's words, not mine."],
        ["Krishna does not argue. He says you are",
         "right - then names practice and letting go."],
    ],
    closing=["Feeling nothing isn't failing.",
             "It's where it starts."],
    badge="BHAGAVAD GITA 6.34",
)

if __name__ == "__main__":
    preflight()
    html = K.page(**POST)
    if sys.argv[1:2] == ["png"]:
        K.shot(html, K.OUT / "fn_omni_locked.png", 4.9)
        K.shot(html, K.OUT / "fn_omni_final.png", 9.0)
        print("stills")
    else:
        silent = K.record(html, K.OUT / "_fn_omni_silent.mp4")
        R.music(pathlib.Path(silent), R._REPO / "assets" / "audio" / TRACK,
                K.OUT / "omnipeace_feelnothing.mp4")
        print("recorded with audio 1")
