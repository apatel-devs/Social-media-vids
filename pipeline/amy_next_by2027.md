# Amy, 12/01 — the "by 2027" cut. Prepared 2026-11-30.

Avi, 2026-11-30: *"Tomorrow I want to try adding a timeline to this - if you
want to end your phone addiction and get closer to Bhagwan by 2027"*

Same deadline as `eh_post_by2027.py`, in her format. The @expandHinduism post
cannot be read against that account's 95-114 view floor, so **this is where
the timeline actually gets tested** — Amy's Instagram is doing 1,100-1,500 a
post, which is enough to tell a difference.

## The command

```
cd /home/user/smv
env -u PYTHONPATH HOME=/home/user TMPDIR=/home/user/tmp \
    PLAYWRIGHT_BROWSERS_PATH=/home/user/pw-browsers \
    python3 pipeline/amy_assemble.py \
    --clip-id 1pdyg7vlRUp0WAlQQcf_acDoe7W71kxuE \
    --start 4.05 --y 0.64 \
    --line "off your phone and" \
    --line "closer to Bhagwan" \
    --line "by 2027? get this app" \
    --out /home/user/amy/amy_by2027_tiktok.mp4 --work /home/user/amy/w5
```

Then the same again **without** `--no-music` for the Instagram cut. TikTok
ships silent as a draft so Avi can add a trending sound; Instagram keeps the
bed. See `amy_assemble.py` for why those are separate flags.

## Why these exact values

- **Clip**: folder 5 "bob cut" 1b **part 2**. 1b runs 8.1s, so it splits at
  the midpoint under the >=7s rule; part 1 went out 11/30. Staying on this
  creator until her folder is exhausted, per Avi 11/23.
- **`--y 0.64`**: this creator is framed closer than creator 3, so the 0.57
  series default puts the overlay across her mouth. 0.64 lands it at the
  collar. Verified on frames 11/29.
- **Three lines, 18/17/21 characters.** The overlay wraps at 780px, roughly
  22 characters a line. Avi's full sentence with the deadline is 64
  characters, which would run to four lines and climb over her chin. The
  split above keeps it at three and keeps his wording.

## Caption

> off your phone and closer to Bhagwan by 2027? 🙏 get this app, it locks
> everything until you pray 😭 four weeks to go
> #dharmalock #hindutok #desi #hinduism #screentime #newyear #fyp

## What to compare

11/30's cut is the control — same creator, same framing, same promise, no
deadline. Read views and likes at 48 hours against it. That is a clean test
of the timeline and the only one available, since expand's floor swallows
everything.
