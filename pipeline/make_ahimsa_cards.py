import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, ahimsa_content as L
from _guard import preflight
preflight()
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY, pill=L.PILL),
       D.OUT / "ah_1_hook.png")
D.shot(D.verse_card(n=1, total=2, **L.V1), D.OUT / "ah_2_verse1.png")
D.shot(D.verse_card(n=2, total=2, **L.V2), D.OUT / "ah_3_verse2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN), D.OUT / "ah_4_turn.png")
# No App Store CTA on this post. Decided with Avi 2026-12-14.
D.shot(D.reflection_card("AHIMSA", L.CLOSE), D.OUT / "ah_5_close.png")
print("cards done")
