"""Compute the USGS King County 2021 point-cloud and teaching-grid facts."""
import json
import os
import struct

import numpy as np
import rasterio

S = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
LAZ = S + r"\SRC_43a81f2c544c__Survey.laz"
GMIN = S + r"\SRC_eef2ede17e57__class2_min_elevation_ftUS.tif"
GMAX = S + r"\SRC_ab27302fdbf5__eligible_max_elevation_ftUS.tif"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\kc\facts.json"
FT = 1200.0 / 3937.0


def header(path):
    with open(path, "rb") as f:
        head = f.read(375)
    return {
        "version": f"{head[24]}.{head[25]}",
        "offset_to_points": struct.unpack("<I", head[96:100])[0],
        "point_format": head[104] & 0x3F,
        "record_len": struct.unpack("<H", head[105:107])[0],
        "legacy_point_count": struct.unpack("<I", head[107:111])[0],
        "point_count_64": struct.unpack("<Q", head[247:255])[0],
        "scales": list(struct.unpack("<3d", head[131:155])),
        "mins": list(struct.unpack("<3d", head[203:227])),
        "maxs": list(struct.unpack("<3d", head[179:203])),
    }


def main():
    f = {"us_survey_foot_m": FT}
    h = header(LAZ)
    f["header"] = h
    f["declared_count"] = h["point_count_64"] or h["legacy_point_count"]

    import laspy
    las = laspy.read(LAZ)
    n = len(las.points)
    f["points_read"] = int(n)
    x = np.asarray(las.x, dtype=np.float64)
    y = np.asarray(las.y, dtype=np.float64)
    z = np.asarray(las.z, dtype=np.float64)
    cls = np.asarray(las.classification)
    names = [d.name for d in las.point_format.dimensions]
    f["dimensions"] = names
    f["x_extent"] = [float(x.min()), float(x.max())]
    f["y_extent"] = [float(y.min()), float(y.max())]
    f["z_extent"] = [float(z.min()), float(z.max())]
    f["rect_area_native_ft2"] = float((x.max() - x.min()) * (y.max() - y.min()))
    f["rect_area_m2"] = f["rect_area_native_ft2"] * FT * FT
    f["density_per_ft2"] = n / f["rect_area_native_ft2"]
    f["density_per_m2"] = n / f["rect_area_m2"]
    f["z_max_m"] = float(z.max()) * FT
    f["z_min_m"] = float(z.min()) * FT

    f["classification_counts"] = {str(int(v)): int(c) for v, c in
                                  zip(*np.unique(cls, return_counts=True))}
    rn = np.asarray(las.return_number) if "return_number" in names else None
    nr = np.asarray(las.number_of_returns) if "number_of_returns" in names else None
    if rn is not None:
        first = rn == 1
        f["first_returns"] = int(first.sum())
        f["first_share_pct"] = float(first.sum() / n * 100.0)
        f["return_number_counts"] = {str(int(v)): int(c) for v, c in
                                     zip(*np.unique(rn, return_counts=True))}
    if rn is not None and nr is not None:
        last = rn == nr
        f["last_returns"] = int(last.sum())
        f["first_or_last"] = int((first | last).sum())
        f["first_and_last"] = int((first & last).sum())
        f["first_plus_last"] = int(first.sum() + last.sum())
    if "withheld" in names:
        wh = np.asarray(las.withheld).astype(bool)
        f["withheld"] = int(wh.sum())
    else:
        wh = np.zeros(n, bool)
        f["withheld"] = 0
    drop = wh | np.isin(cls, [7, 18])
    f["screen"] = {"removed": int(drop.sum()), "remain": int(n - drop.sum()),
                   "class7": int((cls == 7).sum()), "class18": int((cls == 18).sum())}
    c2 = cls == 2
    f["class2"] = {"n": int(c2.sum()),
                   "z_min_native": float(z[c2].min()), "z_max_native": float(z[c2].max()),
                   "z_min_m": float(z[c2].min()) * FT, "z_max_m": float(z[c2].max()) * FT}
    f["class1"] = int((cls == 1).sum())
    f["class21"] = int((cls == 21).sum())

    with rasterio.open(GMIN) as ds:
        mn = ds.read(1).astype(np.float64)
        mset = ds.read_masks(1) > 0
        meta_min = {"crs": str(ds.crs), "res": [float(v) for v in ds.res],
                    "bounds": [float(v) for v in ds.bounds], "nodata": ds.nodata,
                    "size": [ds.width, ds.height], "dtype": ds.dtypes[0]}
    with rasterio.open(GMAX) as ds2:
        mx = ds2.read(1).astype(np.float64)
        xset = ds2.read_masks(1) > 0
        meta_max = {"crs": str(ds2.crs), "res": [float(v) for v in ds2.res],
                    "bounds": [float(v) for v in ds2.bounds], "nodata": ds2.nodata,
                    "size": [ds2.width, ds2.height], "dtype": ds2.dtypes[0]}
    both = mset & xset
    only_max = (~mset) & xset
    cell = (10 * FT) ** 2
    g = {"min_meta": meta_min, "max_meta": meta_max, "cells_total": int(mset.size),
         "min_valid": int(mset.sum()), "max_valid": int(xset.sum()),
         "both_valid": int(both.sum()), "max_only": int(only_max.sum()),
         "cell_area_m2": cell, "max_only_ha": only_max.sum() * cell / 10000.0,
         "both_ha": both.sum() * cell / 10000.0}
    if both.any():
        d = mx[both] - mn[both]
        g["both_max_gt_min"] = int((d > 0).sum())
        g["both_max_eq_min"] = int((d == 0).sum())
        g["both_max_lt_min"] = int((d < 0).sum())
        g["diff_min"] = float(np.nanmin(d))
        g["diff_max"] = float(np.nanmax(d))
        g["max_gt_min_ha"] = int((d > 0).sum()) * cell / 10000.0
    f["grids"] = g

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str)[:7000])


if __name__ == "__main__":
    main()
