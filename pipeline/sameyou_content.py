# -*- coding: utf-8 -*-
"""
All four accounts - "New year. Same you. Good." 2026-12-30.

THE ANGLE
Avi asked for blunt, and gave the line: "new year same you", plus a second
beat, "are you lost or where you need to be". Both are in here - the first
is the hook, the second is the closing turn.

"New year, same you" as a pure dunk has nowhere to land, so the post turns
it: said as an insult every January, and Krishna uses the unchanging "you"
to mean something entirely different and much better. The reader can change
the habit. They were never going to change the self, and they do not need
to. Then Avi's second line closes it: you are not lost, you set it down.

THE HONESTY PROBLEM, AND HOW SLIDE 1 HANDLES IT
2.20 and 2.22 are about the atman and rebirth. They are NOT about "your
habits did not change in January". Sliding between those two senses of
"you" would be a pun dressed up as a teaching, and it is the kind of thing
a reader who knows chapter 2 would rightly call out.

So the post does not blur them - it names the gap and makes it the point.
BODY line 3 says outright that two different things are being called "you",
and the closing card separates them again: change the habit, not the self.
The teaching is the distinction, not a play on words.

ALREADY SPENT, DO NOT REPEAT: "You'll quit by January 15" (12/08);
"Your resolution is fighting you" 3.33/3.34 (12/29); Omni's struck line
"NEW YEAR, NEW ME." ran with "You wrote that last year. The note is still
saved." This post uses "SAME OLD ME." instead.

FACT CHECK
  * Gita 2.20 verified via vedabase.io/en/library/bg/2/20, asitis.com/2/20,
    holy-bhagavad-gita.org/chapter/2/verse/20, wisdomlib, esamskriti and
    githa.koyil.org.
    "na jayate mriyate va kadacin / nayam bhutva bhavita va na bhuyah /
    ajo nityah sasvato 'yam purano / na hanyate hanyamane sarire."
    "The Atman is neither born nor does it die at any time, nor having been
    will it cease to exist again. It is unborn, eternal, permanent and
    primeval. The Atman is not destroyed when the body is destroyed."
    vedabase word-splits: ajah unborn, nityah eternal, sasvatah permanent,
    puranah the oldest. shlokam.org adds the reading the copy leans on -
    sasvata as "always the same, never wearing down", and purana as "new
    even long ago": nothing can be added to the Self so it cannot grow,
    nothing taken away so it cannot age. That is the gloss on verse card 1.
    NOTE: Mukundananda flags that Katha Upanishad 1.2.18 is nearly
    identical. Not cited on a card - one source per card keeps it clean.
  * Gita 2.22 verified via holy-bhagavad-gita.org/chapter/2/verse/22,
    vedabase.io/en/library/bg/2/22, vedabase.net, esamskriti, githa.koyil.
    "vasamsi jirnani yatha vihaya / navani grhnati naro 'parani / tatha
    sarirani vihaya jirnany / anyani samyati navani dehi."
    Mukundananda: "As a person sheds worn-out garments and wears new ones,
    likewise, at the time of death, the soul casts off its worn-out body
    and enters a new one." His commentary is the post's own thesis, almost
    word for word: "we discard them in favor of new ones, but in doing so
    we do not change ourselves. In the same manner, the soul remains
    unchanged."

  NOT CLAIMED: that the Gita is talking about habits, personality or
  self-improvement. It is talking about the atman, and the post says so.
  The copy never implies a resolution failing is spiritually fine, only
  that the thing being insulted and the thing Krishna calls eternal are
  not the same thing.

VOICE, per Avi 2026-11-23 and 2026-11-29: young adult, short lines, clear,
no riddle in the hook, scripture is the payoff. Blunt, per 2026-12-30.
"""
CHIP = "BHAGAVAD GITA"
# All three lines are short on purpose - they render at full size and the
# bluntness is the point. Line 3 also clears the temple crop easily.
HEAD = [("NEW YEAR.", False),
        ("SAME YOU.", True),
        ("GOOD.", False)]
BODY = ["People say that to be cruel.",
        "Krishna says it to be kind.",
        "They don't mean the same 'you'."]
PILL = "CHAPTER 2"

V1 = dict(
    source="BHAGAVAD GITA",
    title="Nothing can be added to it",
    reference="CHAPTER 2, VERSE 20",
    gloss=["Unborn. Eternal. Never wearing down.",
           "It cannot grow and it cannot age."],
    devanagari=["न जायते म्रियते वा कदाचिन्नायं भूत्वा भविता वा न भूयः ।",
                "अजो नित्यः शाश्वतोऽयं पुराणो न हन्यते हन्यमाने शरीरे ॥"],
    translit="Na jayate mriyate va kadachin nayam bhutva bhavita va na bhuyah",
    translation="It is never born and it never dies. Unborn, eternal, always the same, ancient - not slain when the body is slain.",
)

V2 = dict(
    source="BHAGAVAD GITA",
    title="What gets changed is the clothes",
    reference="CHAPTER 2, VERSE 22",
    gloss=["Worn-out garments get replaced.",
           "The one wearing them does not."],
    devanagari=["वासांसि जीर्णानि यथा विहाय नवानि गृह्णाति नरोऽपराणि ।",
                "तथा शरीराणि विहाय जीर्णान्यन्यानि संयाति नवानि देही ॥"],
    translit="Vasamsi jirnani yatha vihaya navani grihnati naro 'parani",
    translation="As a person sheds worn-out clothes and puts on new ones, so the embodied self sheds a worn-out body and takes another.",
)

TURN = ["&ldquo;Change the habit, not the self.",
        "You're not lost. You set it down.&rdquo;"]

REEL_SUB = "Good."
REEL_CLOSE = [("YOU'RE NOT LOST.", False),
              ("YOU'RE WHERE", False),
              ("YOU SET IT DOWN.", True)]
