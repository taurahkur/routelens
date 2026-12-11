"""Zürich: full computation for the 32 questions."""
import os, json, collections, math
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape, Point
from shapely.ops import transform as shp_transform
from shapely.validation import explain_validity

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
T = Transformer.from_crs("EPSG:4326", "EPSG:2056", always_xy=True)
J = lambda n: json.load(open(os.path.join(SRC, n), encoding="utf-8"))

inv = J("SRC_2af3e1e5670c__inventory.geojson")
reg = J("SRC_6d18ee871a91__register.geojson")
cr = J("SRC_abecc73b3d4f__crown-drawing-view.geojson")
pos = J("SRC_277c7db645d0__position-symbol-view.geojson")
part = J("SRC_3f651df50a11__tree-parts-view.geojson")

I = [f["properties"] for f in inv["features"]]
R = [f["properties"] for f in reg["features"]]
print("inv", len(I), "reg", len(R))

def p2056(geom):
    return shp_transform(lambda x, y, z=None: T.transform(x, y), geom)

# ---- inventory namespaces / uuid
ns = collections.Counter()
for p in I:
    b = p["baumnummer"] or ""
    ns["BK_" if b.startswith("BK_") else ("TLM3D_" if b.startswith("TLM3D_") else "other")] += 1
print("[4561842e] inventory baumnummer namespaces:", dict(ns))
print("  uuid_tlm3d empty:", sum(1 for p in I if not (p.get("uuid_tlm3d") or "").strip()))
print("[0296d851] uuid_tlm3d null/blank:", sum(1 for p in I if p.get("uuid_tlm3d") in (None, "")))
print("[fed2222d] inventory no pflanzjahr:", sum(1 for p in I if p.get("pflanzjahr") is None))
print("[be0c72a6] register kategorie:", collections.Counter(p["kategorie"] for p in R))
print("            register status:", collections.Counter(p["status"] for p in R).most_common(8))
print("[5fe569fc] register quartier ausserhalb Stadtgebiet:", sum(1 for p in R if (p.get("quartier") or "").strip() == "ausserhalb Stadtgebiet"))
print("            remaining:", len(R) - sum(1 for p in R if (p.get("quartier") or "").strip() == "ausserhalb Stadtgebiet"))
print("[e55bfe8f] register genauigkeit Unbekannte Qualitat:", collections.Counter((p.get("genauigkeit") or "").strip() for p in R).most_common())
print("[af51e25c] register geometrie_gdo empty:", sum(1 for p in R if p.get("geometrie_gdo") in (None, "")), "of", len(R))

# ---- join keys
regkeys = collections.Counter((p.get("baumnummer") or "") for p in R)
invkeys_bk = [(p.get("baumnummer") or "")[3:] for p in I if (p.get("baumnummer") or "").startswith("BK_")]
regset = set(k for k in regkeys if k)
both = sum(1 for k in invkeys_bk if k in regset)
print("[842e0d30] BK-stripped inventory keys with match in register:", both)
iuniq = set(invkeys_bk)
only_inv = len([k for k in iuniq if k not in regset])
only_reg = len([k for k in regset if k not in iuniq])
print("[3347be93] unique inv keys:", len(iuniq), "only inv:", only_inv, "only reg:", only_reg, "in both:", len(iuniq & regset))

# ---- Irchel cohort
IR = "Uni Irchel, Winterthurerstr. 190"
coh = [p for p in R if (p.get("strasse") or "").strip() == IR]
print("\n[e92d0290] Irchel records:", len(coh), "no pflanzjahr:", sum(1 for p in coh if p.get("pflanzjahr") is None))
g = collections.Counter((p.get("baumgattunglat") or "").strip() for p in coh)
print("[10441392] Irchel genus top:", g.most_common(3))
known = [p for p in coh if p.get("pflanzjahr") is not None]
ge = [p for p in known if p["pflanzjahr"] >= 2000]
print("[b3951964] Irchel known year:", len(known), ">=2000:", len(ge), "=", round(100 * len(ge) / len(known), 2), "%")

# ---- WD-10651 neighbourhood
def pt(p):
    return p["geometry"]["coordinates"]

cand = [f for f in reg["features"] if (f["properties"].get("baumnummer") or "").strip() == "WD-10651"]
print("\n[1d1103b2] WD-10651 found:", len(cand))
anchor = cand[0]["properties"]
ax, ay = T.transform(*cand[0]["geometry"]["coordinates"])
pts = []
for f in reg["features"]:
    x, y = T.transform(*f["geometry"]["coordinates"])
    d = math.hypot(x - ax, y - ay)
    pts.append((d, f["properties"], (x, y)))
sel = [t for t in pts if t[0] <= 75]
print("  within 75 m:", len(sel), "| park:", sum(1 for t in sel if t[1]["status"] == "Park"), "| strasse:", sum(1 for t in sel if t[1]["status"] == "Strasse"))
print("  statuses:", collections.Counter(t[1]["status"] for t in sel).most_common(6))
post = [t for t in sel if t[1].get("pflanzjahr") is not None and t[1]["pflanzjahr"] >= 2000]
print("[538aff5b] >=2000 in circle:", len(post), "=", round(100 * len(post) / len(sel), 2), "% of", len(sel))
near = min((t for t in pts if t[0] > 0), key=lambda t: t[0])
print("[dab8e25e] nearest other:", near[1]["baumnummer"], round(near[0], 2), "m")
print("   statuses in circle:", collections.Counter(t[1]["status"] for t in sel).most_common(4))

# ---- crown drawing
areas = {}
invalid = []
for f in cr["features"]:
    g = p2056(shape(f["geometry"]))
    nm = f["properties"].get("baumnummer") or f["properties"].get("bezeichnung") or str(f["properties"])
    if not g.is_valid:
        invalid.append((nm, explain_validity(g)))
    areas[nm] = g.area
print("\n[69b883f7] crown invalid geometries:", invalid)
for k in ("SE-5521", "WO-5718", "WD-6294"):
    hit = [v for kk, v in areas.items() if k in str(kk)]
    print(f"[a2173b58] {k}: {hit}")
print("[e6e3b713] summed crown area of the 200 features:", round(sum(areas.values()), 2), "m2")
se = [v for kk, v in areas.items() if "SE-5521" in str(kk)][0]
wd = [v for kk, v in areas.items() if "WD-6294" in str(kk)][0]
print("[ae2a9995] WD-6294 minus SE-5521:", round(wd - se, 2))

# ---- 3D parts
print("\n[0b24a2ac] part counts:")
print("  props keys:", sorted(part["features"][0]["properties"].keys()))
for f in part["features"][:3]:
    print("   ", f["properties"])
vals = collections.Counter(str(f["properties"].get("bauteil") or f["properties"].get("teil") or "") for f in part["features"])
print("  component values:", vals.most_common(5))
