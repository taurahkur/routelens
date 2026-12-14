"""Compute the NB4232 Outer Hebrides raster and point-cloud facts.

Follows the supplied Analysis definitions exactly: float64 from the source
grids, no resampling, pixel-centre selection, hole interiors excluded, support
area = selected pixel count * native pixel size, union before counting when
areas are combined, 0 <= DSM-DTM <= 30 for the admissible statistic, and linear
interpolation for percentiles.
"""
import json
import os

import numpy as np
import rasterio
from shapely.geometry import Point, Polygon, shape
from shapely.ops import unary_union
from shapely.prepared import prep

S = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
SURF = os.path.join(S, "SRC_6341327af7f5__surface.tif")
TERR = os.path.join(S, "SRC_d6fbb6c886a0__terrain.tif")
AREAS = os.path.join(S, "SRC_157f7bbe36d1__StudyAreas.geojson")
LAZ = os.path.join(S, "SRC_f0fbee606ae6__survey.laz")
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\nb4232\facts.json"


def load_areas():
    d = json.load(open(AREAS, encoding="utf-8"))
    out = {}
    for f in d["features"]:
        poly = shape(f["geometry"])
        if poly.geom_type == "MultiPolygon":
            poly = unary_union(poly.geoms)
        out[f["properties"]["name"]] = poly
    return out


def holes_of(name):
    d = json.load(open(AREAS, encoding="utf-8"))
    for f in d["features"]:
        if f["properties"]["name"] != name:
            continue
        if f["geometry"]["type"] == "Polygon":
            return f["geometry"]["coordinates"][1:]
    return []


def read_grids():
    with rasterio.open(SURF) as ds:
        surf = ds.read(1).astype(np.float64)
        T, nod, crs, shp = ds.transform, ds.nodata, ds.crs, (ds.height, ds.width)
    with rasterio.open(TERR) as dt:
        terr = dt.read(1).astype(np.float64)
        T2, nod2 = dt.transform, dt.nodata
    assert (T.a, T.e, T.c, T.f) == (T2.a, T2.e, T2.c, T2.f), "grids differ"
    return surf, terr, T, nod, nod2, crs, shp


def centre_mask(T, shp, poly):
    """Pixels whose centre is on or inside poly; hole interiors are excluded."""
    rows, cols = np.indices(shp)
    xs = T.c + (cols + 0.5) * T.a + (rows + 0.5) * T.b
    ys = T.f + (cols + 0.5) * T.d + (rows + 0.5) * T.e
    minx, miny, maxx, maxy = poly.bounds
    cand = ((xs >= minx) & (xs <= maxx) & (ys >= miny) & (ys <= maxy))
    m = np.zeros(shp, dtype=bool)
    pp = prep(poly)
    rr, cc = np.nonzero(cand)
    for r, c in zip(rr, cc):
        if pp.covers(Point(xs[r, c], ys[r, c])):
            m[r, c] = True
    return m


def main():
    areas = load_areas()
    surf, terr, T, nod, nod2, crs, shp = read_grids()
    pixel_area = abs(T.a * T.e)
    valid = (surf != nod) & (terr != nod2) & np.isfinite(surf) & np.isfinite(terr)
    diff = np.where(valid, surf - terr, np.nan)

    facts = {"pixel_area_m2": pixel_area, "grid": list(shp), "crs": str(crs),
             "cell_size": [T.a, T.e],
             "surface_mean": float(surf[valid].mean()), "terrain_mean": float(terr[valid].mean()),
             "diff_mean_all": float(np.nanmean(diff))}
    print("grid", shp, "cell", T.a, T.e, "crs", crs)

    per = {}
    for name, poly in areas.items():
        m = centre_mask(T, shp, poly) & valid
        v = diff[m]
        v = v[~np.isnan(v)]
        adm = v[(v >= 0) & (v <= 30)]
        ge6 = v[v >= 6]
        holes = holes_of(name)
        per[name] = {
            "pixels": int(m.sum()),
            "support_area_m2": float(m.sum() * pixel_area),
            "geometric_area_m2": float(poly.area),
            "hole_area_m2": float(sum(Polygon(r).area for r in holes)),
            "n_ge6": int(ge6.size),
            "area_ge6_m2": float(ge6.size * pixel_area),
            "share_ge6_of_support": float(ge6.size / v.size) if v.size else None,
            "mean_raw": float(np.mean(v)),
            "p95_raw": float(np.percentile(v, 95)),
            "max_raw": float(np.max(v)),
            "min_raw": float(np.min(v)),
            "n_admissible": int(adm.size),
            "n_fail_admissible": int(v.size - adm.size),
            "mean_admissible": float(np.mean(adm)),
            "p95_admissible": float(np.percentile(adm, 95)),
            "support_area_admissible_m2": float(adm.size * pixel_area),
        }
        per[name]["mean_difference"] = per[name]["mean_raw"] - per[name]["mean_admissible"]
        per[name]["area_gap_vs_geometric"] = per[name]["support_area_m2"] - per[name]["geometric_area_m2"]
    facts["studies"] = per

    def union_stats(names):
        poly = unary_union([areas[n] for n in names])
        m = centre_mask(T, shp, poly) & valid
        v = diff[m]
        v = v[~np.isnan(v)]
        return {"union_pixels": int(m.sum()),
                "union_area_ge6_m2": float((v >= 6).sum() * pixel_area),
                "union_geometric_area_m2": float(poly.area)}

    u = union_stats(["North quay study", "Inspection corridor"])
    u["naive_sum_area_ge6_m2"] = per["North quay study"]["area_ge6_m2"] + per["Inspection corridor"]["area_ge6_m2"]
    u["double_counted_m2"] = u["naive_sum_area_ge6_m2"] - u["union_area_ge6_m2"]
    facts["union_north_quay_inspection"] = u

    # filling the Eastern blocks hole
    eb = areas["Eastern blocks study"]
    holes = holes_of("Eastern blocks study")
    hole_area = sum(Polygon(r).area for r in holes)
    filled = Polygon(holes[0]).union(eb) if holes else eb
    mf = centre_mask(T, shp, filled) & valid
    vf = diff[mf]
    vf = vf[~np.isnan(vf)]
    mh = centre_mask(T, shp, eb) & valid
    vh = diff[mh]
    vh = vh[~np.isnan(vh)]
    facts["eastern_hole"] = {
        "hole_geometric_area_m2": float(hole_area),
        "filled_pixels": int(mf.sum()), "unfilled_pixels": int(mh.sum()),
        "hole_pixels": int(mf.sum() - mh.sum()),
        "filled_area_ge6_m2": float((vf >= 6).sum() * pixel_area),
        "unfilled_area_ge6_m2": float((vh >= 6).sum() * pixel_area),
        "overstatement_m2": float(((vf >= 6).sum() - (vh >= 6).sum()) * pixel_area),
    }

    facts["points"] = point_stats(areas)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(facts, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(facts, indent=1, ensure_ascii=False, default=str))


def point_stats(areas):
    import laspy
    las = laspy.read(LAZ)
    x = np.asarray(las.x, dtype=np.float64)
    y = np.asarray(las.y, dtype=np.float64)
    z = np.asarray(las.z, dtype=np.float64)
    cls = np.asarray(las.classification)
    out = {"total_points": int(x.size),
           "x_range": [float(x.min()), float(x.max())],
           "y_range": [float(y.min()), float(y.max())],
           "z_range": [float(z.min()), float(z.max())],
           "point_format": int(las.header.point_format.id),
           "las_version": str(las.header.version),
           "has_crs": bool(las.header.parse_crs())}
    inside = {}
    for name, poly in areas.items():
        minx, miny, maxx, maxy = poly.bounds
        idx = np.nonzero((x >= minx) & (x <= maxx) & (y >= miny) & (y <= maxy))[0]
        pp = prep(poly)
        keep = np.array([pp.covers(Point(x[i], y[i])) for i in idx], dtype=bool)
        sel = idx[keep]
        zs = z[sel]
        c2 = cls[sel] == 2
        c9 = cls[sel] == 9
        inside[name] = {
            "records": int(sel.size),
            "class2": int(c2.sum()),
            "class2_share": float(c2.sum() / sel.size) if sel.size else None,
            "class9": int(c9.sum()),
            "p95_z_class2": float(np.percentile(zs[c2], 95)) if c2.any() else None,
            "p95_z_all": float(np.percentile(zs, 95)) if sel.size else None,
            "min_z": float(zs.min()) if sel.size else None,
            "max_z": float(zs.max()) if sel.size else None,
        }
    out["by_study"] = inside
    return out


if __name__ == "__main__":
    main()
