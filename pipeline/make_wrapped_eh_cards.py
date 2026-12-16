"""@expandHinduism slideshow for the Wrapped/screen-time post. 2026-12-16.

Borrows the card layout with no Dharma Lock branding (see dl_cards._hdr) -
that account's premise is that Dharma Lock is somebody else's app.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, wrapped_content as L
from _guard import preflight
preflight()
B = ("EXPAND HINDUISM", "@expandhinduism", False)
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY,
                   pill=L.PILL, brand=B), D.OUT / "wreh_1_hook.png")
D.shot(D.reflection_card("GITA 2.62", ["&ldquo;Dwelling on a thing, attachment is born.",
       "Then wanting. Then anger.&rdquo;"], brand=B), D.OUT / "wreh_2_v1.png")
D.shot(D.reflection_card("GITA 2.63", ["&ldquo;Then delusion. Then memory goes.",
       "Then reason. Then you.&rdquo;"], brand=B), D.OUT / "wreh_3_v2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN, brand=B), D.OUT / "wreh_4_turn.png")
D.shot(D.reflection_card("EIGHT STEPS", ["&ldquo;You've done the first three",
       "before breakfast.&rdquo;"], brand=B), D.OUT / "wreh_5_close.png")
print("eh cards done")
