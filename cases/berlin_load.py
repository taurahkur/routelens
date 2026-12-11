"""Berlin tree register: parse both GML layers and compute all 32 answers."""
import os, re, json, math, collections
import xml.etree.ElementTree as ET

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
FILES = {"park": "SRC_05a9394d05c7__anlagenbaeume.gml", "street": "SRC_3b4b65dd8e3d__strassenbaeume.gml"}
NS = {"gml": "http://www.opengis.net/gml/3.2", "b": "baumbestand"}


def parse(path):
    tree = ET.parse(path)
    root = tree.getroot()
    out = []
    for el in root.iter():
        if not el.tag.endswith("}member") and not el.tag.endswith("featureMember"):
            continue
        for feat in list(el):
            rec = {}
            for child in feat.iter():
                tag = child.tag.split("}")[-1]
                if tag in ("pos", "posList", "Point", "linestringProperty", "PointPropertyType"):
                    continue
                txt = (child.text or "").strip()
                rec[tag] = txt if txt else None
            for p in feat.iter():
                if p.tag.endswith("}pos"):
                    rec["_pos"] = (p.text or "").strip()
            out.append(rec)
    return out


layers = {}
for k, f in FILES.items():
    layers[k] = parse(os.path.join(SRC, f))
    r = layers[k][0]
    print("=" * 20, k, len(layers[k]))
    print(" keys:", sorted(x for x in r if not x.startswith("_")))
    print(" sample:", {kk: r.get(kk) for kk in ("gisid", "art_bot", "gattung", "kronedurch", "stammumfg", "baumhoehe", "pflanzjahr", "standalter", "_pos")})
    print(" pos count:", sum(1 for x in layers[k] if x.get("_pos")))

for k, recs in layers.items():
    coords = []
    for r in recs:
        p = r.get("_pos")
        if p:
            a = p.split()
            coords.append((float(a[0]), float(a[1]), r))
    print("\n", k, "coords:", len(coords), "x range:", round(min(c[0] for c in coords), 2), round(max(c[0] for c in coords), 2),
          "y range:", round(min(c[1] for c in coords), 2), round(max(c[1] for c in coords), 2))
    outside = [(x, y, r["gisid"]) for x, y, r in coords if not (391000 <= x <= 392000 and 5819500 <= y <= 5820500)]
    print(" outside box:", len(outside), outside[:6])
