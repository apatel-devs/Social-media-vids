"""Which bed tracks may ship, on every account.

Avi, 2026-12-09, after auditioning all thirteen beds: "Never use 2, 6, 12
ever again." Those were ludum-dare-30-08, sketchbook-2024-08-01 and
week-5---seven-reasons-why-melody. It is a permanent ban across all four
accounts, not a rotation note, so it lives in code and aborts a build rather
than sitting in a comment somebody can miss.

The banned files have also been moved to assets/audio/retired/, so a glob
over assets/audio can no longer pick one up by accident. The ban below is
the belt to that moved-file braces: a module that still names one by
filename gets a clear error instead of a confusing missing-file traceback.

Context, since two of the three have history worth not relearning:
  * week-5 is the track that was hardcoded as Amy's bed and went out on
    three reels running, which is what prompted "don't use the same music
    you have been for the past 3 reels" on 2026-11-08.
  * sketchbook was Amy's MUSIC_DEFAULT until 2026-12-09, when the bed was
    pinned to ludum-dare-30-05 (the piano intro from the 11/24 post, this
    account's best at 1,519 views). See amy_assemble.py.

Ten tracks remain. Dharma Lock and Omni reels still rotate among them and
each make_*_reel.py names its own TRACK and says why; Amy's bed is pinned.
"""
import pathlib

BANNED = {
    "ludum-dare-30-08.ogg":              "audition #2 - Avi, 2026-12-09",
    "sketchbook-2024-08-01.ogg":         "audition #6 - Avi, 2026-12-09",
    "week-5---seven-reasons-why-melody.ogg": "audition #12 - Avi, 2026-12-09",
}

AUDIO_DIR = pathlib.Path(__file__).resolve().parent.parent / "assets" / "audio"


def check(track):
    """Abort the build if `track` is a banned bed. Call before muxing."""
    if track is None:
        return track
    name = pathlib.Path(track).name
    if name in BANNED:
        raise SystemExit(
            f"\nBuild aborted: {name} is a retired bed track "
            f"({BANNED[name]}).\nIt must never ship again on any account. "
            f"Pick another from:\n  " + "\n  ".join(available()))
    return track


def available():
    """Every bed track that is still allowed, sorted."""
    return sorted(p.name for p in AUDIO_DIR.glob("*.ogg")
                  if p.name not in BANNED)
