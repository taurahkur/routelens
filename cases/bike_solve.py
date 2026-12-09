"""Deterministic computations for the 6 Capital Bikeshare cases."""
import os, csv, json, collections, datetime

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
DAY = list(csv.DictReader(open(os.path.join(SRC, "SRC_7824dbf4af25__day.csv"), encoding="utf-8")))
HOUR = list(csv.DictReader(open(os.path.join(SRC, "SRC_9653e8986c3b__hour.csv"), encoding="utf-8")))
print("day rows:", len(DAY), "hour rows:", len(HOUR))
print("day header:", list(DAY[0]))
print("hour first:", HOUR[0])
print("hour last:", HOUR[-1])
print("day first:", DAY[0])
print("day last:", DAY[-1])

print("\n--- period ---")
print("day date range:", DAY[0]["dteday"], DAY[-1]["dteday"])
print("yr values:", sorted(set(d["yr"] for d in DAY)))
print("yr->dates:", {y: (min(d["dteday"] for d in DAY if d["yr"] == y), max(d["dteday"] for d in DAY if d["yr"] == y)) for y in ("0", "1")})

print("\n--- hourly completeness ---")
dates = sorted(set(h["dteday"] for h in HOUR))
print("distinct hour dates:", len(dates), "expected full grid:", len(DAY) * 24)
by = collections.defaultdict(set)
for h in HOUR:
    by[h["dteday"]].add(int(h["hr"]))
missing = {d: sorted(set(range(24)) - v) for d, v in by.items() if len(v) < 24}
print("dates short of 24 hours:", len(missing))
print("absent date-hour pairs:", sum(len(v) for v in missing.values()))
print("sample missing:", dict(list(sorted(missing.items()))[:6]))
print("dates with no hourly rows at all:", len(set(d["dteday"] for d in DAY) - set(dates)))
print("blank cells in hour.csv:", sum(1 for h in HOUR for v in h.values() if v is None or str(v).strip() == ""))

print("\n--- catalogue vs file ---")
print("catalogue num_instances 17389, file rows:", len(HOUR), "gap:", 17389 - len(HOUR))

print("\n--- instant ---")
print("day instant=2 ->", [d for d in DAY if d["instant"] == "2"])
print("hour instant=2 ->", [h for h in HOUR if h["instant"] == "2"])
print("max instant day:", DAY[-1]["instant"], "max instant hour:", HOUR[-1]["instant"])

print("\n--- first/last temp ---")
t = float(HOUR[0]["temp"])
print("first temp:", t, "readme x41:", round(t * 41, 6), "meta x47-8:", round(t * 47 - 8, 6))
print("first hum:", HOUR[0]["hum"], "->", round(float(HOUR[0]["hum"]) * 100, 6), "%")
w = float(HOUR[-1]["windspeed"])
print("last windspeed:", w, "x67:", round(w * 67, 6))

print("\n--- 2012-02-29 ---")
print("29 Feb rows:", sorted(int(h["hr"]) for h in HOUR if h["dteday"] == "2012-02-29"))
print("day row for 2012-02-29:", [d for d in DAY if d["dteday"] == "2012-02-29"])
print("2012-10-30 rows:", [(int(h["hr"]), h["cnt"]) for h in sorted(HOUR, key=lambda x: (x["dteday"], int(x["hr"]))) if h["dteday"] == "2012-10-30"])

print("\n--- lowest daily cnt ---")
low = min(DAY, key=lambda d: int(d["cnt"]))
print("lowest day:", low["dteday"], "cnt:", low["cnt"], "casual:", low["casual"], "registered:", low["registered"],
      "hour rows:", len(by[low["dteday"]]), "hours:", sorted(by[low["dteday"]]))

print("\n--- 2011-01-02 temp ---")
h2 = [h for h in HOUR if h["dteday"] == "2011-01-02"]
d2 = [d for d in DAY if d["dteday"] == "2011-01-02"][0]
print("hours present:", sorted(int(h["hr"]) for h in h2), "n:", len(h2))
vals = [float(h["temp"]) for h in h2]
print("mean recorded: %.9f" % (sum(vals) / len(vals)), "mean/24 zero-fill: %.9f" % (sum(vals) / 24))
print("daily temp:", d2["temp"], "-> 6dp:", "%.6f" % float(d2["temp"]))
print("recorded %.6f  zerofill %.6f" % (sum(vals) / len(vals), sum(vals) / 24))

print("\n--- weathersit 4 ---")
w4 = [h for h in HOUR if h["weathersit"] == "4"]
print("rows:", len(w4), "cnt values:", [h["cnt"] for h in w4],
      "mean cnt:", round(sum(int(h["cnt"]) for h in w4) / len(w4), 2))
print("weathersit counts:", collections.Counter(h["weathersit"] for h in HOUR))

print("\n--- 29-30 Oct 2012 budget ---")
tot_c = tot_r = 0
dates_hit = 0
for day in ("2012-10-29", "2012-10-30"):
    rows = [h for h in HOUR if h["dteday"] == day]
    c = sum(int(h["casual"]) for h in rows)
    r = sum(int(h["registered"]) for h in rows)
    tot_c += c; tot_r += r
    print(" ", day, "rows:", len(rows), "casual:", c, "registered:", r, "cnt:", sum(int(h["cnt"]) for h in rows))
    if rows:
        dates_hit += 1
budget = 0.5 * tot_c + 0.2 * tot_r + 15 * dates_hit
print("casual:", tot_c, "registered:", tot_r, "dates with rentals:", dates_hit, "budget:", round(budget, 2),
      "raw:", budget)

print("\n--- highest daily demand ---")
hi = max(DAY, key=lambda d: int(d["cnt"]))
print("max day:", hi["dteday"], "cnt:", hi["cnt"], "casual:", hi["casual"],
      "share casual:", round(100 * int(hi["casual"]) / int(hi["cnt"]), 2), "hour rows:", len(by[hi["dteday"]]))

print("\n--- annual ---")
a11 = sum(int(d["cnt"]) for d in DAY if d["yr"] == "0")
a12 = sum(int(d["cnt"]) for d in DAY if d["yr"] == "1")
print("2011:", a11, "2012:", a12, "growth:", a12 - a11, "pct:", round(100 * (a12 - a11) / a11, 2))

print("\n--- day vs hour reconcile ---")
hday = collections.Counter()
for h in HOUR:
    hday[h["dteday"]] += int(h["cnt"])
print("total day cnt:", sum(int(d["cnt"]) for d in DAY), "total hour cnt:", sum(int(h["cnt"]) for h in HOUR))
disagree = [d["dteday"] for d in DAY if hday[d["dteday"]] != int(d["cnt"])]
print("disagreeing dates:", len(disagree), disagree[:10])
print("sum abs diff:", sum(abs(hday[d["dteday"]] - int(d["cnt"])) for d in DAY))

print("\n--- cnt identity ---")
bad_day = [d["dteday"] for d in DAY if int(d["cnt"]) != int(d["casual"]) + int(d["registered"])]
bad_hour = [h["instant"] for h in HOUR if int(h["cnt"]) != int(h["casual"]) + int(h["registered"])]
print("bad day:", len(bad_day), "bad hour:", len(bad_hour))

print("\n--- 2012 month max ---")
m = collections.Counter()
for d in DAY:
    if d["yr"] == "1":
        m[int(d["mnth"])] += int(d["cnt"])
print("2012 by month:", sorted(m.items()), "max:", max(m.items(), key=lambda kv: kv[1]))

print("\n--- hour profile by workingday ---")
for wd in ("1", "0"):
    agg = collections.defaultdict(list)
    for h in HOUR:
        if h["workingday"] == wd:
            agg[int(h["hr"])].append(int(h["cnt"]))
    means = {k: sum(v) / len(v) for k, v in agg.items()}
    best = max(means.items(), key=lambda kv: kv[1])
    print(" workingday", wd, "hour", best[0], "mean", round(best[1], 2), "n", len(agg[best[0]]))
    print("   counts per hour:", {k: len(v) for k, v in sorted(agg.items())})

print("\n--- daily avg by workingday ---")
for wd in ("1", "0"):
    v = [int(d["cnt"]) for d in DAY if d["workingday"] == wd]
    print(" workingday", wd, "dates", len(v), "mean", round(sum(v) / len(v), 2))

print("\n--- Christmas 2012 ---")
x = [d for d in DAY if d["dteday"] == "2012-12-25"]
print(x, "weekday:", x[0]["weekday"] if x else None)
print("weekday codes:", collections.Counter((d["weekday"], datetime.date.fromisoformat(d["dteday"]).strftime("%A")) for d in DAY[:14]))

print("\n--- hour 17 working days ---")
wd_dates = sorted(set(d["dteday"] for d in DAY if d["workingday"] == "1"))
rows17 = [h for h in HOUR if h["workingday"] == "1" and h["hr"] == "17"]
print("working dates:", len(wd_dates), "recorded hour-17 rows:", len(rows17))
s = sum(int(h["cnt"]) for h in rows17)
print("mean over recorded:", round(s / len(rows17), 2), "| mean over all working dates:", round(s / len(wd_dates), 2))
