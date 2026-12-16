# -*- coding: utf-8 -*-
"""
All four accounts - "You posted your Wrapped. Not this one." 2026-12-16.

THE ANGLE
December is year-in-review season: Spotify Wrapped, top artists, books read,
everyone screenshotting their stats. The one number nobody posts is their
screen time daily average. That is the hook, and it is only live for about
three more weeks before the year-in-review moment passes.

Screen time is this account's most-used theme, so the angle had to be one
not already spent. Already used and NOT to be repeated: "your phone is not
a mandir" (11/30), "the kids won't put the iPad down" (11/14), "no skip
button" (Amy, 12/10), "off your phone and closer to Bhagwan by 2027"
(11/30, 12/08), "you'll quit by January 15" (12/08), "POV: you found a
Hindu app that blocks your socials" (11/12).

WHY 2.62-2.63 AND NOT THE USUAL SCREEN-TIME VERSES
The obvious picks are spent: 6.26 (catch the wandering mind, bring it back)
went out 11/14, and 2.67 (the mind following the senses carries away
discrimination like wind carries a boat) went out 11/29 in mandir_content.

2.62-63 is better than either for this, and had never been used here. The
commentators render it as a literal ladder - brooding on objects ->
attachment -> desire -> anger -> delusion -> loss of memory -> loss of
reason -> ruin. It is a mechanism, not a warning, and the mechanism is
exactly what a feed does. That is the whole post: Krishna is not being
quoted at the reader, he is being shown to have described the thing.

The two verses are the two verse cards, which also satisfies the standing
minimum of two verse cards per post (Avi, 2026-10-08).

CTA: YES on this one. Unlike the 12/15 ahimsa post, which shipped with no
app pitch at all, this is squarely Dharma Lock's own pitch - the product
locks the phone until you pray - so slide 5 is the normal App Store card.

FACT CHECK
  * Gita 2.62 verified via holy-bhagavad-gita.org/chapter/2/verse/62,
    vedabase.io/en/library/bg/2/62, asitis.com/2/62.html, shlokam.org and
    hinduwebsite.com. "dhyayato visayan pumsah / sangas tesupajayate /
    sangat sanjayate kamah / kamat krodho 'bhijayate."
    Mukundananda: "While contemplating on the objects of the senses, one
    develops attachment to them. Attachment leads to desire, and from
    desire arises anger."
    NOTE on wording: kama is rendered "lust" by Prabhupada and "desire" by
    Mukundananda, Jayaram V and Sargeant. The copy uses "wanting," which is
    inside the range every source gives and avoids the sexual reading
    "lust" carries in English on a post about phones.
  * Gita 2.63 verified via the same sources plus theyogainstitute.org and
    esamskriti.com. "krodhad bhavati sammohah / sammohat smrti-vibhramah /
    smrti-bhramsad buddhi-naso / buddhi-nasat pranasyati."
    "From anger comes delusion, from delusion the loss of memory, from the
    loss of memory the destruction of intelligence; from the destruction of
    intelligence he perishes."
    The eight-rung ladder framing ("brooding -> attachment -> desire ->
    anger -> delusion -> loss of memory -> loss of reason -> utter ruin")
    is esamskriti's and BAPS's own summary of 2.62-63, not an invention of
    this post. The copy says "eight steps," which matches that count.

  NOT CLAIMED: any screen-time statistic. An earlier draft wanted to assert
  an average daily figure and convert it to days-per-year. That needs a
  source, goes stale, and is weaker than the alternative - the copy tells
  the reader to open their own Settings and do the multiplication. Their
  own number is more persuasive than a cited one and cannot be wrong.

VOICE, per Avi 2026-11-23 and 2026-11-29: young adult, short lines, clear,
no riddle in the hook, scripture is the payoff.
"""
CHIP = "BHAGAVAD GITA"
# Line 3 stays short - the temple crop sits bottom-right of the hook card.
HEAD = [("YOU POSTED YOUR", False),
        ("WRAPPED.", True),
        ("NOT THIS ONE.", False)]
BODY = ["Settings. Screen Time. Daily average.",
        "Now multiply it by 365.",
        "That's the one you didn't screenshot."]
PILL = "CHAPTER 2"

V1 = dict(
    source="BHAGAVAD GITA",
    title="He mapped the first three steps",
    reference="CHAPTER 2, VERSE 62",
    gloss=["Krishna was not describing a feed.",
           "He described exactly how one works."],
    devanagari=["ध्यायतो विषयान्पुंसः सङ्गस्तेषूपजायते ।",
                "सङ्गात्सञ्जायते कामः कामात्क्रोधोऽभिजायते ॥"],
    translit="Dhyayato vishayan pumsah sangas teshupajayate",
    translation="Dwelling on a thing, attachment to it is born. From attachment comes wanting, and from wanting, anger.",
)

V2 = dict(
    source="BHAGAVAD GITA",
    title="Then he mapped where it ends",
    reference="CHAPTER 2, VERSE 63",
    gloss=["Eight steps from looking to gone.",
           "You've done the first three before breakfast."],
    devanagari=["क्रोधाद्भवति सम्मोहः सम्मोहात्स्मृतिविभ्रमः ।",
                "स्मृतिभ्रंशाद् बुद्धिनाशो बुद्धिनाशात्प्रणश्यति ॥"],
    translit="Krodhad bhavati sammohah sammohat smriti-vibhramah",
    translation="From anger, delusion. From delusion, memory goes. When memory goes, reason goes - and then so do you.",
)

TURN = ["&ldquo;You're not weak. You're on a ladder",
        "somebody mapped 2,000 years ago.&rdquo;"]

REEL_SUB = "Not this one."
REEL_CLOSE = [("CHECK THE NUMBER.", False),
              ("THEN DECIDE", False),
              ("WHO HAS WHO.", True)]
