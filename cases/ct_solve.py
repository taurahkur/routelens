"""Cape Town WorldCover: masked class areas by municipal boundary."""
import os, json, math, collections
import rasterio, numpy as np
from rasterio.mask import mask as rio_mask
from pyproj import Geod

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
T2021 = os.path.join(SRC, "SRC_1c7414e9a264__cape_town_2021.tif")
T2020 = os.path.join(SRC, "SRC_64eab3416b2b__cape_town_2020.tif")
MUNI = os.path.join(SRC, "SRC_5150452c4fae__municipalities.geojson")

gj = json.load(open(MUNI, encoding="utf-8"))
print("municipalities type:", gj.get("type"), "features:", len(gj["features"]))
for f in gj["features"]:
    p = f.get("properties") or {}
    print("  ", {k: p[k] for k in list(p)[:8]})
print(open(os.path.join(SRC, "SRC_8d80d2687aeb__metadata.json"), encoding="utf-8").read()[:1200])
print("---- DERIVATION")
print(open(os.path.join(SRC, "SRC_07b71d116ce1__DERIVATION.json"), encoding="utf-8").read()[:1500])

LEGEND = {10: "Tree cover", 20: "Shrubland", 30: "Grassland", 40: "Cropland", 50: "Built-up",
          60: "Bare/sparse", 70: "Snow/ice", 80: "Water", 90: "Herbaceous wetland",
          95: "Mangroves", 100: "Moss/lichen"}

geod = Geod(ellps="WGS84")


def cell_area_deg(lon, lat, dlon, dlat):
    """geodesic area of one lon/lat cell in m2"""
    lons = [lon, lon + dlon, lon + dlon, lon]
    lats = [lat, lat, lat + dlat, lat + dlat]
    a, _ = geod.polygon_area_perimeter(lons, lats)
    return abs(a)


def analyse(tif, geom):
    with rasterio.open(tif) as ds:
        out, tr = rio_mask(ds, [geom], crop=True, all_touched=False, filled=False, nodata=0)
        arr = out[0]
        data = np.ma.filled(arr, 0)
        # cell area varies with latitude: compute per-row geodesic area
        h, w = data.shape
        dlon = abs(tr.a)
        dlat = abs(tr.e)
        rows = {}
        for r in range(h):
            lat = tr.f + tr.e * (r + 0.5)
            rows[r] = cell_area_deg(tr.c, lat - dlat / 2, dlon, dlat)
        vals, counts = np.unique(data, return_counts=True)
        res = {}
        for v, c in zip(vals.tolist(), counts.tolist()):
            if v == 0:
                continue
            idx = np.argwhere(data[h // 2:h // 2 + 1, :] == v)
            res[v] = res.get(v, 0) + c
        area_by_row = collections.Counter()
        for r in range(h):
            rv = data[r]
            for v in np.unique(rv):
                if v == 0:
                    continue
                area_by_row[v] += int((rv == v).sum()) * rows[r]
        return area_by_row, data, tr


gfeatures = [f["geometry"] for f in gj["features"] if f["properties"]["shapeName"] == "City of Cape Town"]
print("\ngeometries:", [g["type"] for g in gfeatures])

for name, tif in (("2021 map (represents 2020)", T2021), ("2020 map", T2020)):
    tot = collections.Counter()
    for g in gfeatures:
        a, data, tr = analyse(tif, g)
        for k, v in a.items():
            tot[k] += v
    print("\n===", name)
    total = sum(tot.values())
    for k in sorted(tot):
        print(f"  {k:3d} {LEGEND.get(k,'?'):20s} {tot[k]/1e6:10.3f} km2  {100*tot[k]/total:7.2f}%")
    print(f"  TOTAL {total/1e6:.3f} km2")

