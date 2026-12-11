"""Dharma Lock reel — WITH the pinned bed, for Instagram. 2026-12-11.

AUDIO RULE CHANGED. Avi, 2026-12-11: "do Dharmalock for TikTok using
trending audio for the carousel but post on insta using video form with
audio 1."

So this account now splits by platform:
  * TikTok    - the CAROUSEL (make_feelnothing_cards.py), published with
                tiktok.auto_add_music so TikTok picks a trending sound.
                Avi's standing rule since 11/13: Dharma Lock's TikTok is a
                carousel unless he says otherwise.
  * Instagram - THIS reel, carrying audio 1 (ludum-dare-30-05, the piano
                intro Avi pinned on 12/09 off Amy's best post).

This supersedes the 11/23 rule - "give me these videos without any sound
from now on so I can put trending audio on Both" - for Instagram only. That
rule existed so Avi could add a trending sound by hand; on Instagram he
never could, because the account is connected by Instagram login and Meta
rejects the music API for those. So the silent Instagram reel was shipping
with no audio at all and no way to add any. Audio 1 fixes that. TikTok still
gets a trending sound, just via the carousel's auto_add_music.

Do not make this silent again without checking that against Avi.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_reel as R, feelnothing_content as L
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
        p = R.OUT / f"fn{i}.mp4"; R.clip(h, p, d); clips.append(p); print("clip", i)
    joined = R.join(clips, R.OUT / "_fn_silent.mp4")
    R.music(joined, R._REPO / "assets" / "audio" / TRACK,
            R.OUT / "dharmalock_feelnothing_IG.mp4")
    print("done")
