"""Deterministic computations for the 8 UCI ENB2012 cases."""
import os, csv, json, collections, openpyxl

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
wb = openpyxl.load_workbook(os.path.join(SRC, "SRC_5d3e57420268__ENB2012_data.xlsx"), data_only=True)
ws = wb["Φύλλο1"]
H = ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8", "Y1", "Y2"]
rows = []
for i, r in enumerate(ws.iter_rows(min_row=2, min_col=1, max_col=10, values_only=True), start=2):
    if r[0] is None:
        continue
    rows.append(dict(zip(H, r), _row=i))
print("populated samples:", len(rows), "last row:", rows[-1]["_row"])

cells_empty = [(i, j) for i in range(2, 770) for j in range(1, 11)
               if ws.cell(row=i, column=j).value is None]
print("empty cells in A2:J769:", len(cells_empty))
print("K/L any value rows2-769:", sum(1 for i in range(2, 770) for j in (11, 12) if ws.cell(row=i, column=j).value is not None))
print("max_row/max_col:", ws.max_row, ws.max_column)
print("other sheets nonempty:", {s.title: s.max_row * s.max_column for s in wb.worksheets if s.title != "Φύλλο1"})

def cols(key):
    return sorted(set(r[key] for r in rows))

print("\nX1:", cols("X1"))
print("X2:", cols("X2"))
print("X5:", cols("X5"))
print("X6:", cols("X6"))
print("X7:", cols("X7"))
print("X8:", cols("X8"))

print("\n--- codes ---")
print("X6 codes:", cols("X6"))
pairs = sorted(set((r["X7"], r["X8"]) for r in rows))
print("distinct (X7,X8) pairs:", len(pairs))
print("pairs with X8=0:", sorted(set(p[0] for p in pairs if p[1] == 0 if True)) if True else "")
x8zero = [r for r in rows if r["X8"] == 0]
print("rows with X8=0:", len(x8zero), "their X7 values:", sorted(set(r["X7"] for r in x8zero)))
print("their Y1==Y2? all equal:", len(set((r["Y1"], r["Y2"]) for r in x8zero)) == 1,
      "distinct (Y1,Y2):", sorted(set((r["Y1"], r["Y2"]) for r in x8zero)))

print("\n--- matched groups (hold all but X6) ---")
feat = ["X1", "X2", "X3", "X4", "X5", "X7", "X8"]
g = collections.defaultdict(list)
for r in rows:
    g[tuple(r[f] for f in feat)].append(r["X6"])
sizes = collections.Counter(len(v) for v in g.values())
full = [k for k, v in g.items() if sorted(v) == [2, 3, 4, 5]]
print("groups:", len(g), "sizes:", dict(sizes), "groups with all four orientations:", len(full))
print("group sizes distinct:", sorted(set(len(v) for v in g.values())))

print("\n--- geometry identity ---")
print("row2: X2,X3,X4:", rows[0]["X2"], rows[0]["X3"], rows[0]["X4"])
print("X4/X2 pct:", round(100 * rows[0]["X4"] / rows[0]["X2"], 4), "| X2-(X3+X4):", rows[0]["X2"] - (rows[0]["X3"] + rows[0]["X4"]))
bad = [r["_row"] for r in rows if abs(r["X2"] - (r["X3"] + 2 * r["X4"])) > 1e-9]
print("identity violations:", len(bad), bad[:10])

print("\n--- X1 -> X2 mapping ---")
m = collections.defaultdict(set)
for r in rows:
    m[r["X1"]].add(r["X2"])
for k in sorted(m):
    print(" ", k, "->", sorted(m[k]))
x2vals = {v: sorted(k for k in m if v in m[k]) for v in sorted(set(r["X2"] for r in rows))}
print("X2 -> X1 list:", x2vals)

print("\n--- glazing contrasts ---")
def sel(**kw):
    return [r for r in rows if all(r[k] == v for k, v in kw.items())]

a = sel(X1=0.98, X6=2, X7=0)
b = sel(X1=0.98, X6=2, X7=0.1)
print("n(X7=0):", len(a), "meanY1:", round(sum(r["Y1"] for r in a) / len(a), 4), "X8:", sorted(r["X8"] for r in a))
print("n(X7=0.1):", len(b), "meanY1:", round(sum(r["Y1"] for r in b) / len(b), 4), "X8:", sorted(r["X8"] for r in b))

c = sel(X1=0.74, X6=2, X7=0.4)
print("\nX1=.74 X6=2 X7=.40 rows:", [(r["X8"], r["Y1"], r["Y2"]) for r in sorted(c, key=lambda r: r["X8"])])
print("min Y2:", min((r["Y2"], r["X8"]) for r in c), "all Y2:", [(r["X8"], r["Y2"]) for r in c])

d1 = sel(X1=0.74, X6=2, X8=1, X7=0.1)
d2 = sel(X1=0.74, X6=2, X8=1, X7=0.4)
print("\nX8=1 X7=.10:", [(r["Y1"], r["Y2"]) for r in d1], " X7=.40:", [(r["Y1"], r["Y2"]) for r in d2])
y1a, y1b = d1[0]["Y1"], d2[0]["Y1"]
print("Y1 change:", round(y1b - y1a, 4), "pct:", round(100 * (y1b - y1a) / y1a, 2))

print("\n--- rows 26 and 28 ---")
r26 = [r for r in rows if r["_row"] == 26][0]
r28 = [r for r in rows if r["_row"] == 28][0]
print("row26:", r26)
print("row28:", r28)
alpha = (r28["Y2"] - r26["Y2"]) / ((r26["Y1"] - r26["Y2"]) - (r28["Y1"] - r28["Y2"]))
print("alpha tie:", alpha)
for name, al in [("0", 0.0), ("1", 1.0)]:
    s26 = al * r26["Y1"] + (1 - al) * r26["Y2"]
    s28 = al * r28["Y1"] + (1 - al) * r28["Y2"]
    print(" alpha", name, "row26", round(s26, 4), "row28", round(s28, 4), "winner", 26 if s26 < s28 else 28)

print("\n--- Y2<=11 ---")
cand = [r for r in rows if r["Y2"] <= 11]
best = min(cand, key=lambda r: r["Y1"])
print("candidates:", len(cand), "min Y1:", best["_row"], best["Y1"], best["Y2"])
print("sorted top5:", sorted(((r["Y1"], r["_row"], r["Y2"]) for r in cand))[:5])

print("\n--- Pareto ---")
pts = sorted((r["Y1"], r["Y2"], r["_row"]) for r in rows)
front, best2 = [], float("inf")
for y1, y2, rw in pts:
    if y2 < best2 - 1e-12:
        front.append((rw, y1, y2))
        best2 = y2
print("pareto count:", len(front))
for f in front:
    print("  ", f)
dom = [r["_row"] for r in rows if any(
    (o["Y1"] <= r["Y1"] and o["Y2"] <= r["Y2"] and (o["Y1"] < r["Y1"] or o["Y2"] < r["Y2"])) for o in rows)]
print("dominated:", len(dom), "-> pareto =", len(rows) - len(dom))

print("\n--- orientation screening ---")
e = sel(X1=0.98, X7=0.4, X8=1)
print("n:", len(e), [(r["X6"], r["Y1"], r["Y2"]) for r in sorted(e, key=lambda r: r["X6"])])
y1s = [r["Y1"] for r in e]
print("Y1 spread:", round(max(y1s) - min(y1s), 4), "max", max(y1s), "min", min(y1s))
sc = sorted((round((r["Y1"] + r["Y2"]) / 2, 4), r["X6"]) for r in e)
print("S scores:", sc, "min:", sc[0])

f0 = sel(X1=0.74, X7=0, X8=0)
print("\nX1=.74 X7=0 X8=0:", [(r["X6"], r["Y1"], r["Y2"]) for r in sorted(f0, key=lambda r: r["X6"])])
print("min Y1:", min((r["Y1"], r["X6"]) for r in f0), "min Y2:", min((r["Y2"], r["X6"]) for r in f0))

print("\n--- CSV concordance ---")
cr = list(csv.DictReader(open(os.path.join(SRC, "SRC_a08b15340994__data.csv"), encoding="utf-8")))
print("csv rows:", len(cr), "header:", list(cr[0]))
key = lambda t: tuple(round(float(t[f]), 9) for f in H[:8])
csvmap = collections.defaultdict(list)
for r in cr:
    csvmap[key(r)].append(r)
print("distinct csv tuples:", len(csvmap), "dup tuples:", [k for k, v in csvmap.items() if len(v) > 1][:3])
wkey = collections.defaultdict(list)
for r in rows:
    wkey[key(r)].append(r)
print("distinct workbook tuples:", len(wkey))
match = set(csvmap) & set(wkey)
print("matched tuples:", len(match))
diff1 = diff2 = 0
for k in match:
    w = wkey[k][0]; c = csvmap[k][0]
    if abs(w["Y1"] - float(c["Y1"])) > 1e-10:
        diff1 += 1
    if abs(w["Y2"] - float(c["Y2"])) > 1e-10:
        diff2 += 1
print("Y1 diffs >1e-10:", diff1, "Y2 diffs >1e-10:", diff2)

print("\n--- I32 ---")
i32 = ws["I32"].value
r31 = rows[30]
print("I32:", repr(i32), "row31 features:", [r31[f] for f in H[:8]])
ckey = key(r31)
cc = csvmap.get(ckey)
print("csv record found:", len(cc) if cc else 0, cc[0] if cc else None)
if cc:
    print("csv Y1:", cc[0]["Y1"], "diff:", float(cc[0]["Y1"]) - i32, "csv Y2:", cc[0]["Y2"], "vs workbook J32:", ws["J32"].value)

print("\n--- summaries ---")
print("sum Y1:", round(sum(r["Y1"] for r in rows), 2), "n:", len(rows))
for v in (3.5, 7):
    s = [r["Y1"] for r in rows if r["X5"] == v]
    print("X5", v, "n", len(s), "mean Y1", round(sum(s) / len(s), 2))
gt = sum(1 for r in rows if r["Y1"] > r["Y2"])
print("Y1>Y2:", gt, "pct:", round(100 * gt / len(rows), 2))

print("\n--- templates X1..X5 ---")
t = collections.Counter(tuple(r[k] for k in ["X1", "X2", "X3", "X4", "X5"]) for r in rows)
print("templates:", len(t), "counts:", sorted(set(t.values())))
