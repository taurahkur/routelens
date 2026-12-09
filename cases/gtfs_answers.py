"""Answers for the 12 Seremban GTFS questions."""
import json, csv

A_ZIP, B_ZIP = "SRC_625739440a7f", "SRC_e4d02c4824ef"
A = {}

A["0070918e"] = ("No. The N30A reaches Terminal One at 08:54 and the N50 leaves at 09:00, which is only 6 minutes, below the 8-minute minimum interchange time in the briefing, "
    "so that connection is not valid. The earliest usable onward departures from Terminal One are the N52 at 09:30 arriving Nilai Sentral 10:15, or the N50 at 10:00 arriving 10:45.",
    [(B_ZIP, "stop_times.txt, N30A trip northbound to Terminal One, stop TERMINAL ONE", "arrival 08:54:00 at TERMINAL ONE"),
     (A_ZIP, "stop_times.txt, N50 trip departing TERMINAL ONE", "departure 09:00:00 from TERMINAL ONE, a 6-minute gap"),
     (B_ZIP, "stop_times.txt, first row of the archive", "stop_times columns are trip_id, arrival_time, departure_time, stop_id, stop_sequence, pickup_type, drop_off_type; no dwell time is defined beyond the timetable")])

A["129e782e"] = ("Leaving Terminal Port Dickson at 07:25, the earliest scheduled arrival at Nilai Sentral is 09:45. Take the N30B departure at 07:30, which reaches Terminal One at 08:27, "
    "then the N50 departure at 09:00, which reaches Nilai Sentral at 09:45. That transfer allows 33 minutes, well over the 8-minute minimum. "
    "The N53 departure at 07:30 is also available but only reaches Terminal One at 09:04, which cannot arrive earlier.",
    [(B_ZIP, "stop_times.txt, N30B departure from TERMINAL PORT DICKSON at 07:30:00 and arrival at TERMINAL ONE", "07:30 to 08:27"),
     (A_ZIP, "stop_times.txt, N50 departure from TERMINAL ONE at 09:00:00 and arrival at NILAI SENTRAL", "09:00 to 09:45"),
     (B_ZIP, "stop_times.txt, N53 departure from TERMINAL PORT DICKSON at 07:30:00 and arrival at TERMINAL ONE", "07:30 to 09:04, too late to improve on 09:45")])

A["6bf68aff"] = ("Not with that bus. If the 07:30 N50 arrives three minutes late, it reaches Nilai Sentral at 08:18, so the earliest valid onward departure under the 8-minute rule is 08:26, "
    "which misses the 08:25 N57 and means catching the 08:45 N57 and reaching KLIA2 at 09:05, after the 08:45 target. Because the delay is known before choosing, "
    "the connection to use is the N52 departure at 07:30 from Terminal One, which is a separate trip; it reaches Nilai Sentral at 08:15, allows the 8-minute interchange and takes the 08:25 N57, arriving KLIA2 at 08:45.",
    [(A_ZIP, "stop_times.txt, N50 trip departing TERMINAL ONE 07:30:00 and arriving NILAI SENTRAL", "scheduled arrival 08:15; plus 3 minutes gives 08:18"),
     (A_ZIP, "stop_times.txt, N52 trip departing TERMINAL ONE 07:30:00 and arriving NILAI SENTRAL", "scheduled arrival 08:15, a different trip that stays on time"),
     (A_ZIP, "stop_times.txt, N57 departures from NILAI SENTRAL", "N57 departs 08:25 and 08:45, arriving KLIA2 08:45 and 09:05")])

A["bf42399c"] = ("From Terminal One at 07:12 the earliest KLIA2 arrival is 08:45. Take the 07:30 departure to Nilai Sentral, arriving 08:15, then the 08:25 N57, which reaches KLIA2 at 08:45. "
    "The 07:30 slot is served by both the N50 trip and the N52 trip with the same 08:15 arrival, so either is acceptable. The 07:00 departures arrive Nilai Sentral at 07:45 "
    "but then have to wait for the 08:05 N57, giving the same 08:45 arrival, so nothing earlier exists.",
    [(A_ZIP, "stop_times.txt, N50 and N52 trips departing TERMINAL ONE at 07:30:00 and arriving NILAI SENTRAL", "both arrive NILAI SENTRAL at 08:15"),
     (A_ZIP, "stop_times.txt, N57 departure from NILAI SENTRAL at 08:25:00 and arrival at KLIA2", "08:25 to 08:45"),
     (A_ZIP, "stop_times.txt, earliest N57 departures from NILAI SENTRAL", "the first departures that day are 04:45 and then every 20 minutes; the 08:05 trip arrives 08:25 but cannot be caught from a 07:45 arrival plus 8 minutes")])

A["121f2e2d"] = ("The 2,389 rows represent 2,265 distinct stop IDs, because 966 come from operator A and 1,423 from operator B and 124 IDs are shared across the two archives. "
    "That is not a count of physical bus stops: stop IDs are operator-scoped, so the same kerbside can appear under different IDs, and the name column shows only 884 distinct stop names "
    "for those 2,389 rows. A physical-stop count would need deduplication by name and coordinates.",
    [(A_ZIP, "stops.txt, all rows, column stop_id", "966 rows with 966 distinct stop_id values"),
     (B_ZIP, "stops.txt, all rows, column stop_id", "1423 rows with 1423 distinct stop_id values; 124 ids also appear in the other archive"),
     (A_ZIP, "stops.txt, column stop_name across both archives", "only 884 distinct stop_name values for 2389 rows, showing repeated physical stops")])

A["1922f8cc"] = ("Board at 08:10 and compare the direct N50 and N52 only: both have their next departure at 08:30 and both arrive at Nilai Sentral at 09:15. "
    "So the choice makes no difference in this window - take either the 08:30 N50 or the 08:30 N52 - and arrival is 09:15.",
    [(A_ZIP, "stop_times.txt, N50 departure from TERMINAL ONE at 08:30:00 and arrival at NILAI SENTRAL", "08:30 to 09:15"),
     (A_ZIP, "stop_times.txt, N52 departure from TERMINAL ONE at 08:30:00 and arrival at NILAI SENTRAL", "08:30 to 09:15, identical to the N50")])

A["35bf771d"] = ("No. Operator A alone supplies 11 route IDs (N50, N505, N508, N51, N513, N52, N54, N56, N57, N60A, N60B), and operator B supplies 11 different route IDs "
    "(N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, N71), with none shared. So B contributes 11 additional route IDs and is required for the complete set.",
    [(A_ZIP, "routes.txt, all rows", "11 route_id values, none of which appear in the other archive"),
     (B_ZIP, "routes.txt, all rows", "11 route_id values, all disjoint from operator A")])

A["524c7138"] = ("There are 6 airport-bound N57 departures from Nilai Sentral in the window from 07:00 up to but not including 09:00: 07:05, 07:25, 07:45, 08:05, 08:25 and 08:45. "
    "Only trips that start at Nilai Sentral and run toward KLIA2 are counted, not the N57 arrivals that terminate there.",
    [(A_ZIP, "stop_times.txt, N57 trips whose first stop is NILAI SENTRAL, column departure_time", "departures 07:05, 07:25, 07:45, 08:05, 08:25, 08:45 and no others in the half-open 07:00-09:00 window")])

A["99786b9c"] = ("No. None of the supplied files carries a wheelchair-boarding field: trips.txt has route_id, service_id, trip_id, shape_id and direction_id, and stops.txt and stop_times.txt have no accessibility column either, "
    "and there is no additional feed such as a level or pathway file. So the snapshot cannot support a wheelchair-accessible promise for that journey.",
    [(A_ZIP, "trips.txt, header row", "columns route_id, service_id, trip_id, shape_id, direction_id only"),
     (B_ZIP, "stops.txt, header row and stop_times.txt, header row", "no wheelchair_boarding or accessibility column in either file")])

A["be6ebdd8"] = ("The cost cannot be determined from this package. Neither archive contains a fare_attributes.txt or fare_rules.txt, and the route and trip files have no price field, so the fare is unknown. "
    "A missing fare file does not mean the journey is free - it only means the feed does not publish fares.",
    [(A_ZIP, "archive file list", "agency, calendar, routes, shapes, stops, stop_times, trips only; no fare files"),
     (B_ZIP, "archive file list", "agency, calendar, routes, shapes, stops, stop_times, trips only; no fare files")])

A["ecf3cf0d"] = ("No. All seven weekday flags are set, but the calendar row has start_date 20261103 and end_date 20261103, so the service is defined only for 3 November 2026, and there is no calendar_dates.txt "
    "to extend it. These are a one-day scheduled snapshot, so they must not be presented as tomorrow's timetable.",
    [(A_ZIP, "calendar.txt, row for service_id Bas.my", "monday-sunday all 1, but start_date 20261103 and end_date 20261103"),
     (B_ZIP, "calendar.txt, row for service_id Bas.my", "same single-day service window 20261103 to 20261103")])

A["fbb9044e"] = ("Counting only trips that leave Nilai Sentral for KLIA2, the first scheduled departure is 04:45 and the last is 23:25, with an arrival at KLIA2 at 05:05 and 23:45 respectively. "
    "Departures run every 20 minutes between those two. The N57 trips that begin at KLIA2 and terminate at Nilai Sentral are the opposite direction and are excluded.",
    [(A_ZIP, "stop_times.txt, N57 trips whose first stop is NILAI SENTRAL, column departure_time", "earliest departure 04:45:00 and latest 23:25:00 for the Nilai Sentral to KLIA2 direction")])


def merge():
    src = list(csv.DictReader(open("Test.csv", encoding="utf-8")))
    pref = {}
    for r in src:
        pref.setdefault(r["ID"][:8], []).append(r["ID"])
    out = json.load(open("answers.json", encoding="utf-8"))
    added = 0
    for k, (ans, ev) in A.items():
        ids = pref.get(k, [])
        if len(ids) != 1:
            print("SKIP", k, ids)
            continue
        out[ids[0]] = {"answer": ans, "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in ev]}
        added += 1
    json.dump(out, open("answers.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("added", added, "total", len(out))


if __name__ == "__main__":
    merge()
