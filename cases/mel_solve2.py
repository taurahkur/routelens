"""Melbourne GTFS part 2: pathway routing, distances, transfers."""
import os, csv, collections, heapq, math

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
F = dict(pathways="SRC_4777e72e4288__pathways.txt", stops="SRC_9d999a4195e2__stops.txt",
         transfers="SRC_98d8b66003b6__transfers.txt", levels="SRC_5c706a161653__levels.txt")
L = lambda k: list(csv.DictReader(open(os.path.join(SRC, F[k]), encoding="utf-8-sig", newline="")))
stops_rows = L("stops")
stops = {s["stop_id"]: s for s in stops_rows}
pathways = L("pathways")
transfers = L("transfers")

STEPFREE = {1, 5, 6, 7}
NOLIFT = {1, 6, 7}

def build(allowed, bidirectional_all=False):
    g = collections.defaultdict(list)
    for p in pathways:
        try:
            m = int(p["pathway_mode"])
        except ValueError:
            continue
        if m not in allowed:
            continue
        t = p["traversal_time"]
        w = int(t) if t.strip() else 0
        g[p["from_stop_id"]].append((p["to_stop_id"], w, p["pathway_id"], m))
        if p["is_bidirectional"] == "1" or bidirectional_all:
            g[p["to_stop_id"]].append((p["from_stop_id"], w, p["pathway_id"], m))
    return g

def dijkstra(g, src, dst):
    dist = {src: 0}
    prev = {}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 1 << 60):
            continue
        if u == dst:
            break
        for v, w, pid, m in g.get(u, ()):
            nd = d + w
            if nd < dist.get(v, 1 << 60):
                dist[v] = nd
                prev[v] = (u, pid, m)
                heapq.heappush(pq, (nd, v))
    if dst not in dist:
        return None, None
    path, cur = [], dst
    while cur != src:
        u, pid, m = prev[cur]
        path.append((u, cur, pid, m))
        cur = u
    return dist[dst], list(reversed(path))

def show(label, g, a, b):
    d, p = dijkstra(g, a, b)
    print("\n##", label, "->", b, "=", d, "seconds")
    if p:
        for u, v, pid, m in p:
            print("    %s -> %s  %s  mode %s" % (u, v, pid, m))
    return d, p

BON_P2 = "11229"
BON_EN3 = "vic:rail:BON_EN3"
print("Bonbeach p2:", stops.get(BON_P2, {}).get("stop_name"), "| en3:", stops.get(BON_EN3, {}).get("stop_name"))
print("pathways count:", len(pathways), "| zero traversal:", sum(1 for p in pathways if p["traversal_time"].strip() and int(p["traversal_time"]) == 0),
      "| blank traversal:", sum(1 for p in pathways if not p["traversal_time"].strip()))
print("modes:", collections.Counter(p["pathway_mode"] for p in pathways))

g_sf = build(STEPFREE)
g_un = build(set(range(1, 8)))
g_bi = build(STEPFREE, bidirectional_all=True)

d_out, p_out = show("BON p2 -> EN3 (step-free)", g_sf, BON_P2, BON_EN3)
d_back, p_back = show("BON EN3 -> p2 (step-free)", g_sf, BON_EN3, BON_P2)
d_bi, p_bi = show("BON p2 -> EN3 (all bidirectional)", g_bi, BON_P2, BON_EN3)

print("\n--- Bonbeach pathways (BR1 / LI2) ---")
for p in pathways:
    if "BON" in p["pathway_id"] or "BON" in p["from_stop_id"] or "BON" in p["to_stop_id"]:
        if p["pathway_id"] in ("vic:rail:BON_BR1", "vic:rail:BON_LI2", "BON_BR1", "BON_LI2") or True:
            pass
ids = [p for p in pathways if "BR1" in p["pathway_id"] or "LI2" in p["pathway_id"]]
for p in ids[:20]:
    print("  ", p)

print("\n--- Flagstaff routes ---")
FGS_EN1, FGS_EN2, FGS_LII, FGS_P1 = "vic:rail:FGS_EN1", "vic:rail:FGS_EN2", "vic:rail:FGS_LII", "10920"
for a, nm in [(FGS_EN1, "Williams St EN1"), (FGS_EN2, "La Trobe St EN2")]:
    show(nm + " unrestricted", g_un, a, FGS_P1)
    show(nm + " without stairs", g_sf, a, FGS_P1)
    show(nm + " no lifts", build(NOLIFT), a, FGS_P1)

print("\n--- Flagstaff platform 9 ---")
p9 = [s for s in stops_rows if s["parent_station"] == "vic:rail:FGS" and s.get("platform_code") == "9"]
print(" platform 9 candidates:", [(s["stop_id"], s["stop_name"], s["location_type"], s["platform_code"]) for s in p9])
