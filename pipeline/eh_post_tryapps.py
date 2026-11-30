# -*- coding: utf-8 -*-
"""
@expandHinduism countdown — "to end your phone addiction." 2026-11-30.

AVI'S COPY, 2026-11-30, VERBATIM:
  "Let's try this for Amy and expand - if you want to end your phone
   addiction and get closer to Bhagwan / Try these apps."

That is a promise rather than a riddle, and it is the first cover on this
account that states a benefit outright. Every cover since 11/19 has asked the
reader a question ("Stopped Praying To Bhagwan?", "if you never know what to
pray"). This one tells them what they get. Compare the two shapes when the
numbers land - if a plain promise beats a question here, that is worth
carrying to the Dharma Lock hooks too.

HOW THE LINE WAS SPLIT, AND WHY
Avi's sentence runs 64 characters before "Try these apps". It cannot go in
the title: the title is drawn as ONE line that shrinks to fit 960px, so a
64-character title renders tiny. It cannot all go in the subtitle either -
at 64px the subtitle wraps at roughly 28 characters a line, so 64 characters
is three lines, and eh_apps falls back to shrinking it onto one thin line
past two.

So the imperative takes the big type and the condition sits under it:
    title    "Try These 5 Apps"              16 chars, renders at full 104px
    subtitle "to end your phone addiction    53 chars, wraps to two lines
              and get closer to Bhagwan"
Reading order is unchanged from what Avi wrote - the eye takes the big line
first either way, and the condition still qualifies it.

THIS IS THE SECOND READING OF THE mySATSANG TEST
The 11/29 post put mySatsang back at slot 1 after both 100-view posts had it
demoted to 4. That test is not readable until 12/01 (48 hours). This post
keeps mySatsang at 1 so the two are consistent and a recovery cannot be
confused for a one-post fluke. Do NOT demote mySatsang again until the test
is read - see claude/expandhinduism-countdown-format.md.

Order used here: V5 G4 DL3 HC2 MS1 - not previously used. Dharma Lock stays
at 3, the only pinned position. That makes 11 of the 24 legal orders spent.

MATCHING AMY
The same line runs on @amysharma_dharma today with "get this app" in place
of "try these apps", per Avi. Two accounts, one promise, different formats.
"""

COVER_TITLE = "Try These 5 Apps"
COVER_SUB = "to end your phone addiction and get closer to Bhagwan"
COVER_SUB_PX = 64

# rank -> (itunes id, display name, blurb lines, screenshot index, join 1+2,
#          fraction to crop off the top of the screenshot)
APPS = [
    (5, 1557728556, "Vignanam",
     ["Stotras and slokas in your own script.", "Nothing to sign up for."], 0, False, 0.0),
    (4, 1080562426, "Bhagavad-gita As It Is",
     ["The whole Gita, verse by verse, with the", "Sanskrit next to it."], 0, False, 0.0),
    (3, 6761774189, "Dharma Lock",
     ["Locks your apps until you pray, then gets", "out of the way. That is the whole app."], 0, True, 0.0),
    (2, 1321271821, "Hindu Calendar",
     ["Every vrat, tithi and festival, without", "asking your mum which day it is."], 0, False, 0.0),
    (1, 6444313821, "mySatsang",
     ["Satsang you can actually get to, with", "people near you."], 0, False, 0.0),
]

CAPTION = ("If you want off your phone and closer to Bhagwan 🕉️📲 these are the five "
           "on mine. No. 1 is the one that gets you out of the house 🙏")
