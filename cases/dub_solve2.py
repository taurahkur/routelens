"""Dublin trees part 2: DLR location groups and the inspection screen."""
import json, os, csv, collections, itertools

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
dcc = json.load(open(os.path.join(SRC, "SRC_a9426f7d7b10__DCC.json"), encoding="utf-8"))
dlr = json.load(open(os.path.join(SRC, "SRC_3670aa7c7878__DLR.json"), encoding="utf-8"))
costs = list(csv.DictReader(open(os.path.join(SRC, "SRC_5f982faa8874__InspectionCosts.csv"), encoding="utf-8")))
blank = lambda v: v is None or (isinstance(v, str) and v.strip() == "")

print("=== DLR Location distinct ===")
lc = collections.Counter(r.get("Location") for r in dlr)
print("distinct Location (trimmed):", len(set((r.get("Location") or "").strip() for r in dlr)))
for k, v in lc.most_common(20):
    print("   %-40r %d" % (k, v))

def group(pat):
    return [r for r in dlr if pat.lower() in (r.get("Location") or "").lower() or pat.lower() in (r.get("Site_name") or "").lower()]

for pat in ("Foxrock", "Ballinteer", "Weston"):
    g = group(pat)
    print("\n--- %s ---" % pat)
    print(" records:", len(g))
    print(" Location values:", collections.Counter((r.get('Location') or '').strip() for r in g).most_common(6))
    vals = [r["Act_height"] for r in g if isinstance(r.get("Act_height"), (int, float))]
    print(" numeric Act_height:", len(vals), "raw mean:", round(sum(vals) / len(vals), 6) if vals else None)
    pos = [v for v in vals if v > 0]
    print(" positive:", len(pos), "removed:", len(vals) - len(pos),
          "positive mean:", round(sum(pos) / len(pos), 6) if pos else None)

print("\n=== exact group match by Location ===")
for label in ("Foxrock-Carrickmines", "Ballinteer-Marley", "Weston Park"):
    g = [r for r in dlr if (r.get("Location") or "").strip().lower() == label.lower()]
    vals = [r["Act_height"] for r in g if isinstance(r.get("Act_height"), (int, float))]
    print(" %-22s records=%d numeric=%d rawmean=%s zeros=%d" % (
        label, len(g), len(vals), round(sum(vals) / len(vals), 6) if vals else None,
        sum(1 for v in vals if v == 0)))

print("\n=== DCC Poor-and-tall screen ===")
POOR = "Poor (Low Vitality/Extensive Defects)"
TALL = {"15 to 20m", "20 to 25m", "Over 25m"}
def screen(r):
    return (r.get("Condition") == POOR and r.get("Height") in TALL
            and not (r.get("Species") == "Suitable Planting Location"))
sel = [r for r in dcc if screen(r)]
print("screening records:", len(sel))
sc = collections.Counter((r.get("Street") or "").strip().lower() for r in sel)
print("top streets:", sc.most_common(12))
print("\ncost table:", [(c["street"], int(c["hypothetical_cost_credits"])) for c in costs])
best = None
for a, b in itertools.combinations(costs, 2):
    ca, cb = int(a["hypothetical_cost_credits"]), int(b["hypothetical_cost_credits"])
    if ca + cb > 550:
        continue
    n = sc.get(a["street"].strip().lower(), 0) + sc.get(b["street"].strip().lower(), 0)
    cand = (n, -(ca + cb), a["street"], b["street"], ca + cb)
    if best is None or cand > best:
        best = cand
print("\nbest pair:", best)
for a, b in itertools.combinations(costs, 2):
    ca, cb = int(a["hypothetical_cost_credits"]), int(b["hypothetical_cost_credits"])
    n = sc.get(a["street"].strip().lower(), 0) + sc.get(b["street"].strip().lower(), 0)
    if ca + cb <= 550:
        print("   %-16s + %-16s cost=%3d n=%d" % (a["street"], b["street"], ca + cb, n))
