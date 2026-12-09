"""Answers for the 31 Melbourne GTFS questions."""
import json, csv

A = "SRC_179f38e05b94"
TR = "SRC_26d049dc8687"
PW = "SRC_4777e72e4288"
LV = "SRC_5c706a161653"
TFR = "SRC_98d8b66003b6"
ST = "SRC_9d999a4195e2"
CD = "SRC_a499bf6a5ce6"
RG = "SRC_acc30d17ad8d"
STM = "SRC_d06cdc5bef2e"
SH = "SRC_d7a61e0acc5f"
CAL = "SRC_dd4d119167a0"
RT = "SRC_e461db035eba"
ANS = {}

ANS["235dcbfa"] = ("The leg that disproves it is the final one: from the lift node vic:rail:BON_LI2 to platform stop 11229 the source records pathway "
    "vic:rail:BON_LI2_11229_elevator_1 with pathway_mode 5, i.e. an elevator, and a traversal_time of 60 seconds. So the return is 36 seconds of walkway to bridge BR1, "
    "66 seconds of walkway from BR1 to LI2, and then 60 seconds in the lift, 162 seconds in total.",
    [(PW, "pathways.txt, pathway_id = vic:rail:BON_LI2_11229_elevator_1", "pathway_mode 5 (lift) with traversal_time 60"),
     (PW, "pathways.txt, pathway_id = vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1", "walkway mode 1, traversal_time 66"),
     (PW, "pathways.txt, pathway_id = vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1", "walkway mode 1, traversal_time 36")])

ANS["b2a95fd3"] = ("Exactly one source link would be removed: of the 3,847 pathway records, only one has a traversal_time of 0 and none has a blank value. Under the study rule that link must be kept, "
    "because the model uses the native traversal seconds including 0, and dropping it would delete a real connection. A recorded 0 does not prove physically instantaneous travel - it only says "
    "the timetable publisher assigns no traversal time to that link, so it is an unspecified or rounded value rather than proof of zero-duration movement.",
    [(PW, "pathways.txt, column traversal_time, all 3847 rows", "exactly 1 row has traversal_time 0 and 0 rows have a blank value"),
     (RG, "ReadingGuide.txt, study assumptions sentence", "the model uses native traversal seconds, including 0, and empty numeric fields are not zero")])

ANS["e0f35594"] = ("The correct modelled return from the Station St entrance to platform 2 is 162 seconds. Making every pathway bidirectional shortens it to 36 seconds, because the direct one-way "
    "walkway from stop 11229 to vic:rail:BON_EN3 becomes usable in the return direction. The developer therefore understates the return by 126 seconds.",
    [(PW, "pathways.txt, all Bonbeach records", "return path is 36 + 66 + 60 = 162 s directed; forcing bidirectionality gives the direct walkway of 36 s"),
     (PW, "pathways.txt, pathway_id = 11229_vic:rail:BON_EN3_walkway_0", "the direct walkway is recorded one-way, so it is not available on the return")])

ANS["f0432119"] = ("No, the two directions are not the same. Going out from platform 2 to the Station St entrance takes a minimum of 36 seconds over the single direct walkway, "
    "but coming back from the Station St entrance to platform 2 takes a minimum of 162 seconds because the route is forced over bridge BR1 (36 s walkway), from BR1 to lift LI2 (66 s walkway) "
    "and then down the lift (60 s).",
    [(PW, "pathways.txt, pathway_id = 11229_vic:rail:BON_EN3_walkway_0", "one-way walkway with traversal_time 36 gives the 36 s outbound minimum"),
     (PW, "pathways.txt, Bonbeach bridge and lift records", "return uses 36 + 66 + 60 = 162 s; no shorter directed path exists")])

ANS["5affc88c"] = ("No. La Trobe St entrance vic:rail:FGS_EN2 is declared wheelchair_boarding 1, but the supplied graph offers no stair-free route from it to platform 1 stop 10920: under the "
    "modes 1, 5, 6 and 7 model that entrance cannot reach the platform at all. What we can conclude is that the declared flag and the modelled network disagree for this entrance - "
    "the flag is a station attribute, not a proof of a step-free path, and the pathway data for this entrance only contains stairs.",
    [(ST, "stops.txt, stop_id vic:rail:FGS_EN2", "wheelchair_boarding 1 for the La Trobe St entrance"),
     (PW, "pathways.txt, records touching vic:rail:FGS_EN2", "the only route to platform 1 uses pathway_mode 2 stairs (102 s unrestricted) and there is no mode 1/5/6/7 alternative")])

ANS["9609bdcb"] = ("Removing all lift links as well leaves no route at all: under modes 1, 6 and 7 neither the Williams St entrance nor the La Trobe St entrance can reach platform 1, "
    "because both step-free paths depend on mode 5 lift links. That result alone cannot establish that the real station is closed - it only shows that the reduced model contains no "
    "permitted links from the entrances to the platform, which is an artefact of removing the lifts rather than evidence about the physical station.",
    [(PW, "pathways.txt, records touching vic:rail:FGS_LII", "the step-free path uses elevator links vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1 and vic:rail:FGS_CN1_10920_elevator_1, both mode 5"),
     (RG, "ReadingGuide.txt, study assumptions sentence", "the model without stairs excludes all mode 5 links when lifts are removed, and model routes are not physical-accessibility guarantees")])

ANS["b97306eb"] = ("With the no-stairs model the Williams St entrance to platform 1 takes 330 seconds, and adding the 30-second boarding buffer gives a total budget of 360 seconds, i.e. 6 minutes. "
    "For an 08:57:30 departure the latest start at the Williams St entrance is therefore 08:51:30.",
    [(PW, "pathways.txt, shortest step-free path vic:rail:FGS_EN1 to 10920", "walkway 26168, walkway to FGS_LII, lift to FGS_DP1, fare gate to FGS_CN1, lift to 10920, total 330 s"),
     (PW, "pathways.txt, the five links on that path", "traversal times sum to 330 s, plus a 30 s boarding buffer gives 360 s before 08:57:30, so 08:51:30")])

ANS["efe36c44"] = ("From the Williams St entrance vic:rail:FGS_EN1 to platform 1 stop 10920 the unrestricted minimum is 90 seconds, using an escalator (mode 4) to decision point FGS_DP1, "
    "a fare gate (mode 6) to the concourse and then stairs (mode 2) to the platform. Under the model without stairs the minimum rises to 330 seconds, "
    "via a 26168 walkway to the lift node, the lift to FGS_DP1, the fare gate and a second lift to the platform.",
    [(PW, "pathways.txt, shortest unrestricted path vic:rail:FGS_EN1 to 10920", "escalator, fare gate, stairs totalling 90 s"),
     (PW, "pathways.txt, shortest step-free path vic:rail:FGS_EN1 to 10920", "two walkways, two lifts and one fare gate totalling 330 s")])

ANS["0e42ae13"] = ("The absolute difference between level index 0 and level index -3 is 3. It cannot be described as a three-metre drop: levels.txt only supplies an ordered level_index, "
    "and the reading guide states that level indices order levels and do not measure height, so no vertical distance can be derived from them.",
    [(LV, "levels.txt, rows Level 0 and Level -3", "level_index 0 and level_index -3, the only numeric content of the file"),
     (ST, "stops.txt, stop_id vic:rail:FGS_EN1 and stop_id 10920, column level_id", "the entrance is on Level 0 and platform 1 on Level -3, a difference of 3 index steps"),
     (RG, "ReadingGuide.txt, reading conventions sentence on levels", "level indices order levels and do not measure height")])

ANS["983581ce"] = ("Platform 9 does not exist at Flagstaff: its only platform records are 10920, 10921, 12195 and 12196, i.e. platforms 1 to 4, plus a rail replacement bus stop 26168. "
    "Platform code 9 does occur at three other stations, and at Flinders Street (stop 12204) the closest entrance in a straight line is Swanston St vic:rail:FSS_sEN3 at 79.85 metres, "
    "with Degraves St vic:rail:FSS_dEN1 second at 89.05 metres.",
    [(ST, "stops.txt, rows with parent_station vic:rail:FGS and column platform_code", "Flagstaff has platform codes 1, 2, 3, 4 and a replacement bus stop, and no platform 9"),
     (ST, "stops.txt, rows with platform_code 9", "only stops 12204 (Flinders Street), 12261 (Richmond) and 22188 (Southern Cross) carry platform code 9"),
     (ST, "stops.txt, rows parent_station vic:rail:FSS with location_type 2, compared with stop 12204 coordinates", "WGS84 distances 79.85 m to vic:rail:FSS_sEN3 and 89.05 m to vic:rail:FSS_dEN1")])

ANS["a7b050e8"] = ("Again, Flagstaff has no platform 9, so for that station there is nothing to route to. At Flinders Street, where platform 9 is stop 12204, the fastest modelled route without stairs "
    "does not come from the geometrically nearest entrance: it starts at the other Swanston St entrance vic:rail:FSS_sEN2 and takes 204 seconds, whereas the nearest entrance "
    "vic:rail:FSS_sEN3 takes 210 seconds on the same mode 1/5/6/7 model. The unrestricted model would give 114 seconds from sEN3 against 150 seconds from sEN2, so the ranking also depends on the mode set.",
    [(ST, "stops.txt, stop_id 12204", "Flinders Street platform 9 record"),
     (PW, "pathways.txt, step-free and unrestricted shortest paths from each Flinders Street entrance to stop 12204", "sEN2 204 s step-free versus sEN3 210 s; unrestricted sEN3 114 s and sEN2 150 s")])

ANS["cdfaa432"] = ("Within 100 metres of Flagstaff platform 1 there are 13 location records in total. Five of them are stop/platform-coded with location_type blank or 0: stops 10920, 10921, 12195, 12196 and the "
    "replacement bus stop 26168. Collapsing those five by parent_station leaves a single station key, vic:rail:FGS, because all five have Flagstaff as their parent. "
    "The other records within the radius are the station record itself, four generic nodes and three entrances.",
    [(ST, "stops.txt, all rows, WGS84 distance from stop 10920", "13 records within 100 m: 5 with location_type blank/0, 4 with type 3, 3 with type 2 and 1 with type 1"),
     (ST, "stops.txt, column parent_station for stops 10920, 10921, 12195, 12196 and 26168", "all five name vic:rail:FGS as parent, giving 1 distinct station key")])

ANS["1ed6a738"] = ("On 4 November 2026 exactly 4 active trips have bikes_allowed 2, i.e. bicycles prohibited. The whole trip table contains 134 records with bikes_allowed 2, but using that count would mix "
    "trips from every service pattern in the snapshot, including services that do not run on 4 November; only trips whose service is active that date may be counted. "
    "2,746 trips are active on 4 November out of 36,042 trip records.",
    [(TR, "trips.txt, columns service_id and bikes_allowed", "4 trips with bikes_allowed 2 among the 2746 trips whose service is active on 2026-11-04; 134 such trips in the whole table"),
     (CAL, "calendar.txt, weekday flags and date windows", "the only services covering 2026-11-04 with a Wednesday flag are T5, T5+WD04_1 and T5+WD07")])

ANS["9d7d21f4"] = ("After applying the calendar exceptions, 1,992 trip IDs are active on Boxing Day 2026. Ignoring the calendar_dates exceptions and relying only on the ordinary weekday flags would give 3,984, "
    "exactly twice as many, because the flagged Saturday services T2_2 and T3_2 (among others) are removed by an exception_type 2 row for 26 December.",
    [(CD, "calendar_dates.txt, row service_id T6_2 date 20261226 exception_type 2 and the other 20261226 rows", "26 December 2026 exceptions remove the ordinary Saturday services"),
     (CAL, "calendar.txt, saturday flags and end_date", "the base Saturday services would otherwise count 3984 trips on that date")])

ANS["aa6b4cf0"] = ("The latest end_date in calendar.txt is 20261231, which is 31 December 2026. That does not mean every route runs on every date up to then: each service row also carries its own weekday flags "
    "and its own start_date, services are split into dated variants such as T2, T2_1 and T2_2, and calendar_dates removes further dates, so the snapshot defines a date-dependent set of services rather than "
    "a continuous all-route timetable.",
    [(CAL, "calendar.txt, column end_date", "the maximum end_date is 20261231"),
     (CAL, "calendar.txt, weekday flag columns and start_date", "each service is active only on flagged weekdays inside its own start_date to end_date window"),
     (CD, "calendar_dates.txt, all rows", "exception_type 2 rows remove services on specific dates such as 20261225 and 20261226")])

ANS["cee8c4bd"] = ("28 December 2026 removes T5_2 by an exception_type 2 row, so the only service that remains is UY, which gives 1,992 trips. Taking 28 December as an ordinary Monday would have counted the "
    "flagged Monday services as well, T5_2 among them.",
    [(CD, "calendar_dates.txt, row service_id T5_2 date 20261228 exception_type 2", "T5_2 is removed on 2026-12-28"),
     (CAL, "calendar.txt, rows with a monday flag covering 20261228", "the flagged services on that date are T5_2 and UY"),
     (TR, "trips.txt, column service_id", "the 1992 trips belong to service UY after the exception is applied")])

ANS["3f802599"] = ("Neither: there is no Blackburn lift record in this snapshot to label. The Blackburn entries in stops.txt are the station record vic:rail:BBN, three platform records 12226, 12227 and 12228, "
    "and the rail replacement bus stop 26121, and none of them is a lift. All of those records already carry wheelchair_boarding 1, and the parent record vic:rail:BBN also says 1, "
    "so even a child with a blank value should be resolved from that parent rather than assumed inaccessible.",
    [(ST, "stops.txt, rows with stop_id or parent_station beginning vic:rail:BBN", "station, three platforms and a replacement bus stop only; no lift record"),
     (ST, "stops.txt, stop_id vic:rail:BBN", "the parent station record carries wheelchair_boarding 1"),
     (RG, "ReadingGuide.txt, reading conventions sentence on inheritance", "a child blank flag inherits its parent where specified; 2 means no wheelchair boarding")])

ANS["6b837e1a"] = ("No. The station-level flag 0 does not settle access for the stops underneath it. Heyington's two rail platforms 12263 and 12264 both carry wheelchair_boarding 2, which means no wheelchair "
    "boarding at those platforms, while the rail replacement bus stop 26194 carries 1 and the Heyington Place entrance vic:rail:HEY_EN1 carries 2. The child values therefore give different answers "
    "from the parent and must be reported per stop.",
    [(ST, "stops.txt, stop_id vic:rail:HEY", "station record wheelchair_boarding 0"),
     (ST, "stops.txt, stop_id 12263, 12264, 26194 and vic:rail:HEY_EN1", "platforms 12263 and 12264 report 2, the replacement bus stop 26194 reports 1 and the entrance reports 2")])

ANS["ac12f62b"] = ("No. agency.txt gives only agency_fare_url, which is a web link to the tickets and myki page, not a fare amount or a pricing table, and the snapshot contains no fare_attributes.txt or fare_rules.txt. "
    "So no ticket price can be computed from these files; a URL is a pointer to external information, not a price.",
    [(A, "agency.txt, column agency_fare_url", "the field holds an https URL to transport.vic.gov.au/tickets-and-myki, not a numeric fare"),
     (RG, "ReadingGuide.txt, source and conventions paragraphs", "the snapshot is the GTFS schedule extract only, with no fare tables")])

ANS["ffb8fe3f"] = ("No. This is a static schedule snapshot: it records planned stop times and a static inventory of pathway links with nominal traversal seconds. It contains no real-time vehicle positions, no delay or "
    "cancellation feed and no lift status feed, so it cannot confirm that a train arrives at its scheduled time or that the lifts are working when the journey happens.",
    [(RG, "ReadingGuide.txt, study assumptions final sentence", "model routes are not physical-accessibility or real-time guarantees"),
     (PW, "pathways.txt, header row", "the file records pathway_mode and traversal_time only, with no status or availability field")])

ANS["65c108a6"] = ("The destination row is 27:49 on service day Saturday 7 November 2026, which is 03:49 on 8 November in the agency time zone Australia/Melbourne. Melbourne is on AEDT, UTC+11, in November, "
    "so the UTC instant is 2026-11-07 16:49:00 UTC.",
    [(STM, "stop_times.txt, trip_id 02-BEG--74-T2-3084, last row, arrival_time", "27:49:00 at stop 11214"),
     (A, "agency.txt, column agency_timezone", "Australia/Melbourne, which is UTC+11 during November daylight saving")])

ANS["ace4ca34"] = ("A time of 27:49 is an extended-hour timestamp on the service day, so it means 27 hours 49 minutes after the start of Saturday 7 November 2026. That is 03:49 in the local clock on "
    "Sunday 8 November 2026, Australia/Melbourne time.",
    [(STM, "stop_times.txt, trip_id 02-BEG--74-T2-3084, last row, arrival_time", "27:49:00"),
     (RG, "ReadingGuide.txt, reading conventions sentence on hours", "hours beyond 24 extend the same service day"),
     (A, "agency.txt, column agency_timezone", "Australia/Melbourne")])

ANS["eda74293"] = ("They should check the Saturday 7 November 2026 service day, not Sunday. The arrival belongs to the trip that started on 7 November and only runs past midnight as an extended hour "
    "(27:49), so the relevant calendar row is the Saturday one. The trip's service_id is T2_1, and yes, T2_1 is active on 2026-11-07 and not active on 2026-11-08.",
    [(TR, "trips.txt, trip_id 02-BEG--74-T2-3084, column service_id", "service_id T2_1"),
     (CAL, "calendar.txt, row service_id T2_1", "saturday flag 1, start_date 20261106, end_date 20261112, so active on 2026-11-07"),
     (RG, "ReadingGuide.txt, reading conventions sentence on hours", "hours beyond 24 extend the same service day")])

ANS["1af4836b"] = ("stops.txt holds 2,868 records: 778 stop/platform rows with location_type blank or 0, 226 stations with location_type 1, 746 entrances with location_type 2 and 1,118 generic nodes with "
    "location_type 3. Only the 778 stop/platform rows are boarding locations, and even those include rail replacement bus stops and multiple platform records per station, which is why the file row count "
    "cannot be read as a count of boarding platforms.",
    [(ST, "stops.txt, column location_type, all 2868 rows", "778 blank/0, 226 type 1, 746 type 2 and 1118 type 3"),
     (RG, "ReadingGuide.txt, reading conventions sentence on location types", "location types 0/blank, 1, 2 and 3 mean stop/platform, station, entrance and generic node")])

ANS["4e70ec57"] = ("The feed is published by Transport Victoria, and its stop times are in the Australia/Melbourne time zone.",
    [(A, "agency.txt, columns agency_name and agency_timezone", "agency_name Transport Victoria and agency_timezone Australia/Melbourne")])

ANS["b6d99ebd"] = ("shapes.txt contains 1,037,143 coordinate records spread over 1,700 distinct shape IDs. Those records are not additional station locations: they are points along vehicle alignments, "
    "and every one of the 2,868 authoritative location records lives in stops.txt.",
    [(SH, "shapes.txt, columns shape_id, shape_pt_lat and shape_pt_lon", "1,037,143 coordinate rows over 1,700 distinct shape_id values"),
     (RG, "ReadingGuide.txt, reading conventions sentence on shapes", "shape points describe vehicle alignments"),
     (ST, "stops.txt, all rows", "2,868 location records, the only records that describe stations, platforms, entrances and nodes")])

ANS["bfeed801"] = ("The trip table holds 36,042 trip IDs, one record each, and 2,746 of them are active on 4 November 2026. The full-file count cannot stand in for that day, because the table covers every service "
    "pattern in the snapshot, including Saturday, Sunday, school and exception services that do not run on a Wednesday.",
    [(TR, "trips.txt, column trip_id", "36,042 distinct trip_id values"),
     (CAL, "calendar.txt and calendar_dates.txt", "applying the 2026-11-04 weekday flags and exceptions selects the services T5, T5+WD04_1 and T5+WD07, giving 2,746 active trips")])

ANS["01f0de00"] = ("No, bicycles are not allowed on the selected replacement trip: 02-WER-R-73-T5_WD07-BW0001 has bikes_allowed 2, which prohibits bicycles, while its wheelchair_accessible flag is 1, "
    "meaning the vehicle is wheelchair accessible.",
    [(TR, "trips.txt, trip_id 02-WER-R-73-T5_WD07-BW0001, columns bikes_allowed and wheelchair_accessible", "bikes_allowed 2 and wheelchair_accessible 1"),
     (RG, "ReadingGuide.txt, reading conventions sentence on flags", "trip bike flag 2 prohibits bikes; wheelchair vehicle flag 1 indicates accommodation")])

ANS["1d545a2a"] = ("Yes. transfers.txt contains an explicit trip-specific record from 02-ALM--73-T5-2212 to 02-BEG--73-T5-3613 at stop 11214 with transfer_type 4, which is the in-seat continuation type, so the feed "
    "does allow the rider to remain on board. The incoming trip arrives at Flinders Street at 15:40 and the onward trip departs at 15:44, so the scheduled separation is 4 minutes, i.e. 240 seconds.",
    [(TFR, "transfers.txt, row from_trip_id 02-ALM--73-T5-2212 to_trip_id 02-BEG--73-T5-3613", "transfer_type 4 at from_stop_id and to_stop_id 11214"),
     (STM, "stop_times.txt, trip_id 02-ALM--73-T5-2212 at stop 11214 and trip_id 02-BEG--73-T5-3613 at stop 11214", "arrival 15:40:00 and departure 15:44:00, 240 seconds apart"),
     (RG, "ReadingGuide.txt, reading conventions sentence on transfers", "a trip-specific type 4 transfer permits an in-seat continuation")])

ANS["cba0c12d"] = ("No. The empty min_transfer_time is an unpopulated field, not a declared zero: the reading guide states that empty numeric fields are not zero, so nothing is asserted about walking time. "
    "All 988 transfer records at Flinders Street stop 11214 have an empty min_transfer_time, and all 14,302 transfer records in the file are transfer_type 4, the in-seat continuation type, "
    "which describes staying on the same vehicle rather than a walking connection.",
    [(TFR, "transfers.txt, all rows with from_stop_id or to_stop_id 11214", "988 records, all with an empty min_transfer_time"),
     (TFR, "transfers.txt, column transfer_type, all 14302 rows", "every record has transfer_type 4"),
     (RG, "ReadingGuide.txt, reading conventions sentence on empty fields", "empty numeric fields are not zero")])

ANS["d223b33d"] = ("No. Every route record in the snapshot has route_type 400, all 34 of them, and that includes the 17 records whose route_short_name is 'Replacement Bus'. So a route_type=400 filter removes none of them: "
    "all 17 replacement-bus route records slip through, and the replacement services must be excluded by route_short_name or route_id instead.",
    [(RT, "routes.txt, column route_type, all 34 rows", "every row has route_type 400"),
     (RT, "routes.txt, column route_short_name", "17 rows are labelled Replacement Bus, all with route_type 400")])

def merge():
    src = list(csv.DictReader(open("Test.csv", encoding="utf-8")))
    pref = {}
    for r in src:
        pref.setdefault(r["ID"][:8], []).append(r["ID"])
    out = json.load(open("answers.json", encoding="utf-8"))
    added = 0
    for k, (ans, ev) in ANS.items():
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
