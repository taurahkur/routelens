"""Print definitive per-route leg tables (directed)."""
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
    if "NILAI SENTRAL" in n: return "NILAI"
    if n in ("TERMINAL ONE", "TERMINAL1", "TERMINAL 1"): return "T1"
    if n == "KLIA2": return "KLIA2"
    if n == "TERMINAL PORT DICKSON": return "PD"
    return None

print("route -> trips, and first/last stop names")
for (op, rid) in sorted(routes):
    tids = [t for (o, t), v in trips.items() if o == op and v["route_id"] == rid]
    if not tids:
        continue
    firsts = set()
    for t in tids:
        evs = bytrip[(op, t)]
        firsts.add((stops[(op, evs[0]["stop_id"])]["stop_name"], stops[(op, evs[-1]["stop_id"])]["stop_name"]))
    print(f"  {op} {rid:5s} trips={len(tids):3d}  {sorted(firsts)}")

print("\n=== directed legs per route (group-level) ===")
tab = collections.defaultdict(list)
for (op, tid), evs in bytrip.items():
    rid = trips[(op, tid)]["route_id"]
    for i in range(len(evs) - 1):
        for j in range(i + 1, len(evs)):
            a, b = evs[i], evs[j]
            ga, gb = grp(stops[(op, a["stop_id"])]["stop_name"]), grp(stops[(op, b["stop_id"])]["stop_name"])
            if ga and gb and ga != gb:
                if int(a["pickup_type"]) == 1 or int(b["drop_off_type"]) == 1:
                    continue
                tab[(rid, ga, gb)].append((hms(a["departure_time"]), hms(b["arrival_time"]), tid))
for k in sorted(tab):
    v = sorted(tab[k])
    print(f"\n {k[0]} {k[1]}->{k[2]} n={len(v)}")
    print("   ", ", ".join(f"{fmt(a)}-{fmt(b)}" for a, b, t in v[:26]))
