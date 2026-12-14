"""Compute the SNCF station, equipment and GTFS journey facts."""
import csv
import json
import os
import re
import xml.etree.ElementTree as ET

S = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
X1 = S + r"\SRC_ab3be2a176cc__NeTEx_20261102.xml"
X2 = S + r"\SRC_6afa987dea8c__NeTEx_20261018.xml"
STATIONS = S + r"\SRC_300616157ffd__passenger-stations.csv"
EQUIP = S + r"\SRC_5195dc68e716__equipment-status.csv"
HOURS = S + r"\SRC_fe5a1ab1b0b3__station-hours.csv"
STOP_TIMES = S + r"\SRC_d06cdc5bef2e__stop_times.txt"
TRIPS = S + r"\SRC_26d049dc8687__trips.txt"
CAL = S + r"\SRC_dd4d119167a0__calendar.txt"
CALD = S + r"\SRC_a499bf6a5ce6__calendar_dates.txt"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\sncf\facts.json"

NS = "{http://www.netex.org.uk/netex}"


def guid_of(sid):
    for p in sid.split(":"):
        if re.fullmatch(r"[0-9a-fA-F-]{36}", p):
            return p
    return None


def scan(path):
    root = ET.parse(path).getroot()
    guids, names, equipment, lifts = set(), {}, {}, {}
    for sp in root.iter(NS + "StopPlace"):
        sid = sp.get("id")
        g = guid_of(sid or "")
        if g:
            guids.add(g)
        nm = sp.find(NS + "Name")
        names[sid] = nm.text if nm is not None else None
        for eq in sp.iter():
            tag = eq.tag.replace(NS, "")
            if tag.endswith("Equipment") and eq.get("id"):
                eid = eq.get("id")
                rec = {"tag": tag, "name": (eq.findtext(NS + "Name") or "").strip(),
                       "status": eq.get("status"), "station": names[sid]}
                equipment[eid] = rec
                if tag == "LiftEquipment":
                    lifts[eid] = rec
    return guids, names, equipment, lifts


def main():
    f = {}
    g1, names1, eq1, lifts1 = scan(X1)
    g2, names2, eq2, lifts2 = scan(X2)
    f["edition_20261102"] = {"stopplaces": len(names1), "guids": len(g1),
                             "equipment": len(eq1), "lifts": len(lifts1)}
    f["edition_20261018"] = {"stopplaces": len(names2), "guids": len(g2),
                             "equipment": len(eq2), "lifts": len(lifts2)}
    added, removed = set(eq1) - set(eq2), set(eq2) - set(eq1)
    f["equipment_editions"] = {"added": len(added), "disappeared": len(removed),
                               "net": len(eq1) - len(eq2),
                               "added_sample": sorted(added)[:3],
                               "removed_sample": sorted(removed)[:3]}

    stations = list(csv.DictReader(open(STATIONS, encoding="utf-8-sig"), delimiter=";"))
    sk = list(stations[0].keys())
    f["stations_columns"] = sk
    csv_guids = {r["Id_Gare"].strip() for r in stations if r.get("Id_Gare")}
    f["stations_csv"] = {"rows": len(stations), "guids": len(csv_guids)}
    f["guid_match"] = {"shared": len(csv_guids & g1), "csv_only": len(csv_guids - g1),
                       "xml_only": len(g1 - csv_guids)}
    f["guid_only_csv_sample"] = sorted(csv_guids - g1)[:3]
    f["guid_only_xml_sample"] = sorted(g1 - csv_guids)[:3]

    mag = {k: v for k, v in eq1.items() if (v["station"] or "") == "Magenta"}
    target = {k: v for k, v in mag.items() if "1013" in (v["name"] or "")}
    f["magenta_equipment_n"] = len(mag)
    f["magenta_1013"] = target

    eq_csv = list(csv.DictReader(open(EQUIP, encoding="utf-8-sig"), delimiter=";"))
    keys = list(eq_csv[0].keys()) if eq_csv else []
    f["equipment_csv_columns"] = keys
    eid_k = [k for k in keys if "equipement" in k.lower()][0]
    etat_k = [k for k in keys if "tat" in k][0]
    lib_k = [k for k in keys if "om de" in k.lower() or "libelle" in k.lower()][0]
    idx = {r[eid_k].strip(): r for r in eq_csv}
    f["equipment_csv_rows"] = len(eq_csv)
    f["magenta_1013_csv"] = [{"guid": k, "in_csv": k in idx,
                              "etat": (idx.get(k) or {}).get(etat_k),
                              "libelle": (idx.get(k) or {}).get(lib_k)} for k in target]
    f["magenta_lifts"] = {k: {"name": v["name"], "status": v["status"],
                              "csv_etat": (idx.get(k) or {}).get(etat_k),
                              "csv_libelle": (idx.get(k) or {}).get(lib_k)}
                          for k, v in lifts1.items() if (v["station"] or "") == "Magenta"}
    f["magenta_lift_status_counts"] = {}
    for k, v in f["magenta_lifts"].items():
        key = f"{v['status']}|{v['csv_etat']}"
        f["magenta_lift_status_counts"][key] = f["magenta_lift_status_counts"].get(key, 0) + 1

    hrs = list(csv.DictReader(open(HOURS, encoding="utf-8-sig"), delimiter=";"))
    f["hours_columns"] = list(hrs[0].keys())
    f["massiac_hours"] = [r for r in hrs if "Massiac" in " ".join(str(v) for v in r.values())]

    trip = "02-BEG--74-T2-3076"
    rows = [r for r in csv.DictReader(open(STOP_TIMES, encoding="utf-8-sig"))
            if r["trip_id"] == trip]

    def secs(t):
        h, m, s = (int(x) for x in t.split(":"))
        return h * 3600 + m * 60 + s

    rows.sort(key=lambda r: int(r["stop_sequence"]))
    first, last = rows[0], rows[-1]
    f["journey"] = {"trip_id": trip, "stops": len(rows),
                    "first_seq": first["stop_sequence"], "first_dep": first["departure_time"],
                    "last_seq": last["stop_sequence"], "last_arr": last["arrival_time"],
                    "seconds": secs(last["arrival_time"]) - secs(first["departure_time"]),
                    "arrival_seconds": secs(last["arrival_time"]),
                    "next_calendar_date": secs(last["arrival_time"]) >= 86400}
    trips = {r["trip_id"]: r for r in csv.DictReader(open(TRIPS, encoding="utf-8-sig"))}
    f["journey"]["route"] = trips.get(trip, {}).get("route_id")
    f["journey"]["service"] = trips.get(trip, {}).get("service_id")
    svc = f["journey"]["service"]
    f["journey"]["calendar"] = [r for r in csv.DictReader(open(CAL, encoding="utf-8-sig"))
                                if r["service_id"] == svc]
    f["journey"]["calendar_dates"] = [r for r in csv.DictReader(open(CALD, encoding="utf-8-sig"))
                                      if r["service_id"] == svc]
    f["journey"]["exceptions_20261107"] = [r for r in csv.DictReader(open(CALD, encoding="utf-8-sig"))
                                           if r["date"] == "20261107"]

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str)[:7000])


if __name__ == "__main__":
    main()


