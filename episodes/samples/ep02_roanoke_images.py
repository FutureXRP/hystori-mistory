"""Sample: episode 2 with illustrated image scenes. Same narration as ep02_roanoke.py.
Images in images/ep02/ are AI-generated illustrations (ElevenLabs, 2026-12-22), not historical artwork."""
import copy, importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ep02_roanoke.py")
_s = importlib.util.spec_from_file_location("ep02", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
EP = copy.deepcopy(_m.EP)
S = EP["scenes"]
def drop(scene, name): scene["els"] = [e for e in scene["els"] if not (e["k"] == "motif" and e.get("name") == name)]

# 0  White wades ashore: the ship off the island
S[0].update(img="images/ep02/ship.png", img_move=(1.00, 1.10, 0.0, 0.4), img_dim=0.42)
# 2  three years earlier: the chart
drop(S[2], "ship"); S[2].update(img="images/ep02/chart.png", img_move=(1.06, 1.00, 0.3, -0.6), img_dim=0.30)
# 3  the silent settlement
drop(S[3], "houses"); S[3].update(img="images/ep02/fort.png", img_move=(1.00, 1.12, -0.3, 0.3), img_dim=0.40)
# 4  the tree: letters carved into the blank patch of the illustration
S[4]["els"] = [dict(k="big", t="C", s=0, at=0.62, size=130, c="carve", cx=398, op=0.88, fade=0.5),
               dict(k="big", t="R", s=0, at=0.72, size=130, c="carve", cx=398, op=0.88, fade=0.5),
               dict(k="big", t="O", s=0, at=0.82, size=130, c="carve", cx=398, op=0.88, fade=0.5),
               dict(k="gap", h=640),
               dict(k="label", t="CARVED INTO A TREE", s=0, at=0.0, c="ink"),
               dict(k="italic", t="Three letters.", s=0, at=0.45)]
S[4].update(img="images/ep02/tree.png", img_move=(1.0, 1.04, 0.0, 0.0), img_dim=0.95, img_bottom=900)
# 7  Croatoan, the island to the south
drop(S[7], "ship"); S[7].update(img="images/ep02/path.png", img_move=(1.00, 1.12, 0.0, -0.5), img_dim=0.36)
# 10 the ending
S[10].update(img="images/ep02/fort.png", img_move=(1.12, 1.00, 0.3, -0.3), img_dim=0.30)
# ending (runbook 3b): the question in bright text as the last word lands, and room under it for the follow prompt
_last = S[10]["els"]
_last[-1] = dict(k="italic", t="What do you think happened?", s=2, at=1.04, c="ink", size=72)
for _e in _last:
    if _e["k"] == "gap": _e["h"] = max(10, _e["h"] - 22)
