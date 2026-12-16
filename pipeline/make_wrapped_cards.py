import sys, shutil, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, wrapped_content as L
from _guard import preflight
preflight()
R = pathlib.Path(__file__).resolve().parent.parent
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY, pill=L.PILL),
       D.OUT / "wr_1_hook.png")
D.shot(D.verse_card(n=1, total=2, **L.V1), D.OUT / "wr_2_verse1.png")
D.shot(D.verse_card(n=2, total=2, **L.V2), D.OUT / "wr_3_verse2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN), D.OUT / "wr_4_turn.png")
shutil.copy(R / "images" / "gita_grief" / "04_cta.png", D.OUT / "wr_5_cta.png")
print("cards done")
