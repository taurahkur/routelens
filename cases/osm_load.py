"""Zürich tree register/inventory: counts, joins, geometry and cohort analysis."""
import os, json, collections, math
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform as shp_transform
from shapely.validation import explain_validity

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
INV = os.path.join(SRC, "SRC_2af3e1e5670c__inventory.geojson")
REG = os.path.join(SRC, "SRC_6d18ee871a91__register.geojson")
CROWN = os.path.join(SRC, "SRC_abecc73b3d4f__crown-drawing-view.geojson")
POS = os.path.join(SRC, "SRC_277c7db645d0__position-symbol-view.geojson")
PART = os.path.join(SRC, "SRC_3f651df50a11__tree-parts-view.geojson")

T = Transformer.from_crs("EPSG:4326", "EPSG:2056", always_xy=True)


def load(p):
    j = json.load(open(p, encoding="utf-8"))
    return j


inv = load(INV)
reg = load(REG)
cr = load(CROWN)
pos = load(POS)
part = load(PART)
print("inventory features:", len(inv["features"]))
print("register features:", len(reg["features"]))
print("crown features:", len(cr["features"]), "bbox:", cr.get("bbox"))
print("position features:", len(pos["features"]))
print("part features:", len(part["features"]))
print("\ninventory props:", sorted(inv["features"][0]["properties"].keys()))
print("register props:", sorted(reg["features"][0]["properties"].keys()))
print("\ninv sample:", json.dumps(inv["features"][0], ensure_ascii=False)[:500])
print("\nreg sample:", json.dumps(reg["features"][0], ensure_ascii=False)[:600])
print("\ncrown sample:", json.dumps(cr["features"][0], ensure_ascii=False)[:400])
print("\npos sample:", json.dumps(pos["features"][0], ensure_ascii=False)[:400])
print("\npart sample:", json.dumps(part["features"][0], ensure_ascii=False)[:600])
