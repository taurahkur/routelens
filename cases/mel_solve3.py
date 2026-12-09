"""Melbourne GTFS part 3: remaining lookups."""
import os, csv, collections, math

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
F = dict(stops="SRC_9d999a4195e2__stops.txt", transfers="SRC_98d8b66003b6__transfers.txt",
         levels="SRC_5c706a161653__levels.txt", trips="SRC_26d049dc8687__trips.txt",
         stop_times="SRC_d06cdc5bef2e__stop_times.txt", pathways="SRC_4777e72e4288__pathways.txt")
L = lambda k: list(csv.DictReader(open(os.path.join(SRC, F[k]), encoding="utf-8-sig", newline="")))
stops_rows = L("stops")
stops = {s["stop_id"]: s for s in stops_rows}

print("--- entrances used ---")
for sid in ("vic:rail:FGS_EN1", "vic:rail:FGS_EN2", "vic:rail:FGS_LII", "10920", "vic:rail:BON_EN3", "11229"):
    print(" ", sid, stops.get(sid))

print("\n--- Flagstaff children ---")
for s in stops_rows:
    if s["parent_station"] == "vic:rail:FGS":
        print("  ", s["stop_id"], "|", s["stop_name"], "| lt", repr(s["location_type"]), "| plat", repr(s.get("platform_code")), "| wc", repr(s["wheelchair_boarding"]))

def hav(lat1, lon1, lat2, lon2):
    R = 6371008.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))

p1 = stops["10920"]
print("\n--- within 100 m of Flagstaff platform 1 (10920) ---")
near = []
for s in stops_rows:
    try:
        d = hav(float(p1["stop_lat"]), float(p1["stop_lon"]), float(s["stop_lat"]), float(s["stop_lon"]))
    except (ValueError, KeyError):
        continue
    if d <= 100:
        near.append((d, s))
near.sort()
print(" total location records:", len(near))
print(" by location_type:", collections.Counter((s["location_type"] or "0") for d, s in near))
sp = [s for d, s in near if (s["location_type"] or "0") == "0"]
print(" stop/platform-coded:", len(sp))
print(" distinct parent_station keys:", len({s["parent_station"] for s in sp}),
      sorted({s["parent_station"] for s in sp}))
for d, s in near[:12]:
    print("   %8.2f %s lt=%s plat=%s parent=%s" % (d, s["stop_id"], s["location_type"] or "0", s.get("platform_code"), s["parent_station"]))

print("\n--- closest entrance to platform 9 ---")
p9 = [s for s in stops_rows if s["parent_station"] == "vic:rail:FGS" and (s.get("platform_code") == "9")]
print(" platform9 rows:", [(s["stop_id"], s["stop_name"]) for s in p9])
for target in p9:
    ents = [s for s in stops_rows if s["parent_station"] == "vic:rail:FGS" and s["location_type"] == "2"]
    ds = sorted((hav(float(target["stop_lat"]), float(target["stop_lon"]), float(e["stop_lat"]), float(e["stop_lon"])), e) for e in ents)
    print("  target", target["stop_id"], target["stop_name"])
    for d, e in ds[:4]:
        print("     %8.2f %s %s" % (d, e["stop_id"], e["stop_name"]))

print("\n--- through pair transfer ---")
tr = [t for t in L("transfers") if t["from_trip_id"] == "02-ALM--73-T5-2212" or t["to_trip_id"] == "02-BEG--73-T5-3613"]
for t in tr:
    print("  ", t)
print("\n transfers with transfer_type 4:", sum(1 for t in L("transfers") if t["transfer_type"] == "4"))
fl = [t for t in L("transfers") if t["from_stop_id"] == "11214" or t["to_stop_id"] == "11214"]
print(" Flinders St 11214 transfers:", len(fl), "| empty min_transfer_time:", sum(1 for t in fl if not t["min_transfer_time"].strip()))
for t in fl[:6]:
    print("   ", t)

print("\n--- Blackburn Lift 1 / Heyington ---")
for s in stops_rows:
    if "Blackburn" in s["stop_name"] and "Lift" in s["stop_name"]:
        print("  ", s)
for s in stops_rows:
    if s["stop_id"].startswith("vic:rail:BLK") or s["parent_station"].startswith("vic:rail:BLK"):
        print("  BLK:", s["stop_id"], "|", s["stop_name"], "| lt", s["location_type"], "| parent", s["parent_station"], "| wc", repr(s["wheelchair_boarding"]))
print()
for s in stops_rows:
    if "Heyington" in s["stop_name"] or s["stop_id"].startswith("vic:rail:HEY") or s["parent_station"].startswith("vic:rail:HEY"):
        print("  HEY:", s["stop_id"], "|", s["stop_name"], "| lt", s["location_type"], "| parent", s["parent_station"], "| wc", repr(s["wheelchair_boarding"]))
