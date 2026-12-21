# -*- coding: utf-8 -*-
"""
All four accounts - "You liked Christmas more. Everyone did." 2026-12-21.

THE ANGLE
Avi picked this from three Christmas options. It is the ABCD lane that
produced the two best posts this account has ever had ("You're not a bad
Hindu, you're an interrupted one", 1,083 views; "You don't know what to say
when you pray", 1,031): say the thing the audience feels and will not say
out loud. Here that thing is - as a kid you were more excited for Christmas
than for Diwali, and you quietly concluded something was wrong with you.

WHAT THIS POST DOES NOT SAY, AND WHY
It does NOT say "Krishna approves of Christmas." That reading of 7.21 does
not survive contact with the commentaries and someone who knows chapter 7
would be right to say so. vedabase glosses tanum as "form of a demigod",
and Prabhupada's purport frames the verse around people "whose minds are
distorted by material desires" who "surrender unto demigods". Building an
interfaith blessing on top of that verse would be the same mistake as
claiming the Gita forbids all violence - see ahimsa_content.py.

So the post does not defend Christmas at all. It takes the guilt apart from
underneath instead:
  1. Christmas won because Christmas was BUILT for a child in America -
     tree, presents, two weeks off school, a story you knew by heart.
     Diwali here was a Tuesday with homework after. That is a logistics
     gap, not a faith failure. This is the actual insight and it needs no
     scripture at all.
  2. 9.26 then removes the scale argument entirely: the bar was never the
     production. A leaf, a flower, some water.
  3. 7.21 is used ONLY for the narrow, defensible claim that the capacity
     for faith is itself given - not that any object of it is equivalent.
     Phrased as "the loving itself was his", never "he blessed it".

The closing turn is the point of the whole post: nobody built Diwali for a
kid here, that is not your fault, and it is now your job.

CTA: yes, the normal App Store slide. This is an ordinary post.

FACT CHECK
  * Gita 9.26 verified via holy-bhagavad-gita.org/chapter/9/verse/26,
    vedabase.io/en/library/bg/9/26, asitis.com/9/26.html, shlokam.org,
    hinduwebsite.com, wisdomlib and vidhyamitra.
    "patram puspam phalam toyam / yo me bhaktya prayacchati / tad aham
    bhakty-upahrtam / asnami prayatatmanah."
    Mukundananda: "If one offers to Me with devotion a leaf, a flower, a
    fruit, or even water, I delightfully partake of that item offered with
    love by My devotee in pure consciousness."
    esamskriti's gloss is the one the copy leans on: "What is offered is
    not as important as how it is offered." Vaniquotes adds that these are
    things "available in every part of the world... regardless of social
    position", which is exactly the diaspora point.
  * Gita 7.21 verified via holy-bhagavad-gita.org/chapter/7/verse/21,
    vedabase.io/en/library/bg/7/21, asitis.com/7/21.html, nrenx, sanatandham
    and hinduwebsite.
    "yo yo yam yam tanum bhaktah / sraddhayarcitum icchati / tasya
    tasyacalam sraddham / tam eva vidadhamy aham."
    Rendered here close to nrenx's neutral translation: "Whatsoever form
    any devotee desires to worship with faith - that same faith of his I
    make firm and unflinching." The copy deliberately does NOT use
    Prabhupada's "demigod" gloss or his purport, and does not claim more
    than the verse's own words support. See the section above.

  NOT CLAIMED: that Hinduism and Christianity are equivalent, that Krishna
  endorses Christmas, or anything at all about Christianity. The post is
  entirely about the reader's own childhood and their own tradition.

VOICE, per Avi 2026-11-23 and 2026-11-29: young adult, short lines, clear,
no riddle in the hook, scripture is the payoff.
"""
CHIP = "BHAGAVAD GITA"
# Line 3 stays short - the temple crop sits bottom-right of the hook card.
HEAD = [("YOU LIKED", False),
        ("CHRISTMAS MORE.", True),
        ("EVERYONE DID.", False)]
BODY = ["Tree, presents, two weeks off, a story you knew.",
        "Diwali was a Tuesday. You had homework after.",
        "That was never a faith problem."]
PILL = "CHAPTER 9"

V1 = dict(
    source="BHAGAVAD GITA",
    title="The bar was never the production",
    reference="CHAPTER 9, VERSE 26",
    gloss=["Diwali couldn't compete on lights and presents.",
           "It was never trying to."],
    devanagari=["पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति ।",
                "तदहं भक्त्युपहृतमश्नामि प्रयतात्मनः ॥"],
    translit="Patram pushpam phalam toyam yo me bhaktya prayacchati",
    translation="A leaf, a flower, a fruit, some water - offered with love, I take it gladly.",
)

V2 = dict(
    source="BHAGAVAD GITA",
    title="And the loving itself was his",
    reference="CHAPTER 7, VERSE 21",
    gloss=["Wherever your faith landed as a kid,",
           "he says he is the one who steadied it."],
    devanagari=["यो यो यां यां तनुं भक्तः श्रद्धयार्चितुमिच्छति ।",
                "तस्य तस्याचलां श्रद्धां तामेव विदधाम्यहम् ॥"],
    translit="Yo yo yam yam tanum bhaktah shraddhaya architum icchati",
    translation="Whatever form a devotee wants to worship with faith, that very faith I make steady.",
)

TURN = ["&ldquo;Nobody built Diwali for a kid here.",
        "Not your fault. It's your job now.&rdquo;"]

REEL_SUB = "Everyone did."
REEL_CLOSE = [("BUILD THE ONE", False),
              ("YOU WISH", False),
              ("YOU'D HAD.", True)]
