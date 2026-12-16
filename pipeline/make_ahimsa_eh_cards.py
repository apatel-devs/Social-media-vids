"""@expandHinduism slideshow for the ahimsa post. 2026-12-15.

NOT the top-5 app countdown. Avi asked for this post to run on expand too;
a man's death cannot be slide 4 of a product ranking with Dharma Lock pinned
at 3, so this runs the same argument in expand's slideshow shape with no
ranking, no app and no Dharma Lock branding anywhere on the cards.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, ahimsa_content as L
from _guard import preflight
preflight()
B = L.EH_BRAND
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY,
                   pill=L.PILL, brand=B), D.OUT / "aheh_1_hook.png")
D.shot(D.reflection_card("GITA 16.2", L.EH_V1, brand=B), D.OUT / "aheh_2_v1.png")
D.shot(D.reflection_card("GITA 16.9", L.EH_V2, brand=B), D.OUT / "aheh_3_v2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN, brand=B), D.OUT / "aheh_4_turn.png")
D.shot(D.reflection_card("AHIMSA", L.CLOSE, brand=B), D.OUT / "aheh_5_close.png")
print("eh cards done")
