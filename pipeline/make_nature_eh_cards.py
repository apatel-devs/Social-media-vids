"""@expandHinduism slideshow - New Year / nature post. 2026-12-28.
Unbranded; cover line names a FEELING, not a list (see nature_content.py)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, nature_content as L
from _guard import preflight
preflight()
B = ("EXPAND HINDUISM", "@expandhinduism", False)
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY,
                   pill=L.PILL, brand=B), D.OUT / "nteh_1_hook.png")
D.shot(D.reflection_card("GITA 3.33", ["&ldquo;Even the wise act out of their nature.",
       "What will repression accomplish?&rdquo;"], brand=B), D.OUT / "nteh_2_v1.png")
D.shot(D.reflection_card("GITA 3.34", ["&ldquo;Liking and disliking block the road.",
       "Don't hand them the wheel.&rdquo;"], brand=B), D.OUT / "nteh_3_v2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN, brand=B), D.OUT / "nteh_4_turn.png")
D.shot(D.reflection_card("THIS YEAR", ["&ldquo;Make one that runs",
       "through you, not at you.&rdquo;"], brand=B), D.OUT / "nteh_5_close.png")
print("eh cards done")
