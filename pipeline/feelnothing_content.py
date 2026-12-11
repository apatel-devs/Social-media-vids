# -*- coding: utf-8 -*-
"""
@dharmalockapp and @dharmalock_omnipeace — "You feel nothing." 2026-12-11.

THE ANGLE
The thing nobody says out loud: you pray, and nothing happens inside. Two
minutes in you are thinking about work, and you quietly conclude you are bad
at this. That is the most common private experience in the whole subject and
almost no devotional content will touch it.

The Gita touches it directly, and that is why this post exists. 6.34 is
ARJUNA saying it - not a teacher describing a problem, the student admitting
he cannot do it, to Krishna's face. Then 6.35 is Krishna agreeing with him
before answering. A god conceding the point is a stronger payoff than any
amount of encouragement.

This is the same structure as the 11/25 post that did 1,029 views and 71
likes ("You don't know what to say when you pray" -> Arjuna's own words at
2.7). Arjuna admitting a weakness first is a shape that works on this
account; it is being used deliberately again, not by accident.

VOICE, per Avi 2026-11-23 and 2026-11-29: young adult, short lines, clear,
no riddle in the hook, scripture is the payoff. See abcd_content.py.

FACT CHECK
  * Gita 6.34 verified at https://vedabase.io/en/library/bg/6/34/ and
    cross-checked at holy-bhagavad-gita.org/chapter/6/verse/34 and
    asitis.com/6/34.html. "cancalam hi manah krsna pramathi balavad drdham /
    tasyaham nigraham manye vayor iva su-duskaram" - the mind is restless,
    turbulent, strong and obstinate, and harder to control than the wind.
    Mukundananda's note on the verse: "Arjun speaks for us all when he
    describes the troublesome mind."
  * Gita 6.35 verified at https://vedabase.io/en/bg/6/35 and cross-checked
    at holy-bhagavad-gita.org/chapter/6/verse/35 and asitis.com/6/35.html.
    "asamsayam maha-baho mano durnigraham calam / abhyasena tu kaunteya
    vairagyena ca grhyate" - what you say is correct, the mind is indeed
    very difficult to restrain, but by practice (abhyasa) and detachment
    (vairagya) it can be controlled.

  NOT CLAIMED: that feeling nothing is good, or that it never changes. 6.35
  says the opposite - it says the mind CAN be steadied, by two specific
  means. The copy says the blankness is not disqualifying, not that it is
  the destination.

  NOT CLAIMED: that the app fixes this. Nothing in the copy promises an
  inner experience.

  NOT CLAIMED: that vairagya means "detachment" in the casual English sense
  of not caring. It is dispassion toward sense objects. The copy renders the
  verse plainly and does not build an argument on that word.
"""
CHIP = "BHAGAVAD GITA"
# Line 3 stays short: the temple crop sits bottom-right of the hook card.
HEAD = [("YOU FEEL NOTHING", False),
        ("WHEN YOU PRAY.", True),
        ("ARJUNA SAID THAT.", False)]
BODY = ["Two minutes in, you're thinking about work.",
        "You assume that means you're doing it wrong.",
        "Arjuna said it first, to Krishna's face."]
PILL = "CHAPTER 6"

V1 = dict(
    source="BHAGAVAD GITA",
    title="Arjuna said he couldn't do it either",
    reference="CHAPTER 6, VERSE 34",
    gloss=["Not a teacher describing a problem. The",
           "student admitting it, out loud, to God."],
    devanagari=["चञ्चलं हि मनः कृष्ण प्रमाथि बलवद्दृढम् ।",
                "तस्याहं निग्रहं मन्ये वायोरिव सुदुष्करम् ॥"],
    translit="Tasyaham nigraham manye vayor iva su-duskaram",
    translation="The mind is restless, turbulent, strong and obstinate, Krishna. Holding it still seems harder to me than holding the wind.",
)

V2 = dict(
    source="BHAGAVAD GITA",
    title="Krishna doesn't argue. He agrees",
    reference="CHAPTER 6, VERSE 35",
    gloss=["No pep talk, no telling him to try harder.",
           "He says you're right, then names two things."],
    devanagari=["असंशयं महाबाहो मनो दुर्निग्रहं चलम् ।",
                "अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते ॥"],
    translit="Abhyasena tu kaunteya vairagyena ca grhyate",
    translation="What you say is true. The mind is hard to hold still. But by practice, and by letting go, it can be held.",
)

TURN = ["&ldquo;He never told Arjuna to try harder.",
        "He told him it takes practice.&rdquo;"]

REEL_SUB = "arjuna said that first."
REEL_CLOSE = [("FEELING NOTHING", False),
              ("ISN'T FAILING.", False),
              ("IT'S WHERE IT STARTS.", True)]
