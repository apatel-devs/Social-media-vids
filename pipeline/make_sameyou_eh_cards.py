"""@expandHinduism slideshow - "new year, same you". 2026-12-30.
Cover line names a feeling that is TRUE ON THE DAY IT POSTS. The 12/29 post
used "for everyone who already broke their resolution" and did 14 views in
8h against 438 for the post before it - on Dec 29 nobody had broken one yet.
Shape (feeling, not list) was right; the feeling was wrong for the date."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dl_cards as D, sameyou_content as L
from _guard import preflight
preflight()
B = ("EXPAND HINDUISM", "@expandhinduism", False)
D.shot(D.hook_card(chip=L.CHIP, head_lines=L.HEAD, body_lines=L.BODY,
                   pill=L.PILL, brand=B), D.OUT / "syeh_1_hook.png")
D.shot(D.reflection_card("GITA 2.20", ["&ldquo;Unborn. Eternal. Never wearing down.",
       "Nothing can be added to it.&rdquo;"], brand=B), D.OUT / "syeh_2_v1.png")
D.shot(D.reflection_card("GITA 2.22", ["&ldquo;You change the clothes.",
       "Not the one wearing them.&rdquo;"], brand=B), D.OUT / "syeh_3_v2.png")
D.shot(D.reflection_card("YOUR TURN", L.TURN, brand=B), D.OUT / "syeh_4_turn.png")
D.shot(D.reflection_card("SO", ["&ldquo;Change the habit.",
       "Leave yourself alone.&rdquo;"], brand=B), D.OUT / "syeh_5_close.png")
print("eh cards done")
