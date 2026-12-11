"""Dublin DCC / DLR tree inventory clusters."""
import json, os, csv, collections

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
DCC = json.load(open(os.path.join(SRC, "SRC_a9426f7d7b10__DCC.json"), encoding="utf-8"))
DLR = json.load(open(os.path.join(SRC, "SRC_3670aa7c7878__DLR.json"), encoding="utf-8"))
print("DCC type:", type(DCC), list(DCC.keys())[:6] if isinstance(DCC, dict) else len(DCC))
print("DLR type:", type(DLR), list(DLR.keys())[:6] if isinstance(DLR, dict) else len(DLR))

def records(obj):
    if isinstance(obj, list):
        return obj
    for k in ("records", "results", "data", "features", "value"):
        if k in obj and isinstance(obj[k], list):
            return obj[k]
    # DCAT style
    if "result" in obj:
        return records(obj["result"])
    return None

dcc = records(DCC)
dlr = records(DLR)
print("\nDCC records:", len(dcc) if dcc else None, "keys:", sorted(dcc[0].keys()) if dcc else None)
print("DLR records:", len(dlr) if dlr else None, "keys:", sorted(dlr[0].keys()) if dlr else None)
print("\nDCC sample:", json.dumps(dcc[0], ensure_ascii=False)[:600])
print("\nDLR sample:", json.dumps(dlr[0], ensure_ascii=False)[:600])

def isblank(v):
    return v is None or (isinstance(v, str) and v.strip() == "")

print("\n=== DCC 18983a50 / 70c29c7b / 99ca2ec3 / c487c2b9 / e321b7aa / 302f2280 ===")
print("rows:", len(dcc))
print("any X/Y latlon columns:", [k for k in dcc[0] if any(t in k.lower() for t in ("x", "y", "lat", "lon", "east", "north", "itin", "geom"))])
print("Street null count:", sum(1 for r in dcc if r.get("Street") is None))
print("Street blank-after-trim:", sum(1 for r in dcc if isblank(r.get("Street"))))
ids = [r.get("ID") for r in dcc]
ic = collections.Counter(ids)
print("distinct IDs:", len(ic), "IDs appearing >1:", sum(1 for k, v in ic.items() if v > 1),
      "rows discarded by ID dedupe:", len(dcc) - len(ic))
zero = sum(1 for r in dcc if str(r.get("ID")) == "0.00E+00")
print("rows with ID exactly '0.00E+00':", zero, "| as float:", sum(1 for r in dcc if isinstance(r.get("ID"), float) and r["ID"] == 0.0))
sp = [r.get("Species") for r in dcc]
spc = collections.Counter(sp)
print("distinct non-null Species labels:", len([k for k in spc if k is not None and str(k).strip() != ""]))
print("rows with no Species label:", sum(1 for r in dcc if isblank(r.get("Species"))))
cond = collections.Counter(r.get("Condition") for r in dcc)
print("Condition values:", cond.most_common(8))
suit = [r for r in dcc if str(r.get("Species")).strip() == "Suitable Planting Location"]
print("Suitable Planting Location rows:", len(suit))
print("  of those with Condition Fair:", sum(1 for r in suit if str(r.get("Condition")).strip() == "Fair"))
print("  their Condition values:", collections.Counter(r.get("Condition") for r in suit).most_common(6))
print("date-like fields:", [k for k in dcc[0] if any(t in k.lower() for t in ("date", "year", "time", "survey"))])

print("\n=== DCC height bands ===")
hb = collections.Counter(r.get("Height") for r in dcc)
print("Height values:", hb.most_common(12))
BANDS = ["00 to 05m", "05 to 10m", "10 to 15m", "15 to 20m", "20 to 25m", "Over 25m"]
LOW = dict(zip(BANDS, [0, 5, 10, 15, 20, 25]))
noH = sum(1 for r in dcc if isblank(r.get("Height")))
print("no Height value:", noH, "pct:", round(100 * noH / len(dcc), 2))
withb = [r for r in dcc if not isblank(r.get("Height")) and r["Height"] in LOW]
print("records with a known band:", len(withb), "mean lower edge:", round(sum(LOW[r["Height"]] for r in withb) / len(withb), 2))
unk = [r for r in dcc if not isblank(r.get("Height")) and r["Height"] not in LOW]
print("Height values outside the six bands:", collections.Counter(r["Height"] for r in unk).most_common(6))

print("\n=== DCC spread ===")
print("Spread values:", collections.Counter(r.get("Spread") for r in dcc).most_common(12))
band = [r for r in dcc if str(r.get("Spread")).strip() in ("6 to 9m", "6-9m", "6 to 9", "6-9")]
print("6-9m band records:", len(band), "sample:", [r.get("Spread") for r in band[:3]])

print("\n=== DLR ===")
print("rows:", len(dlr))
print("Location nonblank after trim:", sum(1 for r in dlr if not isblank(r.get("Location"))),
      "pct:", round(100 * sum(1 for r in dlr if not isblank(r.get("Location"))) / len(dlr), 2))
print("Location null:", sum(1 for r in dlr if r.get("Location") is None),
      "| blank after trim:", sum(1 for r in dlr if isblank(r.get("Location"))))
blank_loc = [r for r in dlr if isblank(r.get("Location"))]
print("blank-location rows with nonblank Site_name:", sum(1 for r in blank_loc if not isblank(r.get("Site_name"))))
print("blank-location rows with blank Site_name:", sum(1 for r in blank_loc if isblank(r.get("Site_name"))))
print("Site_name null:", sum(1 for r in dlr if r.get("Site_name") is None),
      "| blank after trim:", sum(1 for r in dlr if isblank(r.get("Site_name"))))
ah = [(r.get("Act_height"), r) for r in dlr]
mx = max((v for v, r in ah if isinstance(v, (int, float))), default=None)
print("max Act_height:", mx, "records at max:", sum(1 for v, r in ah if v == mx))
for v, r in ah:
    if v == mx:
        print("   ", json.dumps({k: r.get(k) for k in ("Location", "Site_name", "Common_nam", "Act_height", "Spread")}, ensure_ascii=False))
print("Common_nam values:", collections.Counter(r.get("Common_nam") for r in dlr).most_common(10))
print("Site_name sample:", collections.Counter(r.get("Site_name") for r in dlr).most_common(12))
