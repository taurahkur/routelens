"""Answers for the 24 DfT STATS19 Great Britain 2025 questions."""
import json

COL = "SRC_e2c1af58e0f2"   # collision 2025
VEH = "SRC_a1c476447c98"   # vehicle 2025
CAS = "SRC_65a39d9d2386"   # casualty 2025
GD = "SRC_f52a2b9b119f"    # data guide workbook
AN = "SRC_6ff2cf7300da"    # Analysis.md conventions
SEV = "SRC_c7df263a4ff2"   # severity adjustment guidance
HIST = "SRC_cd8e4f0d2a47"  # understanding historical road safety data
PUB = "SRC_4c615a5c9e17"   # publisher page
REV = "SRC_19af4c6b9290"   # historical revisions CSV

A = {}

A["12ab2471-7560-47ae-a8f6-0dd4976c9e2a"] = (
    "No, the routes cannot be ranked from these files. There is no bus route, service or line identifier anywhere: the "
    "vehicle table identifies a bus only through vehicle_type 11, 'Bus or coach (17 or more passenger seats)', and "
    "carries no route number. There is also no exposure denominator, since nothing in the snapshot records passenger "
    "journeys or bus mileage by route. A per-passenger-journey rate therefore needs two things that are absent: a "
    "route identifier joined onto the vehicle records, and route-level patronage counts. What can be said is only that "
    "1,343 Metropolitan Police collisions contain at least one bus or coach vehicle, which is an incident count and not "
    "a safety rate.",
    [(VEH, "vehicle table, columns of the vehicle record",
      "the fields are collision and vehicle keys, vehicle_type, manoeuvre, junction, driver attributes and similar; there is no route, service or line field"),
     (GD, "sheet 2024_code_list, vehicle_type code 11", "code 11 is 'Bus or coach (17 or more passenger seats)', with no route attribute"),
     (AN, "Analysis.md, paragraph on analysis conventions",
      "a casualty record, vehicle record and distinct collision are different units, and area means police-force coding, so no route-level denominator is supplied")])

A["19015b3f-d8b7-462e-b7c8-c78a8ce91cdb"] = (
    "The audit has merged two different fields. In collision 2025010606376 the zero belongs to the casualty, not to a "
    "driver: casualty 1 has age_of_casualty 0, which is a valid recorded age of an infant, in age band 1, and its role "
    "is passenger (casualty_class 2, casualty_type 11, a bus or coach occupant). Vehicle 1 is the bus or coach, and its "
    "driver is 60 years old, not zero. The only missing age in the collision belongs to the other vehicle, vehicle 2, a "
    "car whose driver age is -1, data missing or out of range. Nothing here is a zero-year-old driver and nothing needs "
    "changing.",
    [(CAS, "casualty 2025010606376, vehicle_reference 1, casualty_reference 1",
      "age_of_casualty 0, age_band_of_casualty 1, casualty_class 2 (passenger), casualty_type 11 (bus or coach occupant), severity 3 (slight)"),
     (VEH, "vehicle 2025010606376, vehicle_reference 1", "vehicle_type 11 (bus or coach) with age_of_driver 60"),
     (VEH, "vehicle 2025010606376, vehicle_reference 2", "vehicle_type 9 (car) with age_of_driver -1, i.e. missing or out of range"),
     (AN, "Analysis.md, paragraph on the child time-window screen",
      "age -1 is missing or out of range and is not an infant age, while age 0 is kept as a valid recorded age")])

A["20560b39-7aed-4bee-a217-b49e57ffb3a7"] = (
    "Thames Valley records 677 serious casualties, while summing the non-fatal casualty serious-adjustment "
    "probabilities gives 734.04. The adjusted total is therefore 57.04 higher than the recorded count. The adjusted "
    "number should be described as a model-based estimate of what the serious total would have been if every force had "
    "used an injury-based reporting system, not as a count of casualties; it is an estimate produced by the adjustment "
    "model and is subject to reporting-system uncertainty.",
    [(CAS, "casualty rows for police_force 43, field casualty_severity", "677 records carry casualty_severity 2 (serious)"),
     (CAS, "casualty rows for police_force 43, field casualty_adjusted_severity_serious",
      "the probabilities sum to 734.03976, which is 57.03976 above the recorded serious count"),
     (SEV, "Severity adjustment guidance, paragraph Using the adjustments",
      "the adjustment columns are summed to give the adjusted serious or slight totals for an aggregate"),
     (SEV, "Severity adjustment guidance, paragraph Uncertainty",
      "greater uncertainty applies to totals according to the proportion of casualties assessed under the non-injury based reporting system")])

A["23b0c7c2-3fd8-46a8-970e-af685f9921e2"] = (
    "No, severity adjustment lowers the Hampshire total. Hampshire records 949 serious casualties and the summed "
    "non-fatal serious-adjustment probabilities give 905.89, so the signed change is -43.11, a decrease rather than an "
    "increase. The direction differs from Thames Valley because Hampshire has the lower share of injury-based reporting, "
    "so its recorded severity is inflated relative to the injury-based standard.",
    [(CAS, "casualty rows for police_force 44, field casualty_severity", "949 records carry casualty_severity 2 (serious)"),
     (CAS, "casualty rows for police_force 44, field casualty_adjusted_severity_serious",
      "the probabilities sum to 905.89454, a signed change of -43.10546"),
     (SEV, "Severity adjustment guidance, paragraph Using the adjustments",
      "the Adjusted_Serious column is summed to produce the adjusted serious total for an aggregate")])

A["2b40448a-dccc-422d-bf6b-6f8a04e1318a"] = (
    "The 308 is the wider definition. Counting pedestrians in every Metropolitan Police collision that contains at "
    "least one bus or coach vehicle gives 308, whereas counting pedestrians whose own casualty record points at the bus "
    "or coach vehicle gives 286. The difference is 22 pedestrians, who were in a collision involving a bus but were "
    "linked to a different vehicle in the record.",
    [(CAS, "casualty rows with casualty_class 3 in collisions for police_force 1 that contain a vehicle_type 11 record",
      "308 pedestrian casualties in collisions involving a bus or coach"),
     (CAS, "casualty rows with casualty_class 3 whose collision_index and vehicle_reference match a vehicle_type 11 record, police_force 1",
      "286 pedestrian casualties linked to the bus or coach vehicle itself"),
     (AN, "Analysis.md, paragraph on analysis conventions",
      "casualties must be matched to their associated vehicles with collision_index and vehicle_reference together")])

A["371cf691-d5eb-4a90-b8fa-07efe34c4f3a"] = (
    "Among Metropolitan Police casualties linked to a bus or coach vehicle record there are 1,169 casualties in total, "
    "of which 829 are passengers, so passengers are 70.92 per cent of that linked group.",
    [(CAS, "casualties in police_force 1 collisions whose collision_index and vehicle_reference match a vehicle_type 11 record",
      "1,169 casualties in the linked group"),
     (CAS, "same group, field casualty_class", "829 records carry casualty_class 2 (passenger), i.e. 70.9153%"),
     (GD, "sheet 2024_code_list, casualty_class codes", "1 is Driver or rider, 2 is Passenger and 3 is Pedestrian")])

A["3bca02ef-98cd-49e4-bc6a-96234942dc84"] = (
    "Collision 199850A310813 is an event from 1998, not a 2022 collision. Its event year is 1998, with collision-ref "
    "50A310813 under police force 50, and the change itself took effect on 28 September 2022. Three fields were "
    "revised on that date: local_authority_district changed from 594 to 599, local_authority_ons_district changed from "
    "E07000023 to E06000053, and location_easting_osgr changed from 190800 to 90800. The 2022 date is the revision "
    "date, so the record must stay in the 1998 series.",
    [(REV, "historical revisions rows for accident_index 199850A310813",
      "three change rows, all with accident_year 1998, accident_ref_no 50A310813, police_force 50 and effective_date_of_change 28/09/2022"),
     (REV, "same rows, variable previously_published_value and replacement_value",
      "local_authority_district 594 to 599; local_authority_ons_district E07000023 to E06000053; location_easting_osgr 190800 to 90800"),
     (HIST, "Understanding historical road safety data, ONS codes paragraph",
      "geographic code fields were replaced over time and the ONS version is recommended from 1997 onwards, which is what this revision applies")])

A["4bbadf49-1d40-4132-b402-b7fabe7e0a80"] = (
    "There are 172 Metropolitan Police collisions dated Sunday with a recorded time from 00:00 up to but not "
    "including 02:00. They should not be moved into Saturday. The date field and the day_of_week code both place them "
    "on Sunday, and the conventions require the calendar date to be used rather than a relabelled Saturday-evening "
    "shift; moving them would silently change both the weekday and the date of every record involved.",
    [(COL, "collision rows for police_force 1 with day_of_week 1 and time >= 00:00 and < 02:00",
      "172 collisions"),
     (COL, "collision rows, fields date and day_of_week", "the two fields agree, so a 00:30 record sits on the Sunday date it is stored under"),
     (AN, "Analysis.md, paragraph on dates",
      "dates are interpreted day/month/year and Sunday-midnight questions use the calendar date, not a renamed Saturday-evening shift")])

A["52e3ea7a-fc8e-4731-94a8-b68248fc6257"] = (
    "On the casualty side, 190 Metropolitan Police casualty records carry the e-scooter flag, spread across 184 "
    "collisions. That should not equal the vehicle-record total because the two flags describe different things: the "
    "casualty flag marks a person who was using an e-scooter, whereas the vehicle flag marks an e-scooter vehicle "
    "record. An e-scooter collision can include casualties who were not on the e-scooter, and an e-scooter vehicle can "
    "appear with no casualty at all or with several, so the two counts measure different populations.",
    [(CAS, "casualty rows for police_force 1 with escooter_flag 1", "190 casualty records across 184 distinct collisions"),
     (GD, "sheet 2024_code_list, escooter_flag rows",
      "code 1 means 'Vehicle was an e-scooter' on the vehicle record and 'Casualty was using an e-scooter' on the casualty record, introduced in 2023 and 2025 respectively"),
     (AN, "Analysis.md, paragraph on analysis conventions",
      "a casualty record, a vehicle record and a distinct collision are different units and must not be conflated")])

A["5f4214ba-e320-470b-80e9-f53564d45ba3"] = (
    "West Midlands has 727 casualties aged under 16, counting recorded ages 0 to 15 inclusive. A further 125 casualties "
    "have age missing or out of range, coded -1, and 10 casualties have an age recorded as exactly 0. The ten zero "
    "ages are already inside the under-16 count as genuine infant ages, not treated as missing.",
    [(CAS, "casualty rows for police_force 20, field age_of_casualty",
      "727 records have age_of_casualty between 0 and 15 inclusive"),
     (CAS, "same rows, field age_of_casualty", "125 records carry -1 and 10 records carry 0"),
     (AN, "Analysis.md, paragraph on the child time-window screen",
      "recorded casualty age 0 to 15 inclusive is the screen, age -1 is missing or out of range and age 0 is kept as a valid recorded age")])

A["6bcde794-45f9-4050-8bb0-b3a950921e42"] = (
    "With all 6,061 West Midlands casualties as the denominator the under-16 share is 11.99 per cent. Restricted to the "
    "5,936 casualties with a known age it is 12.25 per cent. The gap exists because 125 casualties have age missing or "
    "out of range and cannot sit in either the numerator or a known-age denominator.",
    [(CAS, "casualty rows for police_force 20", "6,061 casualties in total, of which 727 are aged 0 to 15 and 125 have age -1"),
     (CAS, "same rows, share of under-16s", "727 of 6,061 is 11.9947%; 727 of 5,936 known ages is 12.2473%"),
     (AN, "Analysis.md, closing paragraph",
      "requested percentages and estimated totals should be given to two decimal places after calculation")])

A["8d0b8fd5-3660-413c-92f7-bf422c3d7907"] = (
    "The total to use is 792.04, the sum of the 734.04 adjusted serious estimate and the 58 recorded fatalities. The "
    "zeros do not mean there were no fatalities. Fatal casualties are deliberately excluded from the adjustment look-up "
    "because they have no adjustment probability, so every one of the 58 fatal Thames Valley casualties carries a zero "
    "serious-adjustment value as a not-applicable placeholder; fatalities must be counted separately from "
    "casualty_severity 1, which is exactly what has been done.",
    [(CAS, "casualty rows for police_force 43, field casualty_adjusted_severity_serious",
      "the non-fatal probabilities sum to 734.03976 and all 58 fatal rows carry a zero value"),
     (CAS, "same rows, field casualty_severity", "58 records carry casualty_severity 1 (fatal)"),
     (SEV, "Severity adjustment guidance, opening paragraph",
      "fatal casualties and collisions are excluded as they are not given an adjustment probability"),
     (AN, "Analysis.md, paragraph on adjusted serious totals",
      "for adjusted serious plus fatalities, add the separately counted fatal casualties")])

A["8da04745-8126-44dc-9f65-b1ffbe501415"] = (
    "The file holds 52 Metropolitan Police collisions dated 30 March 2025. The recorded times cannot all be converted "
    "to UTC by subtracting one hour. Nothing in the supplied files documents the timezone or the timestamp policy of "
    "the HH:MM field, and a blanket -1 hour would also be wrong for the rest of the year outside British Summer Time; "
    "on the clock-change date itself the offset is only uniform on one side of the transition. A timezone policy has to "
    "be established and stated before any UTC conversion is attempted.",
    [(COL, "collision rows for police_force 1 with date 30/03/2025", "52 collisions on that date"),
     (AN, "Analysis.md, paragraph on dates",
      "do not invent UTC offsets or undocumented timestamp-transition rules from HH:MM fields alone, and a timezone policy must be established before any UTC conversion"),
     (COL, "collision table, field time", "the field is a bare HH:MM clock value with no timezone indicator")])

A["95e3380b-89e4-4558-ba91-095524bb6688"] = (
    "Dates in this snapshot are day/month/year, so 03/04/2025 is 3 April 2025 and 04/03/2025 is 4 March 2025. The "
    "Metropolitan Police area records 64 collisions on 3 April 2025 and 65 collisions on 4 March 2025.",
    [(AN, "Analysis.md, paragraph on dates", "dates are interpreted day/month/year"),
     (COL, "collision rows for police_force 1 with date 03/04/2025", "64 collisions on 3 April 2025"),
     (COL, "collision rows for police_force 1 with date 04/03/2025", "65 collisions on 4 March 2025")])

A["9b9f36d6-51bc-4a56-bc64-d3510a82df7f"] = (
    "The historical revisions file contains 824 change rows covering 127 distinct collision identifiers. Neither "
    "number should be added to the 2025 collision total. The rows are corrections to already-published historical "
    "records, so they describe edits to existing collisions rather than newly reported collisions, and counting them "
    "as new would double-count records and mix years that predate 2025.",
    [(REV, "historical revisions CSV, all rows", "824 change rows"),
     (REV, "same file, column accident_index", "127 distinct collision identifiers"),
     (REV, "same file, column accident_year and effective_date_of_change",
      "the rows revise collisions from earlier years, applied on effective dates such as 28/09/2022"),
     (HIST, "Understanding historical road safety data, opening paragraphs",
      "the specification is periodically reviewed and data from differing specifications is homogenised, so revisions describe corrections to past records")])

A["a3497c6c-d9e2-42d2-a73f-3c5585b6da8b"] = (
    "Injury-based reporting covers 41.78 per cent of Thames Valley casualty records, 1,548 of 3,705, and 37.92 per cent "
    "of Hampshire records, 1,632 of 4,304. Hampshire therefore carries the greater reporting-system uncertainty of the "
    "two adjusted estimates, because a larger share of its casualties was assessed under the non-injury based system.",
    [(CAS, "casualty rows for police_force 43, field casualty_injury_based",
      "1,548 of 3,705 casualty records are injury based, i.e. 41.7814%"),
     (CAS, "casualty rows for police_force 44, field casualty_injury_based",
      "1,632 of 4,304 casualty records are injury based, i.e. 37.9182%"),
     (SEV, "Severity adjustment guidance, paragraph Uncertainty",
      "greater uncertainty applies to totals according to the proportion of casualties assessed using the non-injury based reporting system, so a smaller IBRS share is less reliable")])

A["adf804e8-7dd4-420c-9853-c4e2e5cda127"] = (
    "There are two cautions. First, vehicle_type 9 did not always exist: 9 is the current Car category introduced in "
    "the 2005 specification, and before that cars were coded 109, so a filter on 9 alone silently drops all pre-2005 car "
    "records. Second, a six-figure grid coordinate is not automatically accurate to one metre: the 2005 specification "
    "recorded coordinates to five figures, giving a recordable accuracy of 10 m, and for conformity a trailing zero was "
    "added to both easting and northing to make them six figures. The sixth digit is padding in those records, and those "
    "locations would plot along grid lines rather than on the road.",
    [(HIST, "Understanding historical road safety data, paragraph on specifications",
      "the current vehicle_type category for cars is 9, introduced in the 2005 specification, and prior to that code 109 was used"),
     (HIST, "same document, paragraph on coordinate accuracy",
      "the 2005 specification recorded coordinates to 5 figures with 10 m accuracy, and a trailing zero was added to both easting and northing to conform with 6 figure coordinates"),
     (GD, "sheet 2024_code_list, vehicle_type codes 9 and 109",
      "code 9 is Car introduced in the 2005 specification and code 109 is Car (including private hire cars) (1979-2004), discontinued in the 2005 specification")])

A["ae16906e-b1f8-4666-8db5-820c2b9da738"] = (
    "In the defined weekday screen there are 225 West Midlands under-16 casualties, and they involve 208 separate "
    "collisions. The screen is recorded casualty age 0 to 15 inclusive, Monday to Friday, with 08:00 up to but not "
    "including 09:00 or 15:00 up to but not including 16:00, using the collision date and clock time.",
    [(CAS, "casualty rows for police_force 20 with age_of_casualty 0 to 15 joined to their collision date and time",
      "225 casualties fall inside the Monday to Friday 08:00-09:00 and 15:00-16:00 windows"),
     (CAS, "same selection, distinct collision_index", "those 225 casualties belong to 208 distinct collisions"),
     (AN, "Analysis.md, paragraph on the child time-window screen",
      "the screen is age 0 to 15 inclusive, Monday to Friday, 08:00 inclusive to 09:00 exclusive or 15:00 inclusive to 16:00 exclusive, using collision date and clock time")])

A["ae2da702-68ba-4da6-a42c-fa7bdf21b447"] = (
    "There are 247 Metropolitan Police vehicle records explicitly flagged as e-scooters, and they belong to 246 "
    "collisions, because one of those collisions contains two flagged e-scooter vehicle records.",
    [(VEH, "vehicle rows for police_force 1 with escooter_flag 1", "247 vehicle records"),
     (VEH, "same selection, distinct collision_index", "246 distinct collisions, so one collision carries two flagged vehicles"),
     (GD, "sheet 2024_code_list, escooter_flag rows", "code 1 on the vehicle record means 'Vehicle was an e-scooter'")])

A["ae4f7601-aa23-42c6-b6d2-0aa0d3c58504"] = (
    "Filtering all Great Britain casualties to casualty_type 23 selects 481 rows, spanning 453 collisions. The "
    "supplied codebook does not justify calling that an e-scooter total. In this workbook code 23 carries two different "
    "meanings: it is 'Electric motorcycle rider or passenger' in the 2011 specification and 'Personal Powered "
    "Transporter' in the 2024 specification, and specification-dependent entries must not be collapsed into one label. "
    "The explicit e-scooter signal is the separate escooter_flag field instead.",
    [(CAS, "casualty table, field casualty_type equal to 23", "481 casualty rows across 453 distinct collisions"),
     (GD, "sheet 2024_code_list, casualty_type code 23",
      "code 23 appears twice: 'Electric motorcycle rider or passenger' introduced in the 2011 specification and 'Personal Powered Transporter' introduced in the 2024 specification"),
     (GD, "sheet 2024_code_list, escooter_flag rows",
      "the dedicated flag states 'Casualty was using an e-scooter', which is the field that supports an e-scooter label"),
     (AN, "Analysis.md, paragraph on analysis conventions",
      "interpret codes from the actual workbook and do not silently collapse specification-dependent dictionary entries")])

A["b31d5ecd-0b4d-415b-8944-357f660cc6b3"] = (
    "Of the 225 under-16 weekday-window casualties, 155 were pedestrians, which is 68.89 per cent. It is not accurate "
    "to describe them all as walking to or from school. The screen is a clock-and-calendar scenario, not a "
    "school-journey or term-time population: it does not record trip purpose, whether the day was a school day, or the "
    "direction of travel, and the remaining 70 casualties were not pedestrians at all.",
    [(CAS, "under-16 weekday-window selection for police_force 20, field casualty_class",
      "155 of the 225 casualties carry casualty_class 3 (pedestrian), i.e. 68.8889%"),
     (CAS, "same selection, all casualty_class values", "the other 70 casualties are not pedestrians"),
     (AN, "Analysis.md, paragraph on the child time-window screen",
      "the window screen is an explicit analytical scenario and is not a verified school-journey or term-time population")])

A["c8c2bd93-289e-4b8e-a207-670343edb75c"] = (
    "No. The snapshot covers Great Britain, so Northern Ireland is out of scope, and it records only personal-injury "
    "collisions on public roads that were reported to the police, so damage-only crashes are excluded as well. An "
    "accurate description is: 101,525 personal-injury road collisions reported to the police in Great Britain during "
    "2025, recorded through the STATS19 collision reporting system. It is not a count of all road incidents.",
    [(PUB, "Publisher page, section About this data",
      "the files provide data for road collisions in Great Britain, and the statistics relate only to personal injury collisions on public roads that are reported to the police, recorded using the STATS19 collision reporting system"),
     (COL, "collision table, distinct collision_index", "101,525 distinct collisions covering 1 January to 31 December 2025"),
     (HIST, "Understanding historical road safety data, opening paragraph",
      "the data are collected by each police force independently under the STATS19 specification")])

A["e6b6f2b8-ab2e-44e1-b565-65613353a331"] = (
    "The day_of_week code agrees with the calendar date in every record: all 101,525 Great Britain collisions were "
    "checked by deriving the weekday from the stored day/month/year date and comparing it with the code, and none "
    "disagrees. The weekday filter can therefore be used as supplied.",
    [(COL, "collision table, fields date and day_of_week, all 101,525 rows",
      "0 disagreements between the derived weekday and the stored day_of_week code"),
     (GD, "sheet 2024_code_list, day_of_week codes",
      "1 is Sunday through 7 is Saturday, which is the mapping used for the comparison"),
     (AN, "Analysis.md, paragraph on dates", "dates are interpreted day/month/year")])

A["e8578025-244a-4532-ab70-0562fbc76905"] = (
    "In the Metropolitan Police area, 1,343 collisions involve a bus or coach, and those collisions contain 1,361 "
    "bus or coach vehicle records. The two numbers differ because 18 collisions involve more than one bus or coach "
    "vehicle, so incident count and vehicle count are not interchangeable.",
    [(COL, "collision rows for police_force 1", "1,343 collisions contain at least one bus or coach vehicle"),
     (VEH, "vehicle rows with vehicle_type 11 in those collisions", "1,361 bus or coach vehicle records"),
     (GD, "sheet 2024_code_list, vehicle_type code 11", "code 11 is 'Bus or coach (17 or more passenger seats)'")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(ev) >= 1, k
        assert all(len(e) == 3 and e[0].startswith("SRC_") for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\dft\answers_dft.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_dft.json")
