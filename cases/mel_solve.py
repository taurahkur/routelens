"""Melbourne GTFS: all 32 questions."""
import os, csv, collections, heapq, math, datetime

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
F = dict(agency="SRC_179f38e05b94__agency.txt", levels="SRC_5c706a161653__levels.txt",
         calendar="SRC_dd4d119167a0__calendar.txt", calendar_dates="SRC_a499bf6a5ce6__calendar_dates.txt",
         routes="SRC_e461db035eba__routes.txt", trips="SRC_26d049dc8687__trips.txt",
         stops="SRC_9d999a4195e2__stops.txt", pathways="SRC_4777e72e4288__pathways.txt",
         transfers="SRC_98d8b66003b6__transfers.txt", stop_times="SRC_d06cdc5bef2e__stop_times.txt",
         shapes="SRC_d7a61e0acc5f__shapes.txt")
L = lambda k: list(csv.DictReader(open(os.path.join(SRC, F[k]), encoding="utf-8-sig", newline="")))
stops_rows = L("stops")
stops = {s["stop_id"]: s for s in stops_rows}
routes = L("routes")
trips = L("trips")
trip_by_id = {t["trip_id"]: t for t in trips}
cal = L("calendar")
cdates = L("calendar_dates")
pathways = L("pathways")
transfers = L("transfers")

print("stops", len(stops), "trips", len(trips), "pathways", len(pathways), "transfers", len(transfers))

# ---------- snapshot-and-record-identity ----------
lt = collections.Counter((s["location_type"] or "0") for s in stops_rows)
print("\n--- 1af4836b location_type breakdown ---", dict(lt))
print(" distinct shape ids / coord records:")
shape_ids = set()
npts = 0
for r in csv.DictReader(open(os.path.join(SRC, F["shapes"]), encoding="utf-8-sig", newline="")):
    shape_ids.add(r["shape_id"]); npts += 1
print("   shapes:", len(shape_ids), "coordinate records:", npts)
print(" trip ids:", len(set(t["trip_id"] for t in trips)), "rows:", len(trips))

WD = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
def dow(d):  # 0=Mon
    return d.weekday()

def base_services(date):
    ds = date.strftime("%Y%m%d")
    return {c["service_id"] for c in cal
            if c["start_date"] <= ds <= c["end_date"] and c[WD[dow(date)]] == "1"}

def active_services(date):
    ds = date.strftime("%Y%m%d")
    act = set(base_services(date))
    for e in cdates:
        if e["date"] == ds:
            if e["exception_type"] == "1":
                act.add(e["service_id"])
            else:
                act.discard(e["service_id"])
    return act

NOV4 = datetime.date(2026, 11, 4)
NOV7 = datetime.date(2026, 11, 7)
DEC26 = datetime.date(2026, 12, 26)
DEC28 = datetime.date(2026, 12, 28)

print("\n--- 4 Nov 2026 active services ---", sorted(active_services(NOV4)))
print("--- 7 Nov 2026 ---", sorted(active_services(NOV7)))
print("--- 26 Dec 2026 ---", sorted(active_services(DEC26)), "base-only:", sorted(base_services(DEC26)))
print("--- 28 Dec 2026 ---", sorted(active_services(DEC28)), "base-only:", sorted(base_services(DEC28)))

svc_nov4 = active_services(NOV4)
print("\n4 Nov trips:", sum(1 for t in trips if t["service_id"] in svc_nov4))
print("4 Nov bike-prohibited (bikes_allowed=2):", sum(1 for t in trips if t["service_id"] in svc_nov4 and t["bikes_allowed"] == "2"))
print("whole-table bike-prohibited:", sum(1 for t in trips if t["bikes_allowed"] == "2"))
print("4 Nov trips bfeed801:", sum(1 for t in trips if t["service_id"] in svc_nov4))

svc_26 = active_services(DEC26)
print("\nBoxing Day active trips:", sum(1 for t in trips if t["service_id"] in svc_26))
print("Boxing Day weekday-flag trips (ignore exceptions):", sum(1 for t in trips if t["service_id"] in base_services(DEC26)))
svc_28 = active_services(DEC28)
print("28 Dec active services:", sorted(svc_28), "trips:", sum(1 for t in trips if t["service_id"] in svc_28))
print("28 Dec base-only services:", sorted(base_services(DEC28)))
print("calendar end dates:", sorted({c["end_date"] for c in cal}), "max:", max(c["end_date"] for c in cal))

# ---------- overnight-and-civil-time ----------
OTRIP = "02-BEG--74-T2-3084"
tt = [r for r in csv.DictReader(open(os.path.join(SRC, F["stop_times"]), encoding="utf-8-sig", newline=""))
      if r["trip_id"] == OTRIP]
tt.sort(key=lambda r: int(r["stop_sequence"]))
print("\n--- overnight trip", OTRIP, "stops:", len(tt), "service:", trip_by_id.get(OTRIP, {}).get("service_id"))
print(" first:", tt[0]["stop_id"], tt[0]["departure_time"], stops[tt[0]["stop_id"]]["stop_name"])
print(" last:", tt[-1]["stop_id"], tt[-1]["arrival_time"], stops[tt[-1]["stop_id"]]["stop_name"])
print(" dest stop 11214 rows:", [(r["stop_id"], r["arrival_time"]) for r in tt if r["stop_id"] == "11214"])
print(" trip service active on 7 Nov?", trip_by_id[OTRIP]["service_id"] in active_services(NOV7))
print(" trip service active on 8 Nov?", trip_by_id[OTRIP]["service_id"] in active_services(datetime.date(2026, 11, 8)))

# ---------- vehicle-rules ----------
REP = "02-WER-R-73-T5_WD07-BW0001"
print("\n--- replacement trip", REP, "---", trip_by_id.get(REP))
for tid in ("02-ALM--73-T5-2212", "02-BEG--73-T5-3613"):
    print(" ", tid, trip_by_id.get(tid))
    sub = [r for r in csv.DictReader(open(os.path.join(SRC, F["stop_times"]), encoding="utf-8-sig", newline=""))
           if r["trip_id"] == tid]
    sub.sort(key=lambda r: int(r["stop_sequence"]))
    print("    first", sub[0]["stop_id"], sub[0]["departure_time"], "| last", sub[-1]["stop_id"], sub[-1]["arrival_time"])
    fl = [r for r in sub if stops[r["stop_id"]]["parent_station"] or "Flin" in stops[r["stop_id"]]["stop_name"]]
    print("    flinders-ish:", [(r["stop_id"], stops[r["stop_id"]]["stop_name"], r["arrival_time"], r["departure_time"]) for r in fl])

print("\n--- route_type values ---", collections.Counter(r["route_type"] for r in routes))
rep_routes = [r for r in routes if "Replacement Bus" in r["route_short_name"]]
print(" replacement-bus route records:", len(rep_routes))
print(" by route_type:", collections.Counter(r["route_type"] for r in rep_routes))
