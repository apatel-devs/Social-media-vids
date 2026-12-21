"""@expandHinduism slideshow for the Christmas/Diwali post. 2026-12-21.
Unbranded - see dl_cards._hdr and christmas_content.py."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, christmas_content as L
from _guard import preflight
preflight()
B = ("EXPAND HINDUISM", "@expandhinduism", False)
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY,
                   pill=L.PILL, brand=B), D.OUT / "xmeh_1_hook.png")
D.shot(D.reflection_card("GITA 9.26", ["&ldquo;A leaf, a flower, some water.",
       "Offered with love, I take it.&rdquo;"], brand=B), D.OUT / "xmeh_2_v1.png")
D.shot(D.reflection_card("GITA 7.21", ["&ldquo;Whatever form you come with faith to,",
       "that faith I steady.&rdquo;"], brand=B), D.OUT / "xmeh_3_v2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN, brand=B), D.OUT / "xmeh_4_turn.png")
D.shot(D.reflection_card("THIS YEAR", ["&ldquo;Build the Diwali",
       "you wish you'd had.&rdquo;"], brand=B), D.OUT / "xmeh_5_close.png")
print("eh cards done")
