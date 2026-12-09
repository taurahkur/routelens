"""Deterministic solver for the 8 RNB (Référentiel National des Bâtiments) cases."""
import json, os, math, collections
from shapely.geometry import shape, Point
from shapely.ops import transform
from pyproj import Transformer

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
REC = "SRC_c49f7085fa41__Records.json"
DET = "SRC_73c107c36dd2__BuildingDetails.json"
GEO = "SRC_19befa46a111__Buildings.geojson"

records = json.load(open(os.path.join(SRC, REC), encoding="utf-8"))
details = json.load(open(os.path.join(SRC, DET), encoding="utf-8"))
geo = json.load(open(os.path.join(SRC, GEO), encoding="utf-8"))

by_id = {r["rnb_id"]: r for r in records}
det_by_id = {d["rnb_id"]: d for d in details}
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)


def to2154(g):
    return transform(T.transform, g)


def pt2154(rec):
    lon, lat = rec["point"]["coordinates"]
    return Point(*T.transform(lon, lat))


def geom2154(rec):
    s = rec.get("shape")
    if not s:
        return None
    g = shape(s)
    if g.is_empty:
        return None
    return to2154(g)


print("records", len(records), "details", len(details), "features", len(geo["features"]))
print("unique rnb_id in records:", len(set(r["rnb_id"] for r in records)))
print("unique rnb_id in geojson:", len(set(f["properties"]["rnb_id"] for f in geo["features"])))
print("id sets equal records/geojson:", set(by_id) == set(f["properties"]["rnb_id"] for f in geo["features"]))
print("id sets equal records/details:", set(by_id) == set(det_by_id))

# ---------- shape types / polygon coverage ----------
shapes = collections.Counter(r["shape"]["type"] if r.get("shape") else None for r in records)
print("\nshape types:", dict(shapes))
poly_ids = [r["rnb_id"] for r in records if r.get("shape") and r["shape"]["type"] in ("Polygon", "MultiPolygon")]
print("polygon records:", len(poly_ids))

areas = {}
for r in records:
    g = geom2154(r)
    areas[r["rnb_id"]] = g.area if g is not None else None

meas = {k: v for k, v in areas.items() if v}
print("measurable:", len(meas), "total m2:", round(sum(meas.values()), 2), "ha:", round(sum(meas.values()) / 10000, 5))
print("mean m2:", round(sum(meas.values()) / len(meas), 2), "denominator:", len(meas))
top = sorted(meas.items(), key=lambda kv: -kv[1])[:5]
print("largest:", [(k, round(v, 2)) for k, v in top])

# Q 6590af32: hole in 2NFE43TWFY9K
r = by_id["2NFE43TWFY9K"]
raw = r["shape"]
print("\n2NFE43TWFY9K type:", raw["type"],
      "polygons:", len(raw["coordinates"]) if raw["type"] == "MultiPolygon" else 1)
rings = []
if raw["type"] == "MultiPolygon":
    for poly in raw["coordinates"]:
        rings.append(len(poly))
else:
    rings.append(len(raw["coordinates"]))
print("rings per polygon:", rings)
g = geom2154(r)
interiors = 0
if g.geom_type == "MultiPolygon":
    for p in g.geoms:
        interiors += len(p.interiors)
else:
    interiors = len(g.interiors)
print("interior rings:", interiors, "area with holes:", round(g.area, 2))
filled = g.buffer(0)
# fill holes: take exterior only
def fill_holes(poly):
    from shapely.geometry import Polygon
    return Polygon(poly.exterior)
if g.geom_type == "MultiPolygon":
    f = sum(fill_holes(p).area for p in g.geoms)
else:
    f = fill_holes(g).area
print("area filled:", round(f, 2), "overstatement:", round(f - g.area, 2))

# ---------- addresses ----------
def addr_list(rec):
    return rec.get("addresses") or []

no_addr = [r["rnb_id"] for r in records if not addr_list(r)]
missing_ban = [r["rnb_id"] for r in records
               if addr_list(r) and any(not a.get("ban_id") for a in addr_list(r))]
print("\nno address:", len(no_addr))
print("has address but >=1 missing ban_id:", len(missing_ban))
print("multi-address buildings:", sum(1 for r in records if len(addr_list(r)) > 1))
print("distinct address ids:", len(set(a["id"] for r in records for a in addr_list(r))))
print("address rows total:", sum(len(addr_list(r)) for r in records))

# 0bdc7a8d: CG81TDJ17AXG source counts
cg = by_id["CG81TDJ17AXG"]
srcs = collections.Counter(a["source"] for a in cg["addresses"])
print("\nCG81TDJ17AXG addresses:", len(cg["addresses"]), dict(srcs),
      "no ban_id:", sum(1 for a in cg["addresses"] if not a.get("ban_id")))
print("CG81TDJ17AXG address ids:", [a["id"] for a in cg["addresses"]])

# 108e75f2: 281 / 281 BIS Rue du Faubourg des Postes
fdp = [(r["rnb_id"], a) for r in records for a in addr_list(r) if "Faubourg des Postes" in (a.get("street") or "")]
for rid, a in fdp:
    print("  FdP:", rid, a["id"], a.get("street_number"), a.get("street_rep"), a.get("street"), a.get("city_zipcode"))

# bfdf71bf / cefa5fad: 59 Rue de la Drève
dreve = [(r["rnb_id"], a) for r in records for a in addr_list(r) if "Drève" in (a.get("street") or "")]
print("\nDreve links:", [(rid, a["id"], a.get("street_number"), a.get("street_rep")) for rid, a in dreve])

# fc83f7cb: postal codes + insee
pcs = sorted(set(a.get("city_zipcode") for r in records for a in addr_list(r) if a.get("city_zipcode")))
insee = sorted(set(a.get("city_insee_code") for r in records for a in addr_list(r) if a.get("city_insee_code")))
print("\npostal codes:", pcs)
print("insee codes:", insee)

# ---------- geometry questions ----------
cgp = pt2154(cg)
print("\nCG81TDJ17AXG point WGS84:", cg["point"]["coordinates"])
print("CG81TDJ17AXG point 2154:", round(cgp.x, 3), round(cgp.y, 3))

d = []
for r in records:
    if r["rnb_id"] == "CG81TDJ17AXG":
        continue
    p = pt2154(r)
    d.append((cgp.distance(p), r["rnb_id"]))
d.sort()
print("\nwithin 400m (others):", [(i, round(x, 2)) for x, i in d if x <= 400])
print("nearest:", [(i, round(x, 2)) for x, i in d[:3]])

f4 = by_id["F4MYKX9KMHRT"]
f4p = pt2154(f4)
print("\nCG cent to F4MY cent:", round(cgp.distance(f4p), 2))
gc, gf = geom2154(cg), geom2154(f4)
print("CG shape:", gc.geom_type, "F4 shape:", gf.geom_type)
print("CG-F4 min geometry gap:", round(gc.distance(gf), 2))
print("CG-F4 intersects:", gc.intersects(gf))

if len({rid for rid, _ in dreve}) == 2:
    a_id, b_id = sorted({rid for rid, _ in dreve})
    pa, pb = pt2154(by_id[a_id]), pt2154(by_id[b_id])
    ga, gb = geom2154(by_id[a_id]), geom2154(by_id[b_id])
    print("\ndreve pair:", a_id, b_id, "centroid dist:", round(pa.distance(pb), 2))
    inter = ga.intersection(gb).area
    print("overlap m2:", round(inter, 2), "| A area", round(ga.area, 2), "| B area", round(gb.area, 2),
          "| union", round(ga.union(gb).area, 2))
    print("iou:", round(inter / ga.union(gb).area, 4))

# 12899bc7: best pair summing <= 6000
vals = sorted(((v, k) for k, v in meas.items()), reverse=True)
best = None
for i in range(len(vals)):
    for j in range(i + 1, len(vals)):
        s = vals[i][0] + vals[j][0]
        if s <= 6000 and (best is None or s > best[0]):
            best = (s, vals[i], vals[j])
print("\nbest pair <=6000:", best)

# 770b31bf: visit buildings with >1 address link
multi = [r for r in records if len(addr_list(r)) > 1]
budget = sum(120 + 40 * len(addr_list(r)) for r in multi)
print("multi-address buildings:", len(multi), "budget:", budget)

# 8532ae9f: PV screen on CG
cga = areas["CG81TDJ17AXG"]
usable = 0.6 * cga
kwp = 0.20 * usable
gen = 900 * kwp
print("\nCG footprint:", round(cga, 2), "usable:", round(usable, 2),
      "kWp:", round(kwp, 2), "kWh/yr:", round(gen, 2))

# f9e5f375: letters
rows_tot = sum(len(addr_list(r)) for r in records)
distinct = len(set(a["id"] for r in records for a in addr_list(r)))
print("letters per row:", round(rows_tot * 2.40, 2), "dedup:", round(distinct * 2.40, 2),
      "saving:", round((rows_tot - distinct) * 2.40, 2))

# 033363ff: flatten addresses x ext_ids for X1MQXNXA5C4P
x1 = by_id["X1MQXNXA5C4P"]
print("\nX1MQXNXA5C4P addr:", len(x1["addresses"]), "ext:", len(x1["ext_ids"]),
      "rows:", len(x1["addresses"]) * len(x1["ext_ids"]))

# 380d7c9a: S9A8TZSDNXME lon/lat
s9 = by_id["S9A8TZSDNXME"]
print("S9A8TZSDNXME point:", s9["point"]["coordinates"], "shape:", s9["shape"]["type"])

# aece4244: area>500, >=2 addr, >=2 plots
hits = []
for d_ in details:
    rid = d_["rnb_id"]
    a = areas.get(rid) or 0
    if a > 500 and len(d_.get("addresses") or []) >= 2 and len(d_.get("plots") or []) >= 2:
        hits.append((rid, round(a, 2), len(d_["addresses"]), len(d_["plots"])))
print("\n3-condition hits:", hits)

# 289b4695: BDNB ext ref but no BD Topo
def ext_sources(rec):
    return set((e.get("source") or "") for e in (rec.get("ext_ids") or []))
bdnb_no_bdtopo = []
for r in records:
    s = ext_sources(r)
    has_bdnb = any("bdnb" in x.lower() for x in s)
    has_bdtopo = any("bdtopo" in x.lower().replace(" ", "").replace("-", "") for x in s)
    if has_bdnb and not has_bdtopo:
        bdnb_no_bdtopo.append(r["rnb_id"])
allsrc = collections.Counter(x for r in records for x in ext_sources(r))
print("\next_id sources:", dict(allsrc))
print("bdnb no bdtopo:", len(bdnb_no_bdtopo), bdnb_no_bdtopo)

# 30262197 / 3e02362a: CG BD Topo link
print("\nCG81TDJ17AXG ext_ids:")
for e in cg["ext_ids"]:
    print("  ", e)

# parcels
print("\nS9A8TZSDNXME plots:")
for p in det_by_id["S9A8TZSDNXME"].get("plots") or []:
    print("  ", json.dumps(p)[:220])
print("\nCG81TDJ17AXG plots:")
for p in det_by_id["CG81TDJ17AXG"].get("plots") or []:
    print("  ", json.dumps(p)[:220])

# 17ec9b34 / 5d428a4f / 4278567c / 76b2cf40
point_only = [r["rnb_id"] for r in records if r.get("shape") and r["shape"]["type"] == "Point"]
print("\npoint-only:", len(point_only), point_only[:10])
print("pct polygon:", round(100 * len(meas) / len(records), 2), "left out:", len(records) - len(meas))
print("is_active values:", collections.Counter(r.get("is_active") for r in records))
print("status values:", collections.Counter(r.get("status") for r in records))
print("validated_by:", collections.Counter(str(r.get("validated_by")) for r in records))
