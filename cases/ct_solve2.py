"""Cape Town + eThekwini WorldCover: masked areas, counts and change matrices."""
import os, json, collections
import rasterio, numpy as np
from rasterio.mask import mask as rio_mask
from pyproj import Geod

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
T21 = os.path.join(SRC, "SRC_1c7414e9a264__cape_town_2021.tif")
T20 = os.path.join(SRC, "SRC_64eab3416b2b__cape_town_2020.tif")
ETK = os.path.join(SRC, "SRC_a062e48f5968__ethekwini_north_2021.tif")
MUNI = os.path.join(SRC, "SRC_5150452c4fae__municipalities.geojson")
gj = json.load(open(MUNI, encoding="utf-8"))
GEOM = {f["properties"]["shapeName"]: f["geometry"] for f in gj["features"]}
geod = Geod(ellps="WGS84")


def cell_area(lon, lat, dlon, dlat):
    a, _ = geod.polygon_area_perimeter([lon, lon + dlon, lon + dlon, lon],
                                       [lat, lat, lat + dlat, lat + dlat])
    return abs(a)


def masked(tif, name):
    with rasterio.open(tif) as ds:
        out, tr = rio_mask(ds, [GEOM[name]], crop=True, all_touched=False, filled=False, nodata=0)
        data = np.ma.filled(out[0], 0)
        return data, tr


def summarise(data, tr):
    h, w = data.shape
    dlon, dlat = abs(tr.a), abs(tr.e)
    area = collections.Counter()
    cnt = collections.Counter()
    for r in range(h):
        row = data[r]
        a = cell_area(tr.c, tr.f + tr.e * (r + 0.5) - dlat / 2, dlon, dlat)
        vals, cs = np.unique(row, return_counts=True)
        for v, c in zip(vals.tolist(), cs.tolist()):
            if v == 0:
                continue
            area[v] += c * a
            cnt[v] += c
    return area, cnt


LEG = {10: "Tree", 20: "Shrub", 30: "Grass", 40: "Crop", 50: "Built", 60: "Bare", 80: "Water", 90: "Wetland"}
res = {}
for tag, tif, name in (("CT21", T21, "City of Cape Town"), ("CT20", T20, "City of Cape Town"), ("ETK21", ETK, "eThekwini")):
    d, tr = masked(tif, name)
    a, c = summarise(d, tr)
    res[tag] = (a, c, d, tr)
    tot = sum(a.values())
    print(f"\n=== {tag} valid {tot/1e6:.3f} km2")
    for v in sorted(a):
        print(f"   {v:3d} {LEG.get(v,'?'):8s} {a[v]/1e6:9.3f} km2 {100*a[v]/tot:7.2f}%  cells={c[v]}")

a21, c21, d21, tr21 = res["CT21"]
a20, c20, d20, tr20 = res["CT20"]
t21, t20 = sum(a21.values()), sum(a20.values())

print("\n[170daeee] tree 2021 %.3f vs 2020 %.3f km2; delta %.3f km2 = %.2f%% of older" % (
    a21[10] / 1e6, a20[10] / 1e6, (a21[10] - a20[10]) / 1e6, 100 * (a21[10] - a20[10]) / a20[10]))
print("[e9b4268e] tree share incl water %.2f%% | excl water %.2f%%" % (
    100 * a21[10] / t21, 100 * a21[10] / (t21 - a21[80])))
nvc = sum(a21[k] for k in (10, 20, 30, 90, 95, 100) if k in a21)
print("[e356b57c] non-crop vegetation %.3f km2 = %.2f%%" % (nvc / 1e6, 100 * nvc / t21))
green = sum(a21[k] for k in (10, 20, 30, 90, 95, 100, 40) if k in a21)
print("[c402917d] incl cropland %.3f km2 = %.2f%%" % (green / 1e6, 100 * green / t21))
print("[f7fd9ad1] tree cells 2021 =", c21[10], "| naive x100 m2 =", c21[10] * 100 / 1e6, "km2")
print("[d1fcb9ea] whole-rectangle non-nodata cells x100 m2: %.3f km2 vs masked %.3f km2" % (
    (d21 > 0).sum() * 100 / 1e6, t21 / 1e6))

print("\n[fddfb6e4 / 1f1d2109 / e634b339] aligned comparison")
if d21.shape == d20.shape:
    m = (d21 > 0) & (d20 > 0)
    both = m.sum()
    diff = ((d21 != d20) & m).sum()
    print("  shape equal; jointly valid cells:", both, "different label:", diff, "= %.2f%%" % (100 * diff / both))
    newtree = ((d20 != 10) & (d21 == 10) & m).sum()
    losttree = ((d20 == 10) & (d21 != 10) & m).sum()
    print("  new tree-labelled:", newtree, "stopped tree:", losttree, "net:", newtree - losttree,
          "tree count delta:", c21[10] - c20[10])
    tb = ((d20 == 10) & (d21 == 50) & m).sum()
    print("  tree->built cells:", tb)
    print("  transform equal:", tr21 == tr20)
else:
    print("  shapes differ:", d21.shape, d20.shape)

print("\n[eThekwini]")
aE, cE, dE, trE = res["ETK21"]
tE = sum(aE.values())
print("[cb6085a2] tree %.3f km2 = %.2f%% of valid" % (aE.get(10, 0) / 1e6, 100 * aE.get(10, 0) / tE))
print("[d63c8f87] built %.3f km2 = %.2f%%" % (aE.get(50, 0) / 1e6, 100 * aE.get(50, 0) / tE))
print("[0c8afc53] mangroves area km2:", aE.get(95, 0) / 1e6, "cells:", cE.get(95, 0))
print("[4400acff] Cape Town tree share %.2f%% vs eThekwini extract %.2f%%" % (100 * a21[10] / t21, 100 * aE.get(10, 0) / tE))

# boundary coverage of the tile
import shapely.geometry as sg
from shapely.ops import transform
etk_geom = sg.shape(GEOM["eThekwini"])
with rasterio.open(ETK) as ds:
    b = ds.bounds
box = sg.box(b.left, b.bottom, b.right, b.top)
inter = etk_geom.intersection(box)
print("\n[02b49f14] eThekwini vector area:")
geod2 = Geod(ellps="WGS84")
def garea(g):
    if g.geom_type == "Polygon":
        a, _ = geod2.polygon_area_perimeter(*g.exterior.xy)
        return abs(a)
    return sum(garea(p) for p in g.geoms)
A_tot, A_int = garea(etk_geom), garea(inter)
print("  total %.3f km2, inside tile %.3f km2 = %.2f%%" % (A_tot / 1e6, A_int / 1e6, 100 * A_int / A_tot))
print("  tile bounds:", b, "geom bounds:", etk_geom.bounds)
