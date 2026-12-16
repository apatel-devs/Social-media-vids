# -*- coding: utf-8 -*-
"""
@dharmalockapp, @dharmalock_omnipeace, @expandHinduism — "That's not a win."
2026-12-15.

THE ANGLE
On 2026-12-11 a 19-year-old in swastika body armour opened fire at the
Islamic Dawah Center in Milwaukee and killed David Alston, 21, a volunteer
security guard on his first shift. He was shot dead by an armed observer.

Avi asked for a controversial post and first framed it as "a man shot a gun
in a mosque, but it still goes against Hinduism." That framing on its own
has no tension - nobody thought the shooter was Hindu, so the reader asks
"who said otherwise?" The version with tension is aimed at our OWN audience:
a part of the desi internet was quietly fine with this one, and the Gita is
the argument against them. That is the same shape as the posts that work on
this account (ABCD 4.2, "you feel nothing" 6.34) - say the thing the
audience thinks and does not say out loud.

NO APP PITCH. Decided with Avi 2026-12-14 and not revisited: Dharma Lock is
not named, there is no App Store slide, there is no download line. Slide 5
is a reflection card, NOT images/gita_grief/04_cta.png. If a future post
reuses this module, do not quietly restore the CTA slide.

THE OBJECTION THIS COPY HAS TO SURVIVE
"Krishna told Arjuna to fight." Someone will type it. It is correct and the
copy must not pretend otherwise - the Gita is explicitly not a pacifist text
and sanatandham.pages.dev states it plainly on 16.2: "The Gita does not
confuse ahimsa with inaction; Arjuna is being told to fight."

So the copy does not argue violence vs non-violence. It argues the Gita's
own category: ugra-karma (cruel deeds) vs duty. Arjuna faced armed men who
came to a battlefield to fight him. A man shooting unarmed people at prayer
is on the other list. 16.9 names that category by name and calls those who
do it enemies of the world. That is why 16.9 is the second verse card and
not a warmer one.

FACT CHECK
  * Gita 16.2 verified via holy-bhagavad-gita.org/chapter/16/verse/1-3,
    vedabase.io/en/library/bg/16/1-3, asitis.com and sacred-texts.com.
    "ahimsa satyam akrodhas tyagah santir apaisunam / daya bhutesv
    aloluptvam mardavam hrir acapalam". Every source word-splits ahimsa
    FIRST in this verse: non-violence / non-injury / harmlessness.
    NOTE: the daivi-sampad list begins at 16.1, not 16.2. The copy says
    ahimsa is first on THIS verse's list, which is true, and does not claim
    it is the first divine quality named in the chapter (that is abhayam,
    fearlessness, at 16.1).
  * Gita 16.4 verified via holy-bhagavad-gita.org/chapter/16/verse/4,
    vedabase.io/en/library/bg/16/4, asitis.com/16/4.html.
    "dambho darpo 'bhimanas ca / krodhah parusyam eva ca / ajnanam
    cabhijatasya partha sampadam asurim" - hypocrisy/pride, arrogance,
    conceit, anger, harshness, ignorance. Translations split dambha as
    either "hypocrisy" (Mukundananda) or "pride" (Prabhupada); the copy
    uses the neutral run of terms both agree on and does not lean on dambha.
  * Gita 16.9 verified via holy-bhagavad-gita.org/chapter/16/verse/9,
    vedabase.io/en/library/bg/16/9, asitis.com/16/9.html.
    "etam drstim avastabhya nastatmano 'lpa-buddhayah / prabhavanty
    ugra-karmanah ksayaya jagato 'hitah". Mukundananda: "these misdirected
    souls, with small intellect and cruel actions, arise as enemies of the
    world threatening its destruction." ugra = cruel; ahitah = enemies.

  FACTS OF THE EVENT, verified 2026-12-14 by web search across multiple
  outlets: Milwaukee; Thursday 2026-12-11; Islamic Dawah Center; shooter
  19, in ballistic armour marked with a swastika; victim David Alston, 21,
  a volunteer security guard on his first day; shooter killed by an armed
  observer. CAIR recorded a 112% rise in anti-mosque incidents in 2026.

  NOT CLAIMED: David Alston's religion. It was not established in the
  sources checked and the copy never implies it either way.
  NOT CLAIMED: that any named person or account celebrated the killing. The
  copy addresses the reader ("if any part of you felt nothing"), which is
  both safer and sharper than a statistic about a group.
  NOT CLAIMED: that Hinduism forbids all violence. See the objection note
  above - that claim is false and the copy avoids it deliberately.

VOICE, per Avi 2026-11-23 and 2026-11-29: young adult, short lines, clear,
no riddle in the hook, scripture is the payoff.
"""
CHIP = "BHAGAVAD GITA"
# Line 3 stays short: the temple crop sits bottom-right of the hook card and
# 17 chars ("THAT'S NOT A WIN.") collided with its left spire.
HEAD = [("A NAZI SHOT UP", False),
        ("A MOSQUE.", True),
        ("NOT A WIN.", False)]
BODY = ["Milwaukee, Thursday. A 21-year-old volunteer",
        "died standing at the door.",
        "Then go read the replies. Some of them are ours."]
PILL = "CHAPTER 16"

V1 = dict(
    source="BHAGAVAD GITA",
    title="Krishna lists what a godly man is made of",
    reference="CHAPTER 16, VERSE 2",
    gloss=["The first word of the verse is ahimsa.",
           "Not harming. Before anything else on it."],
    devanagari=["अहिंसा सत्यमक्रोधस्त्यागः शान्तिरपैशुनम् ।",
                "दया भूतेष्वलोलुप्त्वं मार्दवं ह्रीरचापलम् ॥"],
    translit="Ahimsa satyam akrodhas tyagah santir apaisunam",
    translation="Not harming. Truth. Freedom from anger. Letting go. Peace. No fault-finding. Compassion toward all beings. Gentleness.",
)

V2 = dict(
    source="BHAGAVAD GITA",
    title="And he has a name for the other kind",
    reference="CHAPTER 16, VERSE 9",
    gloss=["Not people who fight. People who are cruel.",
           "Krishna calls them enemies of the world."],
    devanagari=["एतां दृष्टिमवष्टभ्य नष्टात्मानोऽल्पबुद्धयः ।",
                "प्रभवन्त्युग्रकर्माणः क्षयाय जगतोऽहिताः ॥"],
    translit="Prabhavanty ugra-karmanah ksayaya jagato 'hitah",
    translation="Lost to themselves, small of mind, given to cruel deeds, they rise as enemies of the world and work for its ruin.",
)

TURN = ["&ldquo;Krishna sent Arjuna to fight armed men",
        "who came to fight him. Not this.&rdquo;"]

# Slide 5. Replaces the App Store CTA on purpose. See the docstring.
CLOSE = ["&ldquo;You don't get to call it dharma",
         "and enjoy this.&rdquo;"]

# @expandHinduism slides. That account borrows this layout but must carry no
# Dharma Lock branding and no app mockup (see dl_cards._hdr), so the two
# verses go on reflection cards instead of the phone-screen verse cards.
EH_BRAND = ("EXPAND HINDUISM", "@expandhinduism", False)
EH_V1 = ["&ldquo;Ahimsa. Not harming.",
         "First word of Gita 16.2.&rdquo;"]
EH_V2 = ["&ldquo;Given to cruel deeds, they rise",
         "as enemies of the world. 16.9&rdquo;"]

REEL_SUB = "and some of us cheered."
REEL_CLOSE = [("AHIMSA IS FIRST", False),
              ("ON THE LIST.", False),
              ("IT ALWAYS WAS.", True)]
