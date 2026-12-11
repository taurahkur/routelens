"""Berlin tree register: full computation of all 32 answers."""
import os, json, math, collections, re, sqlite3, zipfile
import xml.etree.ElementTree as ET
from pyproj import Transformer

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
GML = {"park": "SRC_05a9394d05c7__anlagenbaeume.gml", "street": "SRC_3b4b65dd8e3d__strassenbaeume.gml"}
GPKG = {"park": "SRC_9f709e2c940e__anlagenbaeume.gpkg", "street": "SRC_9ca54b6f58c8__strassenbaeume.gpkg"}
GEOJSON = {"park": "SRC_532eef0afda1__anlagenbaeume.geojson", "street": "SRC_ec49599c7cc8__strassenbaeume.geojson"}


def parse(path):
    root = ET.parse(path).getroot()
    out = []
    for el in root.iter():
        if not el.tag.endswith("}member"):
            continue
        for feat in list(el):
            rec, pos = {}, None
            for child in list(feat):
                tag = child.tag.split("}")[-1]
                if tag == "boundedBy":
                    continue
                txt = (child.text or "").strip()
                if txt:
                    rec[tag] = txt
                    continue
                for sub in child.iter():
                    if sub.tag.endswith("}pos"):
                        pos = (sub.text or "").strip()
                nested = [s for s in child.iter() if s is not child]
                if not nested:
                    rec[tag] = None
            rec["_pos"] = pos
            out.append(rec)
    return out


L = {k: parse(os.path.join(SRC, f)) for k, f in GML.items()}
allrec = [("park", r) for r in L["park"]] + [("street", r) for r in L["street"]]
print("park", len(L["park"]), "street", len(L["street"]), "total", len(allrec))

NUM = lambda v: float(v) if v not in (None, "") else None

# 1 genus
gen = collections.Counter((r.get("gattung") or "").strip() for _, r in allrec)
print("\n[00805c1a] top genera:", gen.most_common(6))
print("   blank gattung:", gen.get("", 0))

# 2 Tilia by layer
for k in ("park", "street"):
    c = sum(1 for r in L[k] if (r.get("gattung") or "").strip() == "Tilia")
    print(f"[0df244bf] {k}: Tilia {c}/{len(L[k])} = {round(100*c/len(L[k]),2)}%")
tp = sum(1 for r in L["park"] if (r.get("gattung") or "").strip() == "Tilia")
ts = sum(1 for r in L["street"] if (r.get("gattung") or "").strip() == "Tilia")
print("[4440035f] pooled:", tp + ts, "/", len(allrec), "=", round(100 * (tp + ts) / len(allrec), 2),
      "| naive avg of pcts:", round((100 * tp / len(L["park"]) + 100 * ts / len(L["street"])) / 2, 2))

# 3 distinct labels
ab = {r["art_bot"].strip() for _, r in allrec if r.get("art_bot") and r["art_bot"].strip()}
gg = {r["gattung"].strip() for _, r in allrec if r.get("gattung") and r["gattung"].strip()}
print("[2e6b0310] distinct art_bot:", len(ab), "distinct gattung:", len(gg))

# 4 box
for k in ("park", "street"):
    out = []
    for r in L[k]:
        x, y = map(float, r["_pos"].split())
        if not (391000 <= x <= 392000 and 5819500 <= y <= 5820500):
            out.append((r["gisid"], x, y, x - 392000, y - 5820500, x - 391000, y - 5819500))
    print(f"[92a82540] {k} inside: {len(L[k])-len(out)} removed: {len(out)}")
    for g, x, y, dxr, dyt, dxl, dyb in out:
        print("   outside", g, "x", x, "y", y, "| over right", dxr, "| over top", dyt, "| over left", dxl, "| over bottom", dyb)

# 5 identity
print("[df8a0d48] park", len(L["park"]), "street", len(L["street"]), "sum", len(allrec))
print("   gisid distinct:", len({r["gisid"] for _, r in allrec}))

# crown circles
def rec_of(gid):
    for k, r in allrec:
        if r["gisid"] == gid:
            return k, r
    return None, None


def circ(gid):
    k, r = rec_of(gid)
    x, y = map(float, r["_pos"].split())
    d = NUM(r.get("kronedurch"))
    return k, x, y, d, r


def overlap(r1, r2, d1, d2):
    dist = math.hypot(r1[0] - r2[0], r1[1] - r2[1])
    a, b = d1 / 2, d2 / 2
    if dist >= a + b:
        return 0.0, dist
    if dist <= abs(a - b):
        return math.pi * min(a, b) ** 2, dist
    p1 = a * a * math.acos((dist * dist + a * a - b * b) / (2 * dist * a))
    p2 = b * b * math.acos((dist * dist + b * b - a * a) / (2 * dist * b))
    p3 = 0.5 * math.sqrt((-dist + a + b) * (dist + a - b) * (dist - a + b) * (dist + a + b))
    return p1 + p2 - p3, dist


k1, x1, y1, d1, _ = circ("00008100_0029b9f2")
k2, x2, y2, d2, _ = circ("00008100_0029b9f6")
print("\n[1ae0ebbd] d1", d1, "d2", d2, "centres", (x1, y1), (x2, y2))
ov, dist = overlap((x1, y1), (x2, y2), d1, d2)
print("   centre dist:", round(dist, 6), "overlap:", round(ov, 6), "->", round(ov, 2))
a1, a2 = math.pi * (d1 / 2) ** 2, math.pi * (d2 / 2) ** 2
print("   union:", round(a1 + a2 - ov, 6), "->", round(a1 + a2 - ov, 2))
print("   areas:", round(a1, 6), round(a2, 6))

k, x, y, d, r = circ("00008100_0014f10e")
print("[7ebfcde9] kronedurch", d, "area:", round(math.pi * (d / 2) ** 2, 6), "->", round(math.pi * (d / 2) ** 2, 2))
print("   stammumfg:", r.get("stammumfg"), "-> diameter cm:", round(float(r["stammumfg"]) / math.pi, 4),
      "=", round(float(r["stammumfg"]) / math.pi, 2), "cm; metres of circumference:", round(float(r["stammumfg"]) / 100, 2))

# ages
dis = []
for k, r in allrec:
    a, p = NUM(r.get("standalter")), NUM(r.get("pflanzjahr"))
    if a is not None and p is not None:
        if round(2026 - p) != round(a):
            dis.append((r["gisid"], k, a, p, 2026 - p))
print("\n[d27370df] disagreements:", len(dis), dis[:6])
both = sum(1 for _, r in allrec if NUM(r.get("standalter")) is not None and NUM(r.get("pflanzjahr")) is not None)
print("   records with both:", both)

py = [(k, r) for k, r in allrec if NUM(r.get("pflanzjahr")) is not None]
sel = [(k, r) for k, r in py if 2020 <= NUM(r["pflanzjahr"]) <= 2025]
print("[fe8da8d5] with pflanzjahr:", len(py), "2020-2025:", len(sel), "=", round(100 * len(sel) / len(py), 2), "%")

# streets
st = collections.Counter((r.get("strname") or "").strip() for k, r in allrec if k == "street")
print("\n[41f0526b] top street names:", st.most_common(6))
til = collections.Counter()
tot = collections.Counter()
for k, r in allrec:
    if k != "street":
        continue
    s = (r.get("strname") or "").strip()
    tot[s] += 1
    if (r.get("gattung") or "").strip() == "Tilia":
        til[s] += 1
elig = [(s, tot[s], til[s], 100 * til[s] / tot[s]) for s in tot if tot[s] >= 10 and 100 * til[s] / tot[s] <= 50]
elig.sort(key=lambda t: -t[3])
print("[0193ab0c] eligible streets:", len(elig))
for e in elig[:6]:
    print("   ", e)

print("\n[90267fa9]", {kk: rec_of("00008100_0022a4bf")[1].get(kk) for kk in ("gisid", "art_dtsch", "art_bot", "gattung_deutsch", "gattung")})

own = collections.Counter((r.get("eigentuemer") or "").strip() for _, r in allrec)
print("\n[3f951fa1] eigentuemer:", own.most_common(6))

# fid overlap in gpkg
print("\n[d649ef35] gpkg fids")
fids = {}
for k, f in GPKG.items():
    con = sqlite3.connect(os.path.join(SRC, f))
    try:
        names = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")]
        tables = [n for n in names if not n.startswith("gpkg_") and not n.startswith("rtree_") and not n.startswith("sqlite_")]
        for t in tables:
            cols = [c[1] for c in con.execute(f'PRAGMA table_info("{t}")')]
            if "fid" in cols:
                vals = [r[0] for r in con.execute(f'SELECT fid FROM "{t}"')]
                fids[k] = (t, vals, cols)
    finally:
        con.close()
for k, (t, v, c) in fids.items():
    print("  ", k, "table", t, "rows", len(v), "cols", c[:6])
if len(fids) == 2:
    sa, sb = set(fids["park"][1]), set(fids["street"][1])
    print("   shared fid values:", len(sa & sb), "example:", sorted(sa & sb)[:5])

# standortnr
sev = [(k, r["gisid"]) for k, r in allrec if (r.get("standortnr") or "").strip() == "7"]
print("\n[e84cd432] standortnr '7' park:", sum(1 for k, g in sev if k == "park"), "street:", sum(1 for k, g in sev if k == "street"), sev[:6])

# nulls
gd = sum(1 for _, r in allrec if r.get("gattung_deutsch") is None)
ga = sum(1 for _, r in allrec if r.get("gattung") is None)
print("\n[43f6db7e] gattung_deutsch null:", gd, "| gattung null:", ga,
      "| gattung_deutsch blank-after-trim:", sum(1 for _, r in allrec if (r.get("gattung_deutsch") or "").strip() == ""))
z = [(k, r["gisid"], r.get("kronedurch"), r.get("baumhoehe")) for k, r in allrec
     if NUM(r.get("kronedurch")) == 0 and NUM(r.get("baumhoehe")) == 0]
print("[585a7a0d] kronedurch=0 & baumhoehe=0:", z)
nop = sum(1 for _, r in allrec if r.get("pflanzjahr") is None)
noa = sum(1 for _, r in allrec if r.get("standalter") is None)
print("[ae027518] no pflanzjahr:", nop, "no standalter:", noa)
mix = [(k, r["gisid"], r.get("pflanzjahr"), r.get("standalter")) for k, r in allrec
       if r.get("pflanzjahr") is None and r.get("standalter") is not None]
print("[e6c6b765] no pflanzjahr but has standalter:", len(mix), mix[:5])

# radius
cx, cy = x, y
within = [(k, r["gisid"], math.hypot(float(r["_pos"].split()[0]) - cx, float(r["_pos"].split()[1]) - cy))
          for k, r in allrec]
inside = [w for w in within if w[2] <= 20 + 1e-9]
print("\n[2d756935] within 20 m of 00008100_0014f10e:", len(inside),
      "park:", sum(1 for w in inside if w[0] == "park"), "street:", sum(1 for w in inside if w[0] == "street"))
print("   nearest:", sorted(inside, key=lambda w: w[2])[:5])

pa = circ("00008100_00229d31")
sb = circ("00008100_0015058f")
print("\n[a964c39a] park", pa[3], "street", sb[3])
ov2, dist2 = overlap((pa[1], pa[2]), (sb[1], sb[2]), pa[3], sb[3])
print("   dist:", round(dist2, 6), "overlap:", round(ov2, 6), "gap:", round(dist2 - (pa[3] / 2 + sb[3] / 2), 6))

P = [(r["gisid"], float(r["_pos"].split()[0]), float(r["_pos"].split()[1]), NUM(r.get("kronedurch")))
     for k, r in allrec if k == "park" and NUM(r.get("kronedurch")) and NUM(r["kronedurch"]) > 0]
S = [(r["gisid"], float(r["_pos"].split()[0]), float(r["_pos"].split()[1]), NUM(r.get("kronedurch")))
     for k, r in allrec if k == "street" and NUM(r.get("kronedurch")) and NUM(r["kronedurch"]) > 0]
print("\n[c13d0d1b] positive crown records park", len(P), "street", len(S))
best = min(((math.hypot(a[1] - b[1], a[2] - b[2]), a[0], b[0]) for a in P for b in S))
print("   min distance:", round(best[0], 6), "->", round(best[0], 2), best[1], best[2])

gj = json.load(open(os.path.join(SRC, GEOJSON["park"]), encoding="utf-8"))
print("\n[cf900a74] geojson keys:", list(gj.keys())[:6], "crs:", gj.get("crs"))
f0 = gj["features"][0]
print("   feature sample:", json.dumps({k: f0[k] for k in f0 if k not in ("properties",)})[:300])
tgt = [f for f in gj["features"] if f["properties"].get("gisid") == "00008100_0014f10e"]
print("   target coords:", tgt[0]["geometry"]["coordinates"] if tgt else None)
T = Transformer.from_crs("EPSG:25833", "EPSG:4326", always_xy=True)
lon, lat = T.transform(cx, cy)
print("   25833->4326 of centre:", round(lon, 6), round(lat, 6))
