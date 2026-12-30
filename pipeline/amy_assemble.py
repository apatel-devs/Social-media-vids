# -*- coding: utf-8 -*-
"""
@amysharma_dharma — assemble one post: reaction clip + CTA, music baked in.

WHY THIS FILE EXISTS
--------------------
On 2026-11-05 the build container was rebuilt and the Amy working files went
with it. amy_caption.py (the overlay) was committed, but the assembly - where
the source clips live, how a long clip is split, which CTA gets appended, how
the audio is laid out - was not, so it had to be worked out again from
scratch. This file is that knowledge, committed. Re-run it.

WHERE THE SOURCES LIVE (Google Drive, link-accessible)
------------------------------------------------------
The Claude container cannot reach Drive's file hosts, but the Higgsfield
sandbox can, and these files are reachable by link:

    https://drive.google.com/uc?export=download&id=<FILE_ID>

THE PACK HAS SEVEN CREATORS, NOT ONE. "100 UGC Reactions Pack",
Drive folder 1igdcapsIM3DrAaYfGI0zzK0ur6NAVvJi, holds subfolders
1, 1a, 2, 2a, 3, 4 and 5 - a different person in each.

    1  unexplored    14Uu0hWmhVm2gHPrBubsv25nQ3D-m9hQA
    1a unexplored    17eQDqR3nUHQazGIHtytxbEUmfLKWzVc3
    2  "black hair girl"  1T5jdrlncGTuWkFl0pFL87j2kdsNPX-tS  (2a - 2g)
       - a DIFFERENT woman from folder 3 despite the name. White linen
         shirt, bright room. Checked on 11/14 before use.
    2a unexplored    1oerr4-64M7Df7Xl_bpHgD0_VuAYhaZqW
    3  "black hair"  1xIZ4QYAQwHQRBP1MxWeGmqrOdQhHPHqS   (3a - 3j)
    4  "brunette"    1dTt6b76pvJkOGat2JfJRKpYfJRR32urW   (1a - 1w, 23 clips)
    5  "bob cut"     1j_b7qW38xAKrWRO6KicnwoAUYurOVftl   (1a - 1u, 21 clips)

FOLDER 5 FILE IDS, listed in full on 2026-12-11 so nobody has to query
Drive for them again. Only 1a/1b/1c were ever written down, and building
1i on 12/11 needed a folder listing to find it.
    1a 1WWF8txeKaS7Xr_W9cvQXWhy-NRRTKwG6   1L 19lOYvUkrYEYkcpMqLOWDHkJMMPsJiR2l
    1b 1pdyg7vlRUp0WAlQQcf_acDoe7W71kxuE   1M 1e6M1IGMY3mXZ0qV6xBm1dQDeaWgk5GaW
    1c 17rC-gbPaIah7l1LqOBFqVeoNoDAgaSsc   1n 1zy80smtKcZofmhD2hCtojpb3ZkuS8Vne
    1d 1fLwqs8RyUlcwDEhorduTcnGsz0a22n6e   1o 1Nr0Ta9eHgnEI9OsOcj3CfEtqT60ycYKd
    1e 1dEfPCTx7oZBK-pw9Ng7q1MKrI8QXB7uT   1p 1CLHx9uLWewt4RvqbzbsQgaQcfEt-vVXR
    1f 1GE6dx-xW0N3UJlHE5uvsAz-QP2iVv9qv   1q 11XOrME0K-bav9DuEutsxW7OF1GkPTwj4
    1g 1tY1a55g7Pq4ddkq0WsYAy6XewQBYC8kK   1r 1a3uxWEwFblCio4gZ-LVFiCmngh4zbz7A
    1h 1lz31PQIbollEBvwYQAfD0POr0XT7dowV   1s 1NQNXUf7Vmzw4fiPAMrpYd-SM-xygeec2
    1i 1oHaxvj-zTE-A3Yl-pKUkhQBp3T06KqDP   1t 1d3EW1N0FI8memZ7d3JxUcKbb6GiJOfrM
    1j 1gmEMMVHZvNyyEJWXXj6WUscwFCVBHj8Q   1u 16a47ijllsgVVVxRnFrHVkDext7vqNbGg
    1k 1VY9j0BgHBd7Jo5lLtmrg5iOa65GiFGLU
       - fifth woman, lighter hair, striped top, indoors. Framed close
         like creator 4, so the overlay needs --y 0.64; the default 0.57
         lands on her chin.

ROTATION LOG - check this before picking a clip:
    11/08-11/12  folder 3 (3e, 3f part 1, 3f part 2)  <- the three-in-a-row
                 Avi caught
    11/12        folder 4, brunette 1a part 1
    11/14        folder 2, 2a part 1
    11/19        folder 4, brunette 1b part 1
    11/21        folder 2, 2a part 2
    11/23        folder 5, bob cut 1a part 1   (part 2 starts at 4.65s)
    11/29        folder 5, bob cut 1a part 2   (--start 4.65 --y 0.64)
    11/30        folder 5, bob cut 1b part 1   (--end 4.05 --y 0.64)
    12/07        folder 5, bob cut 1b part 2   (--start 4.05 --y 0.64)
    12/09        folder 5, bob cut 1c part 1   (--end 3.93 --y 0.64)
    12/10        folder 5, bob cut 1c part 2   (--start 3.93 --y 0.64)
    12/11        folder 5, bob cut 1i          (6.93s, no split, --y 0.64)
    12/16        folder 5, bob cut 1L part 1   (7.26s; --end 3.6325 --y 0.64)
    12/21        folder 5, bob cut 1L part 2   (--start 3.6325 --y 0.64)
    12/29        folder 5, bob cut 1r          (under 7s, no split; --y 0.64)
    12/30        folder 5, bob cut 1t part 1   (8.00s; --end 4.0 --y 0.64)

STAY ON ONE CREATOR UNTIL HER CLIPS RUN OUT. Avi, 2026-11-23: "we can keep
using same girl till it's exhausted."

CURRENT CREATOR: folder 5, "bob cut". 1a, 1b and 1c are all spent, both
halves each. 1i, 1L and 1r are spent. 1t is HALF spent: part 1 went out 12/30, part 2
(--start 4.0 --y 0.64) is built but unposted and is next - change the
overlay line, it must not read as the same post twice.

*** FOLDER 5 IS EXHAUSTED AFTER 1t PART 2. *** Avi needs to pick the next
creator before that post ships, or there is nothing queued behind it. Per
his rule (2026-11-xx) it is one creator at a time until the folder runs
out, so this is the moment to choose. Probe each new clip
before building, since most clips here have been over the 7s threshold. Only move
to another creator when she has nothing left.

WHEN TWO HALVES GO OUT CLOSE TOGETHER, CHANGE THE OVERLAY. Avi asked on
12/09 for part 2 the next day, so 1c's halves shipped about 18 hours apart.
Two halves of one take are the most similar pair this account can produce -
same creator, outfit, room, framing - and three posts that LOOKED identical
is exactly what he objected to on 11/23. Part 1 ran "Okay so my phone stays
LOCKED until I pray to Bhagwan"; part 2 ran "And no, there's no skip button.
That's kind of the point", which reads as a continuation rather than a
repeat. Do the same whenever halves land within a day or two of each other.

--y 0.64 is right for this creator. She is framed closer than creator 3, so
the series default of 0.57 puts the overlay across her mouth; 0.64 lands it
at the collar. Verified on 11/29 by pulling frames at 1.5s and 4.0s.

HOW THIS RULE GOT HERE, BECAUSE IT HAS FLIPPED ONCE ALREADY
  * 2026-10-27, Avi: "Start with 3 in order. Don't slip around." Read as
    "only ever use folder 3".
  * 2026-11-12: three posts running were the same woman in the same outfit
    in the same salon. Avi: "I see that you have been using the same
    reaction for the last 3 posts." The rule became rotate creators between
    posts.
  * 2026-11-23: asked whether we were running out of clips (we are not -
    about six source clips used of forty-plus), Avi said to stay on one
    girl until exhausted.

These are not actually in conflict, and the distinction is the thing to
keep hold of: what he objected to in November was three posts that LOOKED
identical - same shoot, same outfit, same room - not the same person
appearing twice. So staying on one creator is fine; shipping three
near-identical frames is not. Prefer clips from different shoots within
her folder where the folder has them, and check the thumbnail against the
last post before building.

The account is @amysharma_dharma, one name, so one recurring face is also
the more coherent read of it. Five different women on a singular-name
account was never a decision anybody made.

CTA clips live in a different folder, 1tm90thYotmpm_XWS9Ath-NNkERAxUM4v,
as cta 1-5.mp4. Avi picked **cta 1.mp4** on 2026-11-05. Do not swap it
without asking - a different tail would break the series.

THE RULES THIS ENCODES (from the account's standing notes)
----------------------------------------------------------
* Reaction clip FIRST, CTA appended after.
* A reaction clip of roughly 7 seconds or more is SPLIT IN TWO and becomes
  two posts. 3c is 7.48s, so part 1 is 0 -> 3.7417 and part 2 is 3.7417 ->
  end. Split at the midpoint so the two halves are reproducible without
  having to remember where the last one stopped.
* The CTA is never cut down. Avi: it may be sped up or left exactly as is.
  It ships here exactly as is, INCLUDING ITS OWN AUDIO, which is why the
  music is a bed underneath rather than a replacement.
* AUDIO POLICY, CHANGED AGAIN 2026-12-09. BOTH cuts now ship with the bed
  track and BOTH publish directly. No more TikTok drafts on this account.

  Avi, 2026-12-09: "Post tiktok too not a draft form now on. For Amy."

  So build ONE cut (no --no-music) and send the same file to Instagram and
  TikTok with tiktok.draft false. Do not build a silent TikTok cut: posted
  directly it would go out with silence over the whole reaction half and
  only the CTA voiceover at the end, which is worse than either a bed or a
  trending sound.

  WHY THE DRAFT ROUTE IS DEAD. It was costing posts. Drafts land in the
  TikTok Inbox, not Profile > Drafts, they expire after about seven days,
  and Post Bridge cannot see a draft that was published by hand - TikTok
  issues a new video id that never links back. Between 11/23 and 11/30 four
  Amy drafts went out and NONE of them appears in analytics. On 12/07 that
  was misread here as the account having gone dark since 11/21; a screenshot
  Avi sent on 12/09 proved at least one had in fact been published. Either
  way the account was unmeasurable, which is reason enough on its own.

  WHAT THIS TRADES AWAY: trending audio on TikTok, which is a real ranking
  signal there. The trade is deliberate - reliability and measurability beat
  it, and as of 12/09 this account has a pinned bed Avi picked himself off
  its best post (see MUSIC LOG). If he ever wants a trending sound on a
  particular post, build that one with --no-music and draft true as a
  one-off, and say so in the rotation log.

  Instagram could never get trending audio anyway: this account is connected
  by Instagram login, not Facebook login, so supports_instagram_music is
  false and platform_configurations.instagram.audio_id is rejected.

  Why: he asked for a gasp / "oh my god" over the reaction half. Generated
  SFX was tried and rejected (Mirelo, 11/21 and 11/23 - it is a sound-effects
  model and human vocalisation is not what it does). The better answer is
  TikTok's own trending sounds: they are free, they are already matched to
  reaction content, using one is itself a ranking signal, and a generated
  voice over a real woman's face on a close-up - where her mouth is not
  moving - is the single thing most likely to read as fake on an account
  whose whole premise is that she is genuinely surprised.

  Instagram keeps the bed because it CANNOT get trending audio here: this
  account is connected by Instagram login, not Facebook login, so
  supports_instagram_music is false and platform_configurations.instagram
  .audio_id is rejected. A silent IG reel underperforms, so the bed stays.

  This supersedes the old rule, kept below for the reasoning:
    "Nothing on this account ships silent - music is baked into both the
     Instagram and the TikTok cut. Trending audio was traded away on this
     account in exchange for hands-off scheduling."
  That trade no longer holds. Hands-off scheduling was worth more than
  trending audio when Avi was not posting by hand; he is now, and the
  TikTok draft route gets the file into the app anyway.
* Overlay: never over the face or chest, centred at the neck/collar line,
  whole block appears at once, first word capitalised. See amy_caption.py,
  whose numbers were measured off the account's own live grid.

GOTCHAS THAT COST TIME
----------------------
* iPhone .MOV carry rotation metadata that ffmpeg applies automatically.
  NEVER add a transpose filter - it double-rotates.
* The source is 3840x2160 at 60fps with rotation 90, so it presents as
  2160x3840, exactly 9:16. Scale straight to 1080x1920.
* Reaction clips have NO audio track. Concat needs a uniform audio layout,
  so silence is added to the reaction before joining or the join drops the
  CTA's audio.
* Playwright is installed in the sandbox but its browser is not, and pip is
  broken there because PYTHONPATH contains an unreadable /root. Install and
  run with the env prefix in SANDBOX_ENV below.
* Cloudflare returns a 502 on long sandbox_exec chains fairly often. The
  work usually completed - re-probe which outputs exist and resume rather
  than re-running the whole chain.

USAGE (in the Higgsfield sandbox)
---------------------------------
    python3 amy_assemble.py --clip-id <drive id> --start 3.7417 \\
        --cta-id 19Zo7NSFkAyjuwdYernyHmbviX_JrjMwN \\
        --line "Okay so it really won't" --line "open until you PRAY" \\
        --line "to Bhagwan first" --out amy_3c_part2.mp4
"""
import argparse
import pathlib
import subprocess

REPO = pathlib.Path(__file__).resolve().parent.parent

DRIVE = "https://drive.google.com/uc?export=download&id={}"

# Drive ids worth keeping at hand.
CTA_IDS = {
    "cta 1.mp4": "19Zo7NSFkAyjuwdYernyHmbviX_JrjMwN",   # Avi's pick, 2026-11-05
    "cta 2.mp4": "1jkdKwhWtP3nE6B43Ah4ztPZqE9jF954N",
    "cta 3.mp4": "19StGEpHYKMOiflRaNS1aCO2HSx0SKwgH",
    "cta 4.mp4": "1vY0YUTELXuUNo9m_Xx2agnZYN0Q_TU79",
    "cta 5.mp4": "1WqTZPSFQJW1pDknazWq6eAPye2g1FHuL",
}
CLIP_IDS = {
    "black hair 3a.mov": "1svsvsuKyQM-LUvxE_rgDseC3wB3ndB2-",
    "black hair 3b.MOV": "1FYkZDJqGDE7jATcutyNZOnG7Xrp4YqXz",
    "black hair 3c.MOV": "1cAXzit6VxX6YruIX15XFyXOL3klADfsV",
    "black hair 3d.MOV": "1lXfTAYto5mHr5OkQfsKsa4n4Fi5UJLLm",
    "black hair 3e.MOV": "1g8xx7OPdldJLZ5yq7LE-CW1rKfhFdE0m",
    "black hair 3f.MOV": "1OpSF23LJtdi6l3awVK6rw1hbSn6rGuKu",
    "black hair 3g.MOV": "1QDG1OipIu3zOAk6aFNkM9z8CFbplRgeD",
    "black hair 3h.MOV": "1mKykYgxz4RsWeD4NF8SzbpC_mG4QPMSo",
    "black hair 3j.MOV": "1Zy_hShwasSR_Mmn5ScYVkLcPVJPVzrAn",
}

# THE BED TRACK IS PINNED ON THIS ACCOUNT. Do not rotate it here.
#
# Avi, 2026-12-09, on the 11/24 Instagram reel (1,519 views - this account's
# best): "let's use the same audio as this one more times it's great. Some
# piano notes in the beginning." He identified it as #1 off an audition reel
# of all 13 beds. It is ludum-dare-30-05: a sparse solo-piano opening, and
# measurably the odd one out in the library (4% of its energy above 5kHz and
# 8 onsets in the first four seconds, against 16-19% and 27-36 for the
# full-band tracks).
#
# THIS DELIBERATELY NARROWS AN EARLIER RULE, it does not cancel it.
# On 2026-11-08 week-5 was hardcoded here and went out on three Amy reels
# running, and Avi caught it: "don't use the same music you have been for
# the past 3 reels. Use something upbeat." That complaint was about three
# posts that felt identical by accident, and about all four accounts drifting
# into one sound. A pinned signature bed on ONE account is a different thing.
# So:
#   * Amy       - pinned to the track below. Repetition is the point.
#   * DL / Omni - keep rotating. make_*_reel.py each name their own TRACK and
#                 say why; the no-repeat rule still governs those.
# If Avi ever says the Amy posts are starting to sound samey, that is the
# signal this pin has outlived itself - not a reason to quietly rotate.
#
# MUSIC LOG - fill this in on every Amy build.
# The builder takes the track as a CLI argument and nothing used to record
# what shipped, which is why nobody could answer "what was on the 11/24 post"
# on 12/09 - not Avi (the bed is muxed in, so Instagram shows it as "Original
# audio"), and not the repo. Hence this log.
#   11/24  ludum-dare-30-05        (confirmed by Avi 12/09 from the audition)
#   ...    earlier builds unrecorded; the gap is why this log exists
#   12/09  ludum-dare-30-05        pinned as the default from here
#   12/09  ludum-dare-30-05        "ok this one's staying" (1c part 1)
#   12/10  ludum-dare-30-05        "no skip button" (1c part 2)
MUSIC_DEFAULT = "ludum-dare-30-05.ogg"   # solo piano intro; PINNED, see above
MUSIC_VOL = 0.55          # sits under the CTA's own voiceover without burying it
SPLIT_THRESHOLD = 7.0     # seconds; at or above this the clip becomes two posts

# Playwright needs this in the Higgsfield sandbox; see GOTCHAS.
SANDBOX_ENV = ("env -u PYTHONPATH HOME=/home/user TMPDIR=/home/user/tmp "
               "PLAYWRIGHT_BROWSERS_PATH=/home/user/pw-browsers")

W, H, FPS = 1080, 1920, 30
FIT = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"


def run(cmd):
    subprocess.run(cmd, shell=isinstance(cmd, str), check=True)


def probe(path, stream="v:0", entries="format=duration"):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", stream,
         "-show_entries", entries, "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True)
    return out.stdout.strip()


def fetch(file_id, dest):
    dest = pathlib.Path(dest)
    if not dest.exists():
        run(["curl", "-sL", "-o", str(dest), DRIVE.format(file_id)])
    return dest


def build(clip, cta, cap_png, out, start=0.0, end=None, work=pathlib.Path("."),
          music=None, no_music=False):
    # music=None means "use the default bed"; no_music=True means no bed at
    # all, keeping only the CTA's own audio. The two are deliberately separate
    # so that forgetting --music can never silently ship a track-free cut.
    music = None if no_music else (music or (REPO / "assets" / "audio" / MUSIC_DEFAULT))
    import audio_policy; audio_policy.check(music)
    react = work / "_react.mp4"
    # No transpose: the rotation metadata is applied for us.
    cut = ["-ss", str(start)] + (["-to", str(end)] if end else [])
    run(["ffmpeg", "-v", "error", *cut, "-i", str(clip), "-i", str(cap_png),
         "-filter_complex", f"[0:v]{FIT}[v0];[v0][1:v]overlay=0:0[v]",
         "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "medium",
         "-crf", "18", "-pix_fmt", "yuv420p", "-y", str(react)])

    # ALWAYS re-encode the CTA, with the same encoder settings as the reaction
    # clip above. Do not "optimise" this into a stream copy.
    #
    # On 2026-11-09 it was switched to -c copy, on the correct observation that
    # the CTA source is already 1080x1920 at 30fps. That broke the next build:
    # a stream copy keeps the SOURCE's timebase, the reaction clip carries the
    # encoder's, and concatenating two files with mismatched timebases under
    # -c copy produces garbage timestamps. The output had the right 813 frames
    # and claimed to be 29 minutes long. Nothing errors - it just silently
    # produces an unpostable file, which is the worst kind of bug to leave in
    # a pipeline that runs unattended.
    #
    # preset veryfast is the real fix for the original complaint: it takes
    # about 19s where medium took over a minute, which is what kept the
    # Cloudflare 502s killing this step and leaving a truncated _cta.mp4.
    cta_n = work / "_cta.mp4"
    run(["ffmpeg", "-v", "error", "-i", str(cta), "-vf", FIT,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-ar", "44100", "-ac", "2", "-y", str(cta_n)])
    # Fail here, loudly, rather than three steps downstream. A killed encode
    # leaves a file with no moov atom; ffprobe then exits non-zero or returns
    # nothing, and the old code only found out at the concat.
    try:
        float(probe(cta_n, entries="format=duration"))
    except (subprocess.CalledProcessError, ValueError):
        raise RuntimeError(
            f"{cta_n} is truncated or unreadable - the encode was killed. "
            "Delete it and re-run; nothing upstream needs redoing.")

    # Reaction clips carry no audio; concat needs a matching layout.
    react_a = work / "_react_a.mp4"
    run(["ffmpeg", "-v", "error", "-f", "lavfi", "-t", probe(react),
         "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-i", str(react), "-map", "1:v", "-map", "0:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-y", str(react_a)])

    lst = work / "_list.txt"
    lst.write_text(f"file '{react_a.name}'\nfile '{cta_n.name}'\n")
    joined = work / "_joined.mp4"
    run(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(lst), "-c", "copy", "-y", str(joined)])

    # Sanity-check the join before the music goes on. A timebase mismatch
    # between the two inputs yields the right frames with nonsense timestamps,
    # and nothing upstream errors - see the CTA note above. Catch it here,
    # where the cause is still obvious.
    dur = float(probe(joined))
    expected = float(probe(react_a)) + float(probe(cta_n))
    if abs(dur - expected) > 1.0:
        raise RuntimeError(
            f"{joined} is {dur:.1f}s but its parts are {expected:.1f}s. The "
            "concat produced broken timestamps - the two inputs almost "
            "certainly have mismatched timebases. Re-encode both with the "
            "same settings rather than stream-copying either one.")

    # NO BED TRACK. Avi, 2026-11-21: "can you use no audio but don't mute it.
    # Use the natural ones."
    #
    # That is not the same as a silent cut. The reaction clip has no audio
    # track at all, so its half is silence either way; the CTA carries its own
    # voiceover, and THAT is what has to survive. So this keeps the joined
    # audio exactly as it is rather than stripping it - an -an here would kill
    # the CTA voiceover and give TikTok a file with no audio stream, which is
    # the "muted" outcome he explicitly did not want.
    #
    # This relaxes the standing rule that nothing ships silent on this account
    # (music was baked into both cuts in exchange for hands-off scheduling).
    # It is per-post, not the new default: pass --no-music when he asks.
    if music is None:
        run(["ffmpeg", "-v", "error", "-i", str(joined),
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-ar", "44100", "-ac", "2", "-y", str(out)])
        return out

    run(["ffmpeg", "-v", "error", "-i", str(joined),
         "-stream_loop", "-1", "-i", str(music),
         "-filter_complex",
         f"[1:a]volume={MUSIC_VOL},atrim=0:{dur:.3f},afade=t=in:st=0:d=0.4,"
         f"afade=t=out:st={max(dur - 0.5, 0):.3f}:d=0.5[m];"
         f"[0:a][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-ar", "44100", "-ac", "2", "-y", str(out)])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clip-id", required=True, help="Drive id of the reaction clip")
    ap.add_argument("--cta-id", default=CTA_IDS["cta 1.mp4"])
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--line", action="append", required=True,
                    help="one overlay line; repeat the flag per line")
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", default=".")
    ap.add_argument("--y", type=float, default=None,
                    help="overlay centre as a fraction of frame height. "
                         "Defaults to amy_caption.DEFAULT_Y (0.57), measured "
                         "off creator 3, who is framed wide. Creator 4 sits "
                         "much closer to camera, so 0.57 puts the text on her "
                         "chin - use about 0.66 there. Check a frame before "
                         "posting any clip from a creator you have not used.")
    ap.add_argument("--music", default=None,
                    help="bed track filename in assets/audio, or a full path. "
                         f"Defaults to {MUSIC_DEFAULT}, which is PINNED on "
                         "this account - see the MUSIC LOG above. Only pass "
                         "this if Avi asks for a different bed, and record it "
                         "in that log.")
    ap.add_argument("--no-music", action="store_true",
                    help="ship with no bed track, keeping only the CTA's own "
                         "voiceover. The reaction half is silent because those "
                         "clips carry no audio track. This is NOT a muted cut - "
                         "the file still has an audio stream. Avi asked for it "
                         "on 2026-11-21; it is per-post, not the new default.")
    a = ap.parse_args()

    if a.no_music and a.music:
        raise SystemExit("--no-music and --music are mutually exclusive")

    music = None
    if a.music:
        music = pathlib.Path(a.music)
        if not music.exists():
            music = REPO / "assets" / "audio" / a.music
        if not music.exists():
            raise SystemExit(f"no such track: {a.music}")

    work = pathlib.Path(a.work)
    work.mkdir(parents=True, exist_ok=True)
    clip = fetch(a.clip_id, work / "_clip.mov")
    cta = fetch(a.cta_id, work / "_cta_src.mp4")

    dur = float(probe(clip))
    if a.end is None and a.start == 0.0 and dur >= SPLIT_THRESHOLD:
        print(f"NOTE: this clip is {dur:.2f}s, at or over the {SPLIT_THRESHOLD}s "
              f"threshold - it should become two posts split at {dur / 2:.4f}s.")

    import sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import amy_caption as AC
    cap = (AC.caption_png(a.line, work / "_cap.png", w=W, h=H, y_frac=a.y)
           if a.y is not None else
           AC.caption_png(a.line, work / "_cap.png", w=W, h=H))

    out = build(clip, cta, cap, work / a.out, a.start, a.end, work, music,
                no_music=a.no_music)
    print(out, probe(out), "s")


if __name__ == "__main__":
    main()
