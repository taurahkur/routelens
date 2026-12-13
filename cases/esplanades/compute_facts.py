"""Derive the answer facts for the Esplanades IFC question cluster."""
import json
import re
import sys

sys.path.insert(0, r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades")
from shapely.geometry import Polygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

SPACES = r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\spaces.json"
GEO = r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\geometry.json"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\facts.json"

AR = "AR_Ruum"


def prop(space, suffix):
    """Property of AR_Ruum by numeric prefix (avoids non-ASCII key literals)."""
    for k, v in space["psets"].get(AR, {}).items():
        if k.startswith(suffix):
            return v
    return None


def parse_area(raw):
    """Area labels are decimal-comma strings; anything else is invalid."""
    if raw is None:
        return None
    s = str(raw).strip()
    if not re.fullmatch(r"\d+(,\d+)?", s):
        return None
    return float(s.replace(",", "."))


def main():
    spaces = json.load(open(SPACES, encoding="utf-8"))
    geo = json.load(open(GEO, encoding="utf-8"))

    facts = {}

    # ---- raw inventory ----
    facts["space_count"] = len(spaces)
    labels = [prop(s, "722_") for s in spaces]
    facts["flat_label_raw_count"] = len(labels)
    nonblank = [x for x in labels if x not in (None, "", "-")]
    facts["flat_label_distinct"] = sorted({str(int(x)) if isinstance(x, float) else str(x) for x in nonblank},
                                          key=lambda x: int(x))
    facts["flat_label_distinct_count"] = len(facts["flat_label_distinct"])

    # ---- category breakdown (Pset_SpaceCommon.Category) ----
    cat = {}
    for s in spaces:
        c = s["psets"].get("Pset_SpaceCommon", {}).get("Category")
        cat[c] = cat.get(c, 0) + 1
    facts["category_counts"] = cat

    # ---- heated / unheated flags ----
    heated = {}
    for s in spaces:
        v = prop(s, "720_")
        key = str(v)
        heated[key] = heated.get(key, 0) + 1
    facts["heated_flag_counts"] = heated
    facts["temp_room_flag_counts"] = {}
    for s in spaces:
        v = str(prop(s, "721_"))
        facts["temp_room_flag_counts"][v] = facts["temp_room_flag_counts"].get(v, 0) + 1

    # ---- area labels by storey ----
    by_storey = {}
    for s in spaces:
        raw = prop(s, "120_")
        val = parse_area(raw)
        st = s["storey"]
        rec = by_storey.setdefault(st, {"valid": [], "invalid": [], "n": 0})
        rec["n"] += 1
        if val is None:
            rec["invalid"].append((s["name"], str(raw)))
        else:
            rec["valid"].append((s["name"], val))
    facts["area_by_storey"] = {
        st: {
            "n": r["n"],
            "valid_n": len(r["valid"]),
            "valid_sum": round(sum(v for _, v in r["valid"]), 4),
            "invalid_n": len(r["invalid"]),
            "invalid": r["invalid"],
        }
        for st, r in by_storey.items()
    }

    all_invalid = [x for r in by_storey.values() for x in r["invalid"]]
    facts["area_invalid_total"] = len(all_invalid)
    facts["area_invalid_list"] = sorted(all_invalid)
    facts["area_valid_total_sum"] = round(sum(v for r in by_storey.values() for _, v in r["valid"]), 4)

    # ---- flat label 1 selection ----
    sel = []
    for s in spaces:
        lab = prop(s, "722_")
        try:
            lab_i = int(lab)
        except (TypeError, ValueError):
            continue
        if lab_i != 1:
            continue
        sel.append({
            "name": s["name"],
            "storey": s["storey"],
            "category": s["psets"].get("Pset_SpaceCommon", {}).get("Category"),
            "longname": s["longname"],
            "area": parse_area(prop(s, "120_")),
        })
    facts["flat1"] = sel
    facts["flat1_count"] = len(sel)
    resi = [x for x in sel if x["category"] == "Residential and Recreation"]
    facts["flat1_residential"] = resi
    facts["flat1_residential_sum"] = round(sum(x["area"] for x in resi if x["area"] is not None), 4)
    facts["flat1_excluded_by_category"] = [
        {"name": x["name"], "category": x["category"], "longname": x["longname"]} for x in sel
        if x["category"] != "Residential and Recreation"
    ]
    facts["flat1_unfiltered_sum"] = round(sum(x["area"] for x in sel if x["area"] is not None), 4)

    # ---- geometry lookups ----
    byname = {}
    for s in spaces:
        byname.setdefault(s["name"], []).append(s)
    g = {}
    for guid, rec in geo.items():
        g.setdefault(rec["name"], []).append(rec)

    def g1(name):
        return g[name][0] if name in g and "error" not in g[name][0] else None

    for nm in ("119", "3-1", "3-3", "23-2"):
        facts[f"geo_{nm}"] = g1(nm)

    c = g1("119")
    if c:
        facts["corridor119"] = {
            "footprint_m2": round(c["footprint_m2"], 4),
            "aabb_m2": round(c["aabb_m2"], 4),
            "charge_eur": round(c["footprint_m2"] * 12, 2),
            "budget_eur": 800,
            "surplus_eur": round(800 - c["footprint_m2"] * 12, 2),
            "overstatement_pct": round((c["aabb_m2"] - c["footprint_m2"]) / c["footprint_m2"] * 100, 2),
            "recorded_area_label": str(prop(byname["119"][0], "120_")),
        }

    # ---- separation between rooms 3-1 and 3-3 ----
    def geom_of(name):
        s = byname[name][0]
        return s

    sep = None
    foots = json.load(open(GEO.replace("geometry", "footprints"), encoding="utf-8"))
    fid = {}
    for guid, rec in foots.items():
        fid.setdefault(rec["name"], []).append(rec["wkt"])
    if "3-1" in fid and "3-3" in fid:
        from shapely import wkt as swkt
        p1 = unary_union([swkt.loads(w) for w in fid["3-1"]])
        p3 = unary_union([swkt.loads(w) for w in fid["3-3"]])
        d = p1.distance(p3)
        facts["pair_3-1_3-3"] = {
            "distance_m": round(d, 4),
            "touching": d == 0,
            "boundary_touch": p1.touches(p3),
            "intersection_area": round(p1.intersection(p3).area, 6),
            "area_3-1": round(p1.area, 4),
            "area_3-3": round(p3.area, 4),
        }

    # ---- distinct property-name vocabulary ----
    facts["kategooria_counts"] = {}
    for s in spaces:
        v = str(prop(s, "115_"))
        facts["kategooria_counts"][v] = facts["kategooria_counts"].get(v, 0) + 1

    json.dump(facts, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(facts, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
