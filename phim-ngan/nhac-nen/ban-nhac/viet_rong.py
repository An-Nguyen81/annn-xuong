"""Ban giai dieu gian cach thanh rong hon: tieng thap that thap, tieng ngang o giua, tieng cao ro."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
import viet_nhac as v
v.POOL = {62: "D", 64: "E", **v.POOL}
v.DICH = {"huyen": (62, 64), "nang": (62, 64), "hoi": (67,), "ngang": (69, 71), "nga": (74, 76), "sac": (74, 76)}
v.HOP_AM = {"G": (62, 67, 71, 74), "Em": (64, 67, 71, 76), "C": (64, 67, 76), "D": (62, 69, 74)}
j = json.load(open(sys.argv[1], encoding="utf-8")); abc, o, s, kh = v.viet(j["lyrics"], j["bpm"])
dem = {"Vocal": 0, "Ins": 0}; ai = None
for g in abc.split("K:G\n")[1].splitlines():
    if g.startswith("V: "): ai = g[3:]; continue
    if g.startswith("%"): continue
    for b in g.rstrip("|").split("|"):
        b = re.sub(r'"[^"]*"', "", b); assert re.fullmatch(r"([A-Ga-gz]\d+)+", b) and sum(map(int, re.findall(r"\d+", b))) == 16, b; dem[ai] += 1
assert dem["Vocal"] == dem["Ins"] == o, dem
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(abc); print(o, s, dem)
for d, c in kh[:14]: print(" ".join(f"{t}:{n}" for t, n in c))
