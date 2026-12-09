"""ElectricityLoadDiagrams (8-client teaching CSV) computations."""
import csv, os, collections, datetime

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
P = os.path.join(SRC, "SRC_c895480d4a54__EightClients_CompletePeriod.csv")

def num(s):
    s = s.strip()
    if not s:
        return 0.0
    return float(s.replace(".", "").replace(",", "."))

rows = []
with open(P, encoding="utf-8-sig", newline="") as fh:
    rd = csv.reader(fh, delimiter=";")
    hdr = next(rd)
    clients = hdr[1:]
    for r in rd:
        rows.append((r[0], [num(x) for x in r[1:]]))
print("clients:", len(clients), clients)
print("rows:", len(rows), "first:", rows[0][0], "last:", rows[-1][0])
idx = {c: i for i, c in enumerate(clients)}

dates = [r[0][:10] for r in rows]
by_date = collections.defaultdict(list)
for ts, v in rows:
    by_date[ts[:10]].append((ts, v))
print("distinct dates:", len(by_date))
cnt = collections.Counter(len(v) for v in by_date.values())
print("rows-per-date distribution:", dict(cnt))
short = [d for d, v in by_date.items() if len(v) != 96]
print("dates not having 96 rows:", len(short), short[:5])

print("\n2012 rows:", sum(1 for d in dates if d.startswith("2012")))
print("2011 rows:", sum(1 for d in dates if d.startswith("2011")))
print("2013 rows:", sum(1 for d in dates if d.startswith("2013")))
print("2014 rows:", sum(1 for d in dates if d.startswith("2014")))
print("2015 rows:", sum(1 for d in dates if d.startswith("2015")))
print("max timestamp:", max(r[0] for r in rows))
print("min timestamp:", min(r[0] for r in rows))

def day(d, client):
    return [(ts, v[idx[client]]) for ts, v in by_date[d]]

print("\n--- 25 Mar 2012 spring ---")
for d in ("2012-03-25", "2012-10-28"):
    r = by_date[d]
    print(d, "rows:", len(r), "labels:", r[0][0][11:], "->", r[-1][0][11:])
    for cl in ("MT_003", "MT_162"):
        dd = day(d, cl)
        z = [ts for ts, x in dd if x == 0]
        print("  ", cl, "zeros:", len(z), "zero labels:", [t[11:16] for t in z][:12])
        print("     value at 01:15:", [x for ts, x in dd if ts[11:16] == "01:15"])

print("\n--- MT_162 25 Mar 2012 means ---")
dd = [x for ts, x in day("2012-03-25", "MT_162")]
nz = [x for x in dd if x != 0]
print("n:", len(dd), "mean all:", round(sum(dd) / len(dd), 6), "| n nonzero:", len(nz), "mean nonzero:", round(sum(nz) / len(nz), 6))
print("sum kW:", round(sum(dd), 6), "kWh:", round(sum(dd) / 4, 6))

print("\n--- MT_162 18 Jun 2012 vs 2013 ---")
for d in ("2012-06-18", "2013-06-18"):
    v = [x for ts, x in day(d, "MT_162")]
    print(d, "rows:", len(v), "sum kW:", round(sum(v), 6), "kWh:", round(sum(v) / 4, 6))
a = sum(x for ts, x in day("2012-06-18", "MT_162")) / 4
b = sum(x for ts, x in day("2013-06-18", "MT_162")) / 4
print("change pct:", round(100 * (b - a) / a, 4))

print("\n--- MT_162 16 Jan 2012 ---")
d0 = day("2012-01-16", "MT_162")
print("rows:", len(d0), "sum kW:", round(sum(x for ts, x in d0), 6), "kWh:", round(sum(x for ts, x in d0) / 4, 6))
mx = max(d0, key=lambda t: t[1])
print("max:", mx[0], mx[1])
print("mean power:", round(sum(x for ts, x in d0) / len(d0), 6), "| kWh/96:", round(sum(x for ts, x in d0) / 4 / 96, 6))
print("first value:", rows[0][0], rows[0][1][idx["MT_162"]])

print("\n--- tariff 16 Jan 2012 MT_162 ---")
e1 = sum(x for ts, x in d0 if ts[11:16] < "07:00") / 4
e2 = sum(x for ts, x in d0 if ts[11:16] >= "07:00") / 4
print("before 07:00 kWh:", round(e1, 6), "after kWh:", round(e2, 6), "cost:", round(e1 * 0.12 + e2 * 0.25, 6))

print("\n--- portfolio 16 Jan 2012 ---")
tri = {c: [x for ts, x in day("2012-01-16", c)] for c in ("MT_125", "MT_162", "MT_200")}
tot = [sum(tri[c][i] for c in tri) for i in range(len(d0))]
i_max = max(range(len(tot)), key=lambda i: tot[i])
print("max simultaneous:", round(tot[i_max], 6), "at", d0[i_max][0])
print("sum of separate maxima:", round(sum(max(v) for v in tri.values()), 6))
ex = [(round(tot[i] - 1600, 6), d0[i][0]) for i in range(len(tot)) if tot[i] > 1600]
print("labels over 1600:", len(ex), "largest excess:", max(ex) if ex else None)
removed = sum(tot[i] - 1250 for i in range(len(tot)) if tot[i] > 1250) / 4
print("energy removed by 1250 cap:", round(removed, 6))
print("labels over 1250:", sum(1 for t in tot if t > 1250))

print("\n--- MT_370 zeros ---")
m370 = [v[idx["MT_370"]] for ts, v in rows]
pos = [(ts,) for ts, v in rows if v[idx["MT_370"]] > 0]
print("first positive:", pos[0][0] if pos else None, "count positive:", len(pos))
print("positive before 2013:", sum(1 for ts, v in rows if v[idx["MT_370"]] > 0 and ts[:4] in ("2011", "2012")))

print("\n--- MT_347 tail ---")
m347 = [(ts, v[idx["MT_347"]]) for ts, v in rows]
lastpos = [ts for ts, v in m347 if v > 0][-1]
print("last positive:", lastpos)
print("tail zeros:", sum(1 for ts, v in m347 if v == 0 and ts > lastpos))

print("\n--- baseline for 16 Jan 2012 all clients ---")
for c in clients:
    print("  ", c, "kWh:", round(sum(x for ts, x in day("2012-01-16", c)) / 4, 6))
