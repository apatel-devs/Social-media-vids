# -*- coding: utf-8 -*-
"""
@expandHinduism countdown — "by 2027." Built 2026-11-30 for posting 12/01.

AVI, 2026-11-30: "Tomorrow I want to try adding a timeline to this - if you
want to end your phone addiction and get closer to Bhagwan by 2027"

So this is yesterday's post plus a deadline. A deadline is the one thing that
turns a list into something to act on now rather than bookmark, and "by 2027"
is four weeks out when this posts - it rides New Year resolution season
instead of asking the reader to imagine a vague better self.

THE TITLE IS DELIBERATELY IDENTICAL TO 11/30
    11/30  "Try These 5 Apps" / "to end your phone addiction and get closer
                                 to Bhagwan"
    12/01  "Try These 5 Apps" / "to quit your phone and get closer to
                                 Bhagwan by 2027"
The deadline is the ONLY change, which is what makes it a test of the
deadline. Do not improve the title at the same time.

WHY THE SUBTITLE IS REWORDED AND NOT JUST EXTENDED
Avi's full line with the deadline is 58 characters. The subtitle wraps at
roughly 28 characters a line at 64px, and eh_apps falls back to shrinking
everything onto one thin line past two lines - so 58 characters would have
come out small and weak, which is the opposite of what a deadline is for.
"quit your phone" carries the same meaning as "end your phone addiction" in
13 fewer characters and brings it to 51, which wraps to two full-size lines.
Nothing else was touched.

READ THE RESULT SOMEWHERE ELSE
@expandHinduism has sat at a 95-114 view floor since 11/23 regardless of
cover, order, or angle - see claude/expandhinduism-countdown-format.md, where
both the ranking-order and cover-layout explanations are recorded as tested
and dead. A deadline will not be readable against that floor either. If the
timeline is worth evaluating, evaluate it on the Amy post running the same
line today, or move the format to @dharmalockapp where the identical
carousels are doing ~1,000 views.

Order used here: G5 V4 DL3 HC2 MS1 - not previously used. mySatsang stays at
1 (the 11/29 test found no evidence slot matters, but there is no reason to
move it while the account is being diagnosed), Dharma Lock stays pinned at 3.
The order is varied from 11/30 rather than held, because two identical bodies
on consecutive days is a real cost to followers and the order is not what the
test is about. That makes 12 of 24 legal orders spent.
"""

COVER_TITLE = "Try These 5 Apps"
COVER_SUB = "to quit your phone and get closer to Bhagwan by 2027"
COVER_SUB_PX = 64

# rank -> (itunes id, display name, blurb lines, screenshot index, join 1+2,
#          fraction to crop off the top of the screenshot)
APPS = [
    (5, 1080562426, "Bhagavad-gita As It Is",
     ["The whole Gita, verse by verse, with the", "Sanskrit next to it."], 0, False, 0.0),
    (4, 1557728556, "Vignanam",
     ["Stotras and slokas in your own script.", "Nothing to sign up for."], 0, False, 0.0),
    (3, 6761774189, "Dharma Lock",
     ["Locks your apps until you pray, then gets", "out of the way. That is the whole app."], 0, True, 0.0),
    (2, 1321271821, "Hindu Calendar",
     ["Every vrat, tithi and festival, without", "asking your mum which day it is."], 0, False, 0.0),
    (1, 6444313821, "mySatsang",
     ["Satsang you can actually get to, with", "people near you."], 0, False, 0.0),
]

CAPTION = ("Off your phone and closer to Bhagwan by 2027 🕉️📲 Four weeks. These are "
           "the five on my phone. No. 1 is the one that gets you out of the house 🙏")
