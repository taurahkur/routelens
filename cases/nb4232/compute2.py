"""Remaining facts: whole-tile raster checks, point-record totals, DCC street normalisation,
class codes, and the two-area audit optimisation."""
import csv
import itertools
import json
import os

import numpy as np
import rasterio
from shapely.geometry import Point, shape
from shapely.ops import unary_union
from shapely.prepared import prep

S = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
SURF = S + r"\SRC_6341327af7f5__surface.tif"
TERR = S + r"\SRC_d6fbb6c886a0__terrain.tif"
AREAS = S + r"\SRC_157f7bbe36d1__StudyAreas.geojson"
LAZ = S + r"\SRC_f0fbee606ae6__survey.laz"
COSTS = S + r"\SRC_f717c60ec3d8__AuditCosts.csv"
DCC = S + r"\SRC_a9426f7d7b10__DCC.json"
DLR = S + r"\SRC_3670aa7c7878__DLR.json"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\nb4232\facts2.json"


def load_areas():
    d = json.load(open(AREAS, encoding="utf-8"))
    out = {}
    for f in d["features"]:
        poly = shape(f["geometry"])
        out[f["properties"]["name"]] = unary_union(poly.geoms) if poly.geom_type == "MultiPolygon" else poly
    return out


def centre_mask(T, shp, poly):
    rows, cols = np.indices(shp)
    xs = T.c + (cols + 0.5) * T.a + (rows + 0.5) * T.b
    ys = T.f + (cols + 0.5) * T.d + (rows + 0.5) * T.e
    minx, miny, maxx, maxy = poly.bounds
    cand = (xs >= minx) & (xs <= maxx) & (ys >= miny) & (ys <= maxy)
    m = np.zeros(shp, dtype=bool)
    pp = prep(poly)
    rr, cc = np.nonzero(cand)
    for r, c in zip(rr, cc):
        if pp.covers(Point(xs[r, c], ys[r, c])):
            m[r, c] = True
    return m


def main():
    f = {}
    with rasterio.open(SURF) as ds:
        surf = ds.read(1).astype(np.float64)
        T, nod = ds.transform, ds.nodata
        shp = (ds.height, ds.width)
    with rasterio.open(TERR) as dt:
        terr = dt.read(1).astype(np.float64)
        nod2 = dt.nodata
    valid = (surf != nod) & (terr != nod2) & np.isfinite(surf) & np.isfinite(terr)
    diff = surf - terr
    neg = int(np.count_nonzero(valid & (diff < 0)))
    f["valid_pairs"] = int(valid.sum())
    f["negative_pairs"] = neg
    f["negative_share_pct"] = neg / int(valid.sum()) * 100.0
    f["pixel_area_m2"] = abs(T.a * T.e)
    f["cell_size"] = [T.a, T.e]
    f["laz_header"] = None

    import laspy
    las = laspy.read(LAZ)
    hdr = las.header
    f["laz_header"] = {
        "point_count": int(hdr.point_count),
        "max_point_count": int(hdr.max_point_count()),
        "point_format": int(hdr.point_format.id),
        "version": str(hdr.version),
        "max_z": float(hdr.maxs[2]),
        "min_z": float(hdr.mins[2]),
        "maxs": [float(v) for v in hdr.maxs],
        "mins": [float(v) for v in hdr.mins],
        "parse_crs": str(hdr.parse_crs()),
        "evlrs": len(getattr(hdr, "vlrs", [])),
        "creation_date": str(getattr(hdr, "creation_date", None)),
    }
    f["density_per_km2"] = float(hdr.point_count) / 1.0
    cls = np.asarray(las.classification)
    f["classification_counts"] = {str(int(c)): int(n) for c, n in
                                  zip(*np.unique(cls, return_counts=True))}
    f["pct_code2"] = float((cls == 2).sum() / cls.size * 100.0)

    areas = load_areas()
    rows = {}
    for name, poly in areas.items():
        m = centre_mask(T, shp, poly) & valid
        v = diff[m]
        rows[name] = {"ge6_pixels": int(np.count_nonzero(v >= 6))}
    f["study_ge6_pixels"] = rows

    costs = {r["study_name"]: float(r["hypothetical_audit_cost_units"])
             for r in csv.DictReader(open(COSTS, encoding="utf-8"))}
    f["costs"] = costs

    def union_ge6(a, b):
        poly = unary_union([areas[a], areas[b]])
        m = centre_mask(T, shp, poly) & valid
        v = diff[m]
        return int(np.count_nonzero(v >= 6)), int(m.sum())

    best = None
    pairs = []
    for a, b in itertools.combinations(sorted(areas), 2):
        c = costs[a] + costs[b]
        px, npix = union_ge6(a, b)
        rec = {"a": a, "b": b, "cost": round(c, 2), "union_ge6_pixels": px,
               "union_ge6_m2": px * f["pixel_area_m2"], "within_budget": c <= 23000}
        pairs.append(rec)
        if rec["within_budget"] and (best is None or px > best["union_ge6_pixels"]):
            best = rec
    f["audit_pairs"] = sorted(pairs, key=lambda r: -r["union_ge6_pixels"])[:8]
    f["audit_best"] = best
    f["audit_north_eastern"] = next(p for p in pairs
                                    if {p["a"], p["b"]} == {"North quay study", "Eastern blocks study"})
    f["audit_budget"] = 23000
    f["cost_formula_check"] = {n: {"csv": costs[n],
                                   "formula": round(5000 + 0.08 * areas[n].area, 2)}
                               for n in areas}

    # ---- DCC street normalisation ----
    dcc = json.load(open(DCC, encoding="utf-8"))
    from collections import Counter
    norm = Counter()
    for r in dcc:
        s = r.get("Street")
        s = "" if s is None else str(s).strip().upper()
        s = " ".join(s.split())
        if s:
            norm[s] += 1
    f["dcc_top_streets"] = norm.most_common(5)
    f["dcc_fairview"] = {k: v for k, v in norm.items() if k.startswith("FAIRVIEW")}
    raw_fairview = Counter(str(r.get("Street")).strip() for r in dcc
                           if r.get("Street") and "fairview" in str(r.get("Street")).lower())
    f["dcc_fairview_raw"] = dict(raw_fairview)
    f["dcc_distinct_streets"] = len(norm)

    POOR = "Poor (Low Vitality/Extensive Defects)"
    TALL = {"15 to 20m", "20 to 25m", "Over 25m"}
    poor_street = Counter()
    for r in dcc:
        if r.get("Condition") == POOR and r.get("Height") in TALL and r.get("Species") != "Suitable Planting Location":
            s = "" if r.get("Street") is None else " ".join(str(r["Street"]).strip().upper().split())
            poor_street[s] += 1
    f["dcc_screen_top_streets"] = poor_street.most_common(5)

    # ---- species label counts ----
    dcc_sp = {str(r.get("Species")).strip() for r in dcc if r.get("Species") not in (None, "")}
    dlr = json.load(open(DLR, encoding="utf-8"))
    dlr_sp = {str(r.get("Common_nam")).strip() for r in dlr if r.get("Common_nam") not in (None, "")}
    f["dcc_distinct_species"] = len(dcc_sp)
    f["dlr_distinct_common_nam"] = len(dlr_sp)
    f["dlr_age0"] = sum(1 for r in dlr if r.get("Age") == 0)
    f["dcc_newly_planted"] = sum(1 for r in dcc if r.get("Age") == "Newly Planted (Within 5 years)")
    f["dlr_age_values"] = dict(Counter(str(r.get("Age")) for r in dlr))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()


