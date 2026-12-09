"""Seremban GTFS: stop groups, timetables and itinerary search."""
import os, io, zipfile, csv, collections, json

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
FEEDS = {"A": "SRC_625739440a7f__seremban_a.zip", "B": "SRC_e4d02c4824ef__seremban_b.zip"}

stops, trips, times, routes = {}, {}, [], {}
for op, f in FEEDS.items():
    z = zipfile.ZipFile(os.path.join(SRC, f))
    rd = lambda n: list(csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig", newline="")))
    for s in rd("stops.txt"):
        stops[(op, s["stop_id"])] = s
    for r in rd("routes.txt"):
        routes[(op, r["route_id"])] = r
    tr = rd("trips.txt")
    for t in tr:
        trips[(op, t["trip_id"])] = t
    for st in rd("stop_times.txt"):
        times.append((op, st))

print("stops", len(stops), "trips", len(trips), "stop_times", len(times))

names = collections.Counter()
for k, s in stops.items():
    names[s["stop_name"].strip().upper()] += 1
for pat in ("TERMINAL", "NILAI", "KLIA", "DICKSON"):
    print("\n--", pat)
    for n, c in sorted(names.items()):
        if pat in n:
            print("   ", n, c, "| ops:", sorted(set(k[0] for k, s in stops.items() if s["stop_name"].strip().upper() == n)))

# group function
def group(name):
    n = name.strip().upper()
    if "TERMINAL" in n and ("ONE" in n or "1" in n):
        return "T1"
    if "NILAI SENTRAL" in n:
        return "NILAI"
    if "KLIA" in n:
        return "KLIA"
    if "DICKSON" in n:
        return "PD"
    return None

gcount = collections.Counter()
gids = collections.defaultdict(set)
for k, s in stops.items():
    g = group(s["stop_name"])
    if g:
        gcount[g] += 1
        gids[g].add(k)
print("\nstop-group membership counts:", dict(gcount))

# per-trip ordered stop events
bytrip = collections.defaultdict(list)
for op, st in times:
    bytrip[(op, st["trip_id"])].append(st)
for k in bytrip:
    bytrip[k].sort(key=lambda s: int(s["stop_sequence"]))

def hms(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + int(s)

def fmt(sec):
    return "%02d:%02d:%02d" % (sec // 3600, sec % 3600 // 60, sec % 60)

# events at a group
def events(g):
    """yield (dep_sec, arr_sec, op, route, trip, stop_id) touching group g"""
    out = []
    for (op, tid), evs in bytrip.items():
        t = trips[(op, tid)]
        rid = t["route_id"]
        for e in evs:
            if group(stops[(op, e["stop_id"])]["stop_name"]) == g:
                out.append((hms(e["departure_time"]), hms(e["arrival_time"]), op, rid, tid, e["stop_id"],
                            int(e["pickup_type"]), int(e["drop_off_type"])))
    return out

print("\n=== N57 departures from NILAI (to KLIA) ===")
n57 = [e for e in events("NILAI") if e[3] == "N57"]
for e in sorted(n57):
    print("  op", e[2], "trip", e[4], "dep", fmt(e[0]), "stop", stops[(e[2], e[5])]["stop_name"], "pickup", e[6])

print("\n=== N57 arrivals at KLIA ===")
k = [e for e in events("KLIA") if e[3] == "N57"]
for e in sorted(k)[:6]:
    print("  op", e[2], "trip", e[4], "arr", fmt(e[1]), stops[(e[2], e[5])]["stop_name"], "dropoff", e[7])
print("  count:", len(k))

print("\n=== N50 / N52 at T1 -> NILAI ===")
for rid in ("N50", "N52"):
    for e in sorted(x for x in events("T1") if x[3] == rid):
        print("  ", rid, "op", e[2], "trip", e[4], "dep", fmt(e[0]))

print("\n=== N30A at T1 (arrival) ===")
for e in sorted(x for x in events("T1") if x[3] == "N30A"):
    print("  op", e[2], "trip", e[4], "arr", fmt(e[1]), "dep", fmt(e[0]))

print("\n=== PD departures ===")
for e in sorted(events("PD"))[:40]:
    print("  ", e[3], "op", e[2], "trip", e[4], "dep", fmt(e[0]), stops[(e[2], e[5])]["stop_name"])
