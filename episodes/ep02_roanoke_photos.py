"""Episode 2: The Lost Colony of Roanoke, photo version (2026-12-22). Same narration and text as ep02_roanoke.py.
Image origins and licences: episodes/ep02_sources.md. The photographs are illustrative: none was taken at Roanoke
and none shows anything from 1590."""
import copy, importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ep02_roanoke.py")
_s = importlib.util.spec_from_file_location("ep02", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
EP = copy.deepcopy(_m.EP)
S = EP["scenes"]
def drop(scene, name): scene["els"] = [e for e in scene["els"] if not (e["k"] == "motif" and e.get("name") == name)]

# 0  White wades ashore
S[0].update(img="images/ep02/beach.jpg", img_move=(1.00, 1.10, 0.2, 0.4), sat=0.5, gain=1.2, img_dim=0.50)
# 2  three years earlier: the ship home
drop(S[2], "ship"); S[2].update(img="images/ep02/tallship.jpg", img_move=(1.00, 1.10, 0.0, 0.5), sat=0.6, gain=1.25, img_dim=0.42)
# 3  the silent settlement, behind its fence of logs
drop(S[3], "houses"); S[3].update(img="images/ep02/palisade.jpg", img_move=(1.00, 1.12, -0.3, 0.3), sat=0.5, gain=1.05, img_dim=0.42)
# 4  the tree: the three letters set over the bark, in the episode's own lettering (a reconstruction, not a photo of the carving)
S[4]["els"] = [dict(k="label", t="CARVED INTO A TREE", s=0, at=0.0, c="ink"),
               dict(k="italic", t="Three letters.", s=0, at=0.45),
               dict(k="gap", h=150),
               dict(k="big", t="C", s=0, at=0.62, size=230, cx=540, op=0.92, fade=0.5),
               dict(k="big", t="R", s=0, at=0.72, size=230, cx=540, op=0.92, fade=0.5),
               dict(k="big", t="O", s=0, at=0.82, size=230, cx=540, op=0.92, fade=0.5)]
S[4].update(img="images/ep02/bark.jpg", img_move=(1.0, 1.08, 0.0, 0.2), sat=0.6, gain=0.8, img_dim=0.6, img_bottom=700)
# 5  the word on the post
S[5]["els"] = [dict(k="label", t="ON A POST OF THE FENCE", s=0, at=0.0),
               dict(k="italic", t="A single word.", s=0, at=0.55),
               dict(k="gap", h=40),
               dict(k="big", t="CROATOAN", s=1, at=0.35, size=128, c="accent")]
S[5].update(img="images/ep02/palisade.jpg", img_move=(1.16, 1.28, 0.5, -0.6), sat=0.5, gain=1.0, img_dim=0.42)
# 7  the storm that turned him back
drop(S[7], "ship"); S[7].update(img="images/ep02/storm.jpg", img_move=(1.00, 1.14, 0.0, 0.4), sea=dict(horizon=600, amp=3.6, par=36, depth=3500),
                                 sat=0.5, cold=True, gain=1.7, img_dim=0.36)
# 9  the clues: tree rings
drop(S[9], "pines"); S[9].update(img="images/ep02/rings.jpg", img_move=(1.00, 1.10, 0.0, 0.5), sat=0.6, gain=1.05, img_dim=0.44)
# 10 the ending
S[10].update(img="images/ep02/forest.jpg", img_move=(1.10, 1.00, 0.0, 0.3), sat=0.7, gain=1.9, img_dim=0.42)
# ending (runbook 3b): the question in bright text as the last word lands, and room under it for the follow prompt
_last = S[10]["els"]
_last[-1] = dict(k="italic", t="What do you think happened?", s=2, at=1.04, c="ink", size=72)
for _e in _last:
    if _e["k"] == "gap": _e["h"] = max(10, _e["h"] - 22)
