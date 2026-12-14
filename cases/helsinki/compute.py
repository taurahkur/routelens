"""Compute the Helsinki graph facts for the answer set."""
import json
import math
import os
import sqlite3

DB = r"C:\Users\TAURAHKUR\Tech4Good_data\sources\SRC_022c9f4ad7d0__helsinki_graph.sqlite"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\helsinki\facts.json"


def connect():
    return sqlite3.connect(f"file:{DB}?mode=ro", uri=True)


def node_by_original(c, oid):
    c.execute("SELECT node_id, labels_json, properties_json FROM nodes WHERE original_id=?", (oid,))
    return c.fetchone()


def rings_of(c, bs_node):
    """Return the exterior/interior rings of one BoundarySurface."""
    out = []
    c.execute("SELECT relationship_type, end_node_id FROM edges WHERE start_node_id=?", (bs_node,))
    poly_ids = []
    for rel, end in c.fetchall():
        if rel == "HAS_POLYGON":
            poly_ids.append(end)
    for poly in poly_ids:
        c.execute("SELECT relationship_type, end_node_id FROM edges WHERE start_node_id=?", (poly,))
        for rel, end in c.fetchall():
            if rel in ("HAS_EXTERIOR_RING", "HAS_INTERIOR_RING"):
                c.execute("SELECT properties_json FROM nodes WHERE node_id=?", (end,))
                pj = json.loads(c.fetchone()[0])
                out.append({"exterior": rel == "HAS_EXTERIOR_RING",
                            "points": parse_pos_list(pj.get("pos_list"))})
    return out


def parse_pos_list(raw):
    if not raw:
        return []
    if isinstance(raw, str):
        raw = raw.strip()
        raw = json.loads(raw) if raw.startswith("[") else raw.replace(",", " ").split()
    vals = [float(v) for v in raw]
    return [(vals[i], vals[i + 1], vals[i + 2]) for i in range(0, len(vals) - 2, 3)]


def _newell(pts):
    nx = ny = nz = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1, z1 = pts[i]
        x2, y2, z2 = pts[(i + 1) % n]
        nx += (y1 - y2) * (z1 + z2)
        ny += (z1 - z2) * (x1 + x2)
        nz += (x1 - x2) * (y1 + y2)
    return nx, ny, nz


def ring_area_3d(pts):
    if len(pts) < 3:
        return 0.0
    nx, ny, nz = _newell(pts)
    return 0.5 * math.sqrt(nx * nx + ny * ny + nz * nz)


def ring_area_plan(pts):
    if len(pts) < 3:
        return 0.0
    a = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1, _ = pts[i]
        x2, y2, _ = pts[(i + 1) % n]
        a += x1 * y2 - x2 * y1
    return abs(a) / 2.0


def ring_normal_tilt(pts):
    if len(pts) < 3:
        return 0.0
    nx, ny, nz = _newell(pts)
    norm = math.sqrt(nx * nx + ny * ny + nz * nz)
    return 0.0 if norm == 0 else math.degrees(math.acos(min(1.0, abs(nz) / norm)))


def main():
    con = connect()
    c = con.cursor()
    f = {}

    def count_label(label):
        c.execute("SELECT COUNT(*) FROM nodes WHERE labels_json LIKE ?", (f'%"{label}"%',))
        return c.fetchone()[0]

    f["counts"] = {k: count_label(k) for k in
                   ("Building", "OsmRoad", "OsmVegetation", "OsmBuilding", "OsmFeature")}
    c.execute("SELECT COUNT(*) FROM nodes WHERE labels_json='[\"Entity\", \"Building\"]'")
    f["counts"]["Building_exact"] = c.fetchone()[0]

    c.execute("SELECT properties_json FROM nodes WHERE labels_json='[\"Entity\", \"Building\"]'")
    norm, gml_present = [], 0
    for (pj,) in c.fetchall():
        d = json.loads(pj)
        sg = d.get("source_gml_id")
        if sg:
            gml_present += 1
        norm.append(sg if sg else d.get("id"))
    f["building_normalised_ids"] = len(set(norm))
    f["building_rows"] = len(norm)
    f["building_source_gml_id_present"] = gml_present

    c.execute("SELECT COUNT(*) FROM edges WHERE relationship_type='ENRICHED_BY'")
    f["enriched_by_edges"] = c.fetchone()[0]
    c.execute("SELECT COUNT(DISTINCT start_node_id) FROM edges WHERE relationship_type='ENRICHED_BY'")
    f["enriched_distinct_buildings"] = c.fetchone()[0]
    c.execute("SELECT COUNT(DISTINCT end_node_id) FROM edges WHERE relationship_type='ENRICHED_BY'")
    f["enriched_distinct_osm"] = c.fetchone()[0]

    c.execute("SELECT e.start_node_id, n.labels_json FROM edges e JOIN nodes n ON n.node_id=e.end_node_id "
              "WHERE e.relationship_type='ENRICHED_BY'")
    building_targets, other_targets = set(), set()
    for start, lab in c.fetchall():
        (building_targets if "OsmBuilding" in lab else other_targets).add(start)
    f["buildings_with_osm_building_link"] = len(building_targets)
    f["buildings_with_nonbuilding_link"] = len(other_targets)
    f["buildings_with_any_link"] = len(building_targets | other_targets)

    c.execute("SELECT properties_json FROM nodes WHERE labels_json LIKE '%\"OsmRoad\"%'")
    types = {}
    for (pj,) in c.fetchall():
        d = json.loads(pj)
        t = str(d.get("osm_type") or d.get("gtype"))
        types[t] = types.get(t, 0) + 1
    f["osmroad_by_type"] = types
    c.execute("SELECT COUNT(*) FROM nodes WHERE labels_json LIKE '%\"OsmRoad\"%' AND properties_json LIKE '%street_lamp%'")
    f["osmroad_street_lamp"] = c.fetchone()[0]
    n = 0
    for (lab, pj) in c.execute("SELECT labels_json, properties_json FROM nodes WHERE properties_json LIKE '%street_lamp%'"):
        if "OsmFurniture" in lab:
            n += 1
    f["osm_furniture_street_lamp"] = n
    n2 = 0
    for (pj,) in c.execute("SELECT properties_json FROM nodes WHERE properties_json LIKE '%street_lamp%'"):
        n2 += 1
    f["any_street_lamp_rows"] = n2

    c.execute("SELECT properties_json FROM nodes WHERE labels_json='[\"Entity\", \"Building\"]'")
    heights, missing, keys = [], 0, {}
    for (pj,) in c.fetchall():
        d = json.loads(pj)
        for key in ("measured_height", "buildingheightnn", "brec_buildingheightnn"):
            v = d.get(key)
            if v not in (None, "", "null"):
                try:
                    heights.append(float(v))
                    keys[key] = keys.get(key, 0) + 1
                except (TypeError, ValueError):
                    pass
                break
        else:
            missing += 1
    f["height_mean"] = sum(heights) / len(heights) if heights else None
    f["height_n"] = len(heights)
    f["height_missing"] = missing
    f["height_key_used"] = keys

    row = node_by_original(c, "BID_d3926519-85df-4b0f-9382-b717628195bb")
    b = json.loads(row[2])
    f["lautatarhankatu10"] = {k: b.get(k) for k in (
        "katuosoite", "brec_buildingheightnn", "highestroof", "lowestroof", "measured_height",
        "bbox_max_z", "bbox_min_z", "ground_z", "kerroksia", "osm_building_levels", "osm_shared",
        "osm_match_type", "osm_match_count", "osm_name", "osm_building", "creation_date",
        "integration_date", "valmistunut", "center_x", "center_y", "kayttotarkoitus", "tilavuus",
        "kokonaisala", "kerrosala", "description")}
    f["lautatarhankatu10"]["node"] = row[0]
    c.execute("SELECT end_node_id, COUNT(*) FROM edges WHERE relationship_type='ENRICHED_BY' "
              "AND start_node_id=? GROUP BY 1", (row[0],))
    own = c.fetchall()
    f["lautatarhankatu10_own_links"] = own
    ends = [e for e, _ in own]
    f["shared_osm_targets"] = []
    for e in ends:
        c.execute("SELECT COUNT(DISTINCT start_node_id) FROM edges WHERE relationship_type='ENRICHED_BY' AND end_node_id=?", (e,))
        cnt = c.fetchone()[0]
        c.execute("SELECT original_id, labels_json FROM nodes WHERE node_id=?", (e,))
        oid, lab = c.fetchone()
        f["shared_osm_targets"].append({"osm": oid, "labels": lab, "building_count": cnt})

    row = node_by_original(c, "BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf")
    roof_node = row[0]
    bp = json.loads(row[2])
    f["roof_building_props"] = {k: bp.get(k) for k in
                                ("roofnames", "highestroof", "lowestroof", "measured_height",
                                 "buildingheightnn", "roof_type_code")}
    c.execute("SELECT end_node_id FROM edges WHERE start_node_id=? AND relationship_type='HAS_BOUNDARY'",
              (roof_node,))
    surfaces = []
    for (bs,) in c.fetchall():
        c.execute("SELECT original_id, properties_json FROM nodes WHERE node_id=?", (bs,))
        oid, pj = c.fetchone()
        d = json.loads(pj)
        rings = rings_of(c, bs)
        if not rings:
            continue
        ext = [r for r in rings if r["exterior"]]
        inte = [r for r in rings if not r["exterior"]]
        a3 = sum(ring_area_3d(r["points"]) for r in ext) - sum(ring_area_3d(r["points"]) for r in inte)
        ap = sum(ring_area_plan(r["points"]) for r in ext) - sum(ring_area_plan(r["points"]) for r in inte)
        tilts = [ring_normal_tilt(r["points"]) for r in ext]
        surfaces.append({"faceuuid": oid.split("_")[-2], "reported_area": d.get("area"),
                         "rooforientation": d.get("rooforientation"), "roofpitch": d.get("roofpitch"),
                         "zmin": d.get("zmin"), "zmax": d.get("zmax"),
                         "n_ext": len(ext), "n_int": len(inte), "area_3d": a3, "area_plan": ap,
                         "tilt_deg": max(tilts) if tilts else None,
                         "all_keys": sorted(d.keys()),
                         "n_points": sum(len(r["points"]) for r in ext)})
    f["roof_surfaces"] = surfaces
    rooflike = [s for s in surfaces if s["rooforientation"] is not None]
    f["roof_only"] = rooflike
    if rooflike:
        tot3 = sum(s["area_3d"] for s in rooflike)
        totp = sum(s["area_plan"] for s in rooflike)
        f["roof_total_area_3d"] = tot3
        f["roof_total_area_plan"] = totp
        f["roof_total_reported"] = sum(float(s["reported_area"]) for s in rooflike)
        f["roof_panels_60pct_kwp"] = tot3 * 0.60 * 200 / 1000.0
        if totp:
            f["plan_understatement_pct"] = (tot3 - totp) / totp * 100.0

    row = node_by_original(c, "osm:relation/14189463")
    pk = json.loads(row[2])
    f["parking"] = {k: pk.get(k) for k in ("bbox", "other_tags", "location", "matched",
                                           "no_containing_building", "unmatched_reason", "name",
                                           "osm_type", "osm_kind")}
    f["parking"]["node"] = row[0]
    f["parking"]["labels"] = row[1]
    loc = pk.get("location") or {}
    coords = loc.get("coordinates") if isinstance(loc, dict) else None
    if coords:
        px, py = coords[0], coords[1]
        ox, oy = b["center_x"], b["center_y"]
        f["parking"]["distance_to_office_m"] = math.hypot(px - ox, py - oy)
        f["parking"]["dx"] = px - ox
        f["parking"]["dy"] = py - oy

    veg = {}
    for oid in ("osm:relation/64489", "osm:relation/76186"):
        d = json.loads(node_by_original(c, oid)[2])
        bb = d.get("bbox")
        veg[oid] = {"other_tags": d.get("other_tags"), "bbox": bb,
                    "bbox_area_ha": ((bb[2] - bb[0]) * (bb[3] - bb[1]) / 10000.0) if bb and len(bb) == 4 else None,
                    "name": d.get("name"), "access": d.get("access"),
                    "leisure": d.get("leisure"), "landuse": d.get("landuse")}
    f["vegetation"] = veg

    c.execute("SELECT properties_json FROM nodes WHERE labels_json='[\"Dataset\"]'")
    ds = json.loads(c.fetchone()[0])
    c.execute("SELECT properties_json FROM nodes WHERE labels_json='[\"Entity\", \"Building\"]'")
    xs, ys = [], []
    for (pj,) in c.fetchall():
        d = json.loads(pj)
        bb = d.get("bbox")
        if bb and len(bb) == 4:
            xs += [bb[0], bb[2]]
            ys += [bb[1], bb[3]]
    f["dataset_bbox"] = [ds.get("bbox_min_x"), ds.get("bbox_min_y"), ds.get("bbox_max_x"), ds.get("bbox_max_y")]
    f["building_extent"] = [min(xs), min(ys), max(xs), max(ys)] if xs else None
    f["building_extent_n"] = len(xs)

    try:
        from pyproj import Transformer
        tr = Transformer.from_crs("EPSG:3879", "EPSG:4326", always_xy=True)
        lon, lat = tr.transform(b["center_x"], b["center_y"])
        f["office_wgs84"] = {"lon": lon, "lat": lat}
    except Exception as exc:
        f["office_wgs84"] = {"error": repr(exc)}

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
