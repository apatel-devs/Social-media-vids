# -*- coding: utf-8 -*-
"""
@dharmalockapp — "God is not in your phone." 2026-11-29.

AVI SET THIS ANGLE HIMSELF, 2026-11-29, VERBATIM:
  "For dharma and Omni - lets do something simple and straightforward. No
   confusing text and be direct. Bring your relationship with god to the
   mandir not your phone. Dharmalock just helps you get back there not keep
   you on your phone."

That is the whole brief and it is a better one than what it replaced. Two
things in it are binding:

1. SIMPLE AND DIRECT. No wordplay in the hook, no line that needs a second
   read. "GOD IS NOT / IN YOUR PHONE. / GO TO THE MANDIR." is three short
   declaratives and nothing else. If a rewrite makes it cleverer, it is
   wrong.

2. THE APP IS NOT THE DESTINATION. This post argues AGAINST screen time,
   including its own. Dharma Lock locks the phone and then gets out of the
   way. Never write copy here that pitches time spent in the app, streaks,
   daily opens, or anything that sounds like engagement. The product claim
   is narrow and true: it locks your apps until you pray. It does not
   replace the mandir and the copy says so outright.

THIS REPLACES THE FOB POST
The "feel bad for making fun of that fob" hook was queued for today off
Avi's 11/23 list and abcd_content.py held it for a follow-up because it
carries a slur and asks the reader to admit something. Avi's 11/29 message
redirects to this instead. The fob line is still unbuilt and still
unapproved - do not revive it without asking him.

WHY THESE TWO VERSES
2.67 is the diagnosis and it is almost unfairly on-topic: one sense wanders,
the mind follows it, and the whole intelligence goes with it like a boat
taken by wind. That is a phone. 12.8 is the instruction - put the mind
somewhere and you will end up living there. Together they say where the
attention goes is where you end up, which is the argument for leaving the
phone behind, not for opening a nicer app.

FACT CHECK
  * Gita 2.67 verified at https://vedabase.io/en/library/bg/2/67/.
    Devanagari and transliteration taken from there verbatim:
    "indriyanam hi caratam yan mano 'nuvidhiyate / tad asya harati prajnam
    vayur navam ivambhasi." The sense: as wind carries off a boat on water,
    one wandering sense that the mind follows carries off the intelligence.
  * Gita 12.8 verified at https://vedabase.io/en/library/bg/12/8/.
    "mayy eva mana adhatsva mayi buddhim nivesaya / nivasisyasi mayy eva
    ata urdhvam na samsayah." Fix the mind on Me, engage the intelligence
    in Me, and you will live in Me - no doubt about it.

  NOT CLAIMED: that the Gita mentions phones, screens, or technology. It
  does not. 2.67 is about the senses generally. The copy applies it; it
  does not pretend the verse names the thing.

  NOT CLAIMED: that God is absent from anywhere, or located only in a
  mandir. Hindu theology does not say that and the hook does not either -
  "GO TO THE MANDIR" is an instruction to the reader about where to take
  their practice, not a claim about where God is or isn't. Do not let a
  rewrite turn this into a metaphysical assertion.

  NOT CLAIMED: that Dharma Lock makes anyone devout, or that praying
  through the app is equivalent to going. The copy's own last line concedes
  the opposite.
"""
CHIP = "BHAGAVAD GITA"
# Line 3 stays short: the temple crop sits bottom-right of the hook card.
HEAD = [("GOD IS NOT", False),
        ("IN YOUR PHONE.", True),
        ("GO TO THE MANDIR.", False)]
BODY = ["An app can't pray for you. It shouldn't try.",
        "Dharma Lock locks your phone until you pray,",
        "then gets out of the way. That's the whole app."]
PILL = "CHAPTER 2"

V1 = dict(
    source="BHAGAVAD GITA",
    title="One thing pulls. The whole mind follows",
    reference="CHAPTER 2, VERSE 67",
    gloss=["A boat does not drift on its own. The wind",
           "takes it. Attention works the same way."],
    devanagari=["इन्द्रियाणां हि चरतां यन्मनोऽनुविधीयते ।",
                "तदस्य हरति प्रज्ञां वायुर्नावमिवाम्भसि ॥"],
    translit="Tad asya harati prajnam vayur navam ivambhasi",
    translation="As wind carries off a boat on the water, one wandering sense the mind follows carries off your judgment.",
)

V2 = dict(
    source="BHAGAVAD GITA",
    title="Put your mind somewhere. You'll end up there",
    reference="CHAPTER 12, VERSE 8",
    gloss=["Not a reward for praying. A description of",
           "what happens to whatever you look at daily."],
    devanagari=["मय्येव मन आधत्स्व मयि बुद्धिं निवेशय ।",
                "निवसिष्यसि मय्येव अत ऊर्ध्वं न संशयः ॥"],
    translit="Mayy eva mana adhatsva mayi buddhim nivesaya",
    translation="Fix your mind on Me and give Me your understanding, and you will live in Me. There is no doubt about it.",
)

TURN = ["&ldquo;Take it to the mandir.",
        "Not to your phone.&rdquo;"]

REEL_SUB = "the app is not the point."
REEL_CLOSE = [("YOUR PHONE IS", False),
              ("NOT THE POINT.", False),
              ("THE MANDIR IS.", True)]
