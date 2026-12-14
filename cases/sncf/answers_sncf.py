"""Answers for the six SNCF station, equipment and journey questions."""
import json

X1 = "SRC_ab3be2a176cc"
X2 = "SRC_6afa987dea8c"
STATIONS = "SRC_300616157ffd"
EQUIP = "SRC_5195dc68e716"
EMETA = "SRC_74b554b1291a"
HOURS = "SRC_fe5a1ab1b0b3"
STOP_TIMES = "SRC_d06cdc5bef2e"
CAL = "SRC_dd4d119167a0"

A = {}

A["11d58094-1c11-4694-b74e-08de597ed8b4"] = (
    "No. Matching on the station GUID shows that all 2,792 station GUIDs in the passenger-station CSV also appear in "
    "the newer XML, and no CSV station is missing from the XML, but the XML holds 2,800 StopPlaces, so 8 StopPlaces "
    "exist only on the XML side. The CSV is a subset of the XML rather than a complete one-to-one copy.",
    [(STATIONS, "passenger-stations.csv, column Id_Gare", "2,792 distinct station GUIDs"),
     (X1, "NeTEx edition 20261102, StopPlace identifiers", "2,800 StopPlaces carrying 2,800 distinct GUIDs"),
     (STATIONS, "passenger-stations.csv GUIDs matched against the XML StopPlace GUIDs",
      "2,792 shared, 0 only in the CSV and 8 only in the XML")])

A["15328645-571a-404d-8048-fc1eff92d17a"] = (
    "No. The XML does mark the lift ASC.PMR 1013 ASA5 as status active, but the supplied equipment-status CSV records "
    "the same equipment identifier, 003f7009-a023-452e-9eb2-5d8067b93abb, with an operating state of KO, meaning out of "
    "order. The frozen snapshot therefore does not support recommending it as a working lift.",
    [(X1, "NeTEx edition 20261102, LiftEquipment ASC.PMR 1013 ASA5",
      "id 003f7009-a023-452e-9eb2-5d8067b93abb with status active"),
     (EQUIP, "equipment-status.csv, row Id_equipement 003f7009-a023-452e-9eb2-5d8067b93abb",
      "the equipment name is ASC.PMR 1013 ASA5 and the operating state is KO"),
     (EMETA, "status-metadata.json, field list", "the operating state is a text attribute of the equipment export")])

A["1c02e517-afb6-4790-8cd9-56792cd47f0e"] = (
    "On a normal Saturday Massiac - Blesle is listed from 06:35 to 18:50, which is 735 minutes, while on a holiday "
    "Saturday it is listed from 10:40 to 21:55, which is 675 minutes. It closes later but opens much later, so the open "
    "period is 60 minutes shorter, not longer.",
    [(HOURS, "station-hours.csv, Gare 'Massiac - Blesle', Jour de la semaine 'Samedi', Horaire en jour normal",
      "06:35 to 18:50, a span of 735 minutes"),
     (HOURS, "same row, Horaire en jour férié", "10:40 to 21:55, a span of 675 minutes"),
     (HOURS, "difference of the two Saturday spans", "675 minus 735 is -60 minutes, so the holiday Saturday is shorter")])

A["1dc0217e-65ca-463e-8274-3f8a4417e15e"] = (
    "Between the two editions 7 equipment identifiers were added and 1 disappeared, so the net change is plus 6: the "
    "older edition holds 2,537 equipment records and the newer one 2,543. The net figure is not the number of "
    "installations, because it nets an addition against a removal instead of counting either.",
    [(X2, "NeTEx edition 20261018, place equipment records", "2,537 equipment identifiers, of which 1,637 are lifts"),
     (X1, "NeTEx edition 20261102, place equipment records", "2,543 equipment identifiers, of which 1,644 are lifts"),
     (X1, "Equipment identifier sets compared across the two editions",
      "7 identifiers appear only in the newer edition and 1 only in the older, giving a net change of plus 6")])

A["201d819f-40ab-4733-a725-23279afe68d2"] = (
    "No. Magenta's WheelchairAccess flag is true, but the XML's own station-level MobilityImpairedAccess is only "
    "partial, and the equipment states contradict the lift assumption: of Magenta's five lifts, three are recorded OK "
    "and two are recorded KO, including ASC.PMR 1013 ASA5. With two lifts out of service an end-to-end step-free route "
    "to each quay cannot be promised from these sources.",
    [(X1, "NeTEx edition 20261102, StopPlace Magenta AccessibilityAssessment",
      "WheelchairAccess true together with MobilityImpairedAccess partial"),
     (EQUIP, "equipment-status.csv, Magenta lift rows", "three lifts recorded OK and two recorded KO"),
     (X1, "NeTEx edition 20261102, Magenta LiftEquipment records", "five lifts, all carrying status active")])

A["f592d5ac-d144-4de5-be9b-f897f9b74948"] = (
    "The scheduled end-to-end journey is 4,140 seconds. The trip departs its first stop-sequence position at 23:42:00 "
    "and arrives at its last position at 24:51:00, and because GTFS expresses that arrival as 24:51 rather than 00:51, "
    "the arrival does fall on the following calendar date, 8 November 2026.",
    [(STOP_TIMES, "stop_times.txt, trip_id 02-BEG--74-T2-3076, stop_sequence 1", "departure_time 23:42:00"),
     (STOP_TIMES, "stop_times.txt, same trip, stop_sequence 27", "arrival_time 24:51:00, i.e. 89,460 seconds after the start of the service day"),
     (CAL, "calendar.txt, service_id T2_1", "runs on Saturdays from 20261106 to 20261112, so 7 November 2026 is a service day")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\sncf\answers_sncf.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_sncf.json")
