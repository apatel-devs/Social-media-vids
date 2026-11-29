# -*- coding: utf-8 -*-
"""
@expandHinduism countdown — "if you can't get off your phone." 2026-11-29.

THIS POST IS A DELIBERATE TEST. READ BEFORE CHANGING THE ORDER.

The account's numbers fell off a cliff. Seven-day views:
    donthaveyet .. neverknow era, first seven posts   ~300-390
    abcdkids (11/23)                                   114 views, 2 likes
    neverknow (11/28)                                  100 views, 1 like

The one thing those two low posts share and the seven stronger ones do not:
mySatsang demoted to slot 4. Every post in the ~300-390 range had mySatsang
at 1 or 2. That is exactly the risk flagged when Avi lifted the fixed-order
rule on 11/14 ("Switch the order any of the apps except dharmalock cover and
cta") - mySatsang is the only app in the list with a local, in-person hook,
and it looks like it was carrying the swipe-through.

So this post restores mySatsang to slot 1 and holds the cover layout
constant at the 11/24 variant-B shape, which is the standing default. Order
is the only variable. Two data points and a confound (the cover changed on
11/24 as well) mean this is suggestive, not proven - if this post recovers
to 300+, the order was the cause and mySatsang stays high; if it stays near
100, the cover or the account's reach is the problem and the next test moves
the cover back.

Order used here: HC5 V4 DL3 G2 MS1 - not previously used. Dharma Lock stays
at 3, which is the only pinned position (Avi, 11/14). That makes 10 of the
24 legal orders spent; record this one in
claude/expandhinduism-countdown-format.md.

TOPIC MATCHES TODAY'S OTHER TWO ACCOUNTS
Avi's 11/29 brief - "Bring your relationship with god to the mandir not your
phone" - drives the Dharma Lock reel and the Omni card today. The cover's
reader line carries the same idea so all three posts land on one message.
See pipeline/mandir_content.py for the brief and the Gita 2.67 / 12.8 fact
check behind the other two.

COVER MECHANICS, SO A REWRITE DOES NOT BREAK IT
  * Title is 16 characters, which renders at the full 104px. The title does
    not wrap - it shrinks to fit 960px - so length IS size. Do not lengthen it.
  * Subtitle is 31 characters and wraps to two lines at 64px rather than
    shrinking to a thin single line (eh_apps.py change, 11/28).
  * No emoji anywhere in cover text. Archivo Black and Inter have no emoji
    glyphs and PIL renders them as empty boxes. Emoji belong in the caption.
"""

COVER_TITLE = "Top 5 Hindu Apps"
COVER_SUB = "if you can't get off your phone"
COVER_SUB_PX = 64

# rank -> (itunes id, display name, blurb lines, screenshot index, join 1+2,
#          fraction to crop off the top of the screenshot)
APPS = [
    (5, 1321271821, "Hindu Calendar",
     ["Every vrat, tithi and festival, without", "asking your mum which day it is."], 0, False, 0.0),
    (4, 1557728556, "Vignanam",
     ["Stotras and slokas in your own script.", "Nothing to sign up for."], 0, False, 0.0),
    (3, 6761774189, "Dharma Lock",
     ["Locks your apps until you pray, then gets", "out of the way. That is the whole app."], 0, True, 0.0),
    (2, 1080562426, "Bhagavad-gita As It Is",
     ["The whole Gita, verse by verse, with the", "Sanskrit next to it."], 0, False, 0.0),
    (1, 6444313821, "mySatsang",
     ["Satsang you can actually get to, with", "people near you."], 0, False, 0.0),
]

CAPTION = ("Your phone is not a mandir 🕉️📲 Five apps that get you off it, "
           "not deeper into it. No. 1 is the one that gets you out of the house 🙏")
