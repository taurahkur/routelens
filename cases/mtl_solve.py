"""Montreal Outremont and Montreal-Nord tree snapshots."""
import os, csv, collections

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
OUT = os.path.join(SRC, "SRC_18ad7d6486a3__outremont.csv")
NOR = os.path.join(SRC, "SRC_ed743ed98277__north.csv")

def load(p):
    with open(p, encoding="utf-8", errors="replace", newline="") as fh:
        rd = csv.DictReader(fh)
        return rd.fieldnames, [r for r in rd]

h1, out = load(OUT)
h2, nor = load(NOR)
print("outremont rows:", len(out), "| nord rows:", len(nor))
print("outremont INV_TYPE:", collections.Counter((r["INV_TYPE"] or "").strip() for r in out))
print("outremont DHP blank:", sum(1 for r in out if (r["DHP"] or "").strip() == ""))
def dhp(v):
    v = (v or "").strip().replace(",", ".")
    try:
        return float(v)
    except ValueError:
        return None
vals = [dhp(r["DHP"]) for r in out]
print("outremont DHP blank-after-trim:", sum(1 for v in vals if v is None))
print("outremont DHP <=0:", sum(1 for v in vals if v is not None and v <= 0))
print("outremont DHP min/max:", min(v for v in vals if v is not None), max(v for v in vals if v is not None))
lat = [r for r in out if (r["Latitude"] or "").strip() and (r["Longitude"] or "").strip()]
cx = [r for r in out if (r["Coord_X"] or "").strip() and (r["Coord_Y"] or "").strip()]
print("outremont complete Lat/Lon:", len(lat), "complete Coord_X/Coord_Y:", len(cx))
print("outremont distinct Rue nonblank:", len({(r["Rue"] or "").strip() for r in out if (r["Rue"] or "").strip()}))
print("outremont rows with street address (Rue nonblank):", sum(1 for r in out if (r["Rue"] or "").strip()))

print("\nnord DHP blank:", sum(1 for r in nor if (r["DHP"] or "").strip() == ""))
nv = [dhp(r["DHP"]) for r in nor]
print("nord DHP blank-after-trim:", sum(1 for v in nv if v is None), "<=0:", sum(1 for v in nv if v is not None and v <= 0),
      ">0:", sum(1 for v in nv if v is not None and v > 0))
keys = [(r["Arrond"].strip(), r["Invent"].strip(), r["No_empl"].strip()) for r in nor]
print("nord rows:", len(nor), "distinct Arrond/Invent/No_empl:", len(set(keys)))
c = collections.Counter(keys)
print("  duplicated combos:", sum(1 for k, v in c.items() if v > 1), "rows in dup combos:", sum(v for v in c.values() if v > 1))
ess = collections.Counter((r["Essence_Latin"] or "").strip() for r in nor)
print("nord distinct Essence_Latin:", len([k for k in ess if k]))
print("  SANS REMPLACEMENT count:", ess.get("SANS REMPLACEMENT", 0))
print("  top:", ess.most_common(5))
print("nord X/Y present:", sum(1 for r in nor if (r["X"] or "").strip() and (r["Y"] or "").strip()))
