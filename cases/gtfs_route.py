"""Seremban GTFS router and timetable answers."""
import os, io, zipfile, csv, collections

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
FEEDS = {"A": "SRC_625739440a7f__seremban_a.zip", "B": "SRC_e4d02c4824ef__seremban_b.zip"}
stops, trips, bytrip, routes = {}, {}, collections.defaultdict(list), {}
for op, f in FEEDS.items():
    z = zipfile.ZipFile(os.path.join(SRC, f))
    rd = lambda n: list(csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig", newline="")))
    for s in rd("stops.txt"):
        stops[(op, s["stop_id"])] = s
    for r in rd("routes.txt"):
        routes[(op, r["route_id"])] = r
    for t in rd("trips.txt"):
        trips[(op, t["trip_id"])] = t
    for st in rd("stop_times.txt"):
        bytrip[(op, st["trip_id"])].append(st)
for k in bytrip:
    bytrip[k].sort(key=lambda s: int(s["stop_sequence"]))

hms = lambda t: int(t.split(":")[0]) * 3600 + int(t.split(":")[1]) * 60 + int(t.split(":")[2])
fmt = lambda s: "%02d:%02d" % (s // 3600, s % 3600 // 60)

def grp(name):
    n = name.strip().upper()
    if "NILAI SENTRAL" in n:
        return "NILAI"
    if n in ("TERMINAL ONE", "TERMINAL1", "TERMINAL 1"):
        return "T1"
    if n in ("KLIA2",):
        return "KLIA2"
    if n == "TERMINAL PORT DICKSON":
        return "PD"
    return None

# itinerary legs: (dep_sec, arr_sec, op, route, trip, from_stop, to_stop)
legs = []
for (op, tid), evs in bytrip.items():
    rid = trips[(op, tid)]["route_id"]
    for i in range(len(evs) - 1):
        for j in range(i + 1, len(evs)):
            a, b = evs[i], evs[j]
            ga = grp(stops[(op, a["stop_id"])]["stop_name"])
            gb = grp(stops[(op, b["stop_id"])]["stop_name"])
            if ga and gb and ga != gb:
                if int(a["pickup_type"]) == 1 or int(b["drop_off_type"]) == 1:
                    continue
                legs.append((hms(a["departure_time"]), hms(b["arrival_time"]), op, rid, tid, ga, gb))
print("usable legs:", len(legs))

TRANSFER = 8 * 60

def best(start_group, end_group, ready, max_legs=2, extra_delay=None):
    """earliest arrival; returns list of itinerary tuples"""
    out = []
    if max_legs == 1:
        for l in legs:
            if l[5] == start_group and l[6] == end_group and l[0] >= ready:
                out.append((l[1], [l]))
        return sorted(out, key=lambda x: x[0])
    for l1 in legs:
        if l1[5] != start_group or l1[0] < ready:
            continue
        nxt = l1[1] + TRANSFER
        for l2 in legs:
            if l2[5] == l1[6] and l2[6] == end_group and l2[0] >= nxt:
                out.append((l2[1], [l1, l2]))
    return sorted(out, key=lambda x: x[0])

def show(label, res, n=4):
    print("\n###", label)
    for arr, it in res[:n]:
        print("  arrive", fmt(arr))
        for l in it:
            print("     %s %-5s %-12s dep %s -> arr %s  (%s->%s)" % (l[2], l[3], l[4], fmt(l[0]), fmt(l[1]), l[5], l[6]))

# Q: T1 07:12 -> KLIA2
show("T1 07:12 -> KLIA2", best("T1", "KLIA2", hms("07:12:00")))
# Q: PD 07:25 -> NILAI
show("PD 07:25 -> NILAI", best("PD", "NILAI", hms("07:25:00")))

print("\n--- direct N50/N52 T1 -> NILAI after 08:10 ---")
for l in sorted(x for x in legs if x[5] == "T1" and x[6] == "NILAI" and x[0] >= hms("08:10:00"))[:8]:
    print("  %-5s %-12s dep %s -> arr %s" % (l[3], l[4], fmt(l[0]), fmt(l[1])))

print("\n--- N50 07:30 arrival at NILAI ---")
for l in legs:
    if l[3] == "N50" and l[5] == "T1" and l[6] == "NILAI" and l[0] == hms("07:30:00"):
        print("  trip", l[4], "dep", fmt(l[0]), "arr", fmt(l[1]))

print("\n--- N57 NILAI -> KLIA2 all departures ---")
n57 = sorted((l[0], l[1], l[4]) for l in legs if l[3] == "N57" and l[5] == "NILAI" and l[6] == "KLIA2")
print("count:", len(n57), "first:", [(fmt(a), fmt(b), t) for a, b, t in n57[:5]])
print("last:", [(fmt(a), fmt(b), t) for a, b, t in n57[-5:]])
bad = [(a, b, t) for a, b, t in n57 if b < a]
print("negative-duration trips:", [(fmt(a), fmt(b), t) for a, b, t in bad])

print("\n--- N57 reverse KLIA->NILAI count ---")
rev = [l for l in legs if l[3] == "N57" and l[5] == "KLIA2" and l[6] == "NILAI"]
print("reverse legs:", len(rev), "first dep:", fmt(min(l[0] for l in rev)) if rev else None)

print("\n--- N57 departures 07:00-09:00 from NILAI ---")
w = [t for t in n57 if hms("07:00:00") <= t[0] < hms("09:00:00")]
print("count:", len(w), [fmt(a) for a, b, t in w])

print("\n--- trip R1705004_T55 full sequence ---")
for e in bytrip[("A", "R1705004_T55")][:4]:
    print("  ", e["stop_sequence"], e["arrival_time"], e["departure_time"], stops[("A", e["stop_id"])]["stop_name"])
print("--- trip R1705004_T1 ---")
for e in bytrip[("A", "R1705004_T1")][:3]:
    print("  ", e["stop_sequence"], e["arrival_time"], e["departure_time"], stops[("A", e["stop_id"])]["stop_name"])

print("\n--- PD -> T1 legs after 07:20 ---")
for l in sorted(x for x in legs if x[5] == "PD" and x[6] == "T1" and x[0] >= hms("07:20:00"))[:8]:
    print("  %-5s %-12s dep %s -> arr %s" % (l[3], l[4], fmt(l[0]), fmt(l[1])))
