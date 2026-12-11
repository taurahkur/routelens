"""Answers for the 9 supplied-paper analysis clusters (36 questions)."""
import json, csv

BUR = "SRC_4007ccef1d66"
KEN = "SRC_4a8d9f329087"
ACC = "SRC_f2859e17ab7b"
A = {}

# ---------------- Kenya: SDG comparison / limits ----------------
A["5c65005b"] = ("No. The Kenya study models gridded travel time from each 100 m cell to the nearest urban centre across seven mode scenarios; it contains no street network, pavement, kerb, crossing or "
    "step-free information, and no left/right side-of-street dimension. It can say how long a journey is modelled to take, not whether either side of a street offers a safe step-free route.",
    [(KEN, "Methods, travel-scenario description", "the analysis applies seven mode combinations to a modelled travel-time surface rather than observing street infrastructure")])

A["70257725"] = ("No, they were not both measured in 2019. The table of correlated SDG indicators dates electricity connectivity to 2019 but the under-five mortality rate to 2014. "
    "The non-significant correlation was under-five mortality, with p = 0.0834, while all the other nine indicators were significant at p < 0.05.",
    [(KEN, "Table 2, SDG indicators and Year column", "electricity connectivity 2019 and under mortality rate 2014"),
     (KEN, "Results, correlation with SDG indicators paragraph", "all significant at p < 0.05 except for the under-five mortality (p = 0.0834)")])

A["83d428f2"] = ("The printed claim and the two counts do not agree. 79 of 307 is 25.73 percent, so calling 79 urban areas 29 percent of 307 is arithmetically inconsistent. "
    "The counts themselves are usable, but the percentage attached to them in that sentence is not; the sentence is summarising the nine counties that contain those 79 urban areas "
    "and over 70 percent of Kenya's urban population, not a 29 percent share of the 307 centres.",
    [(KEN, "Results, nine counties sentence", "nine counties contained 79 (29%) urban areas and over 70% of Kenya's urban population"),
     (KEN, "Results, first sentence of the same section", "a total of 307 urban centres were digitised; 79/307 = 25.73%")])

A["8902580b"] = ("No. The model assigns a travel time to the nearest urban centre; being inside the one-hour zone says nothing about whether a household can afford the trip or whether the services it needs "
    "are available there. The paper is explicit that it measures physical accessibility and that the correlation with SDG outcomes does not establish causality.",
    [(KEN, "Results, pragmatic-scenario paragraph", "the share within 1-hour is a modelled travel-time share"),
     (KEN, "Discussion, correlation paragraph", "the authors state that they do not infer causality between poor spatial access and poor coverage of some SDG indicators")])

# ---------------- Kenya: scenario comparisons ----------------
A["36603af3"] = ("Using the detailed results, the national mean travel time is 270.4 minutes for walking only and 87.4 minutes for the pragmatic scenario. The pragmatic scenario is 183.0 minutes shorter, "
    "which is a 67.67 percent reduction relative to the walking-only mean of 270.4 minutes.",
    [(KEN, "Results, national mean travel time paragraph", "270.4 minutes for walking only and 87.4 minutes for the pragmatic scenario; difference 183.0 minutes = 67.67%")])

A["3d73a427"] = ("For the pragmatic scenario the figures to quote are 41.6 million people, or 87.4 percent [range 84.4 to 89.2], within one hour, and 3.2 million people, or 6.7 percent, outside two hours. "
    "They are not complementary groups: one is measured against a one-hour threshold and the other against a two-hour threshold, so the 6.7 percent sits inside the complement of the 87.4 percent "
    "and the population between one and two hours - about 5.9 percent - is covered by neither figure.",
    [(KEN, "Results, population within 1-hour paragraph", "41.6 million or 87.4% [84.4-89.2] within 1-hour for the most pragmatic scenario, and 3.2 million or 6.7% with travel times of more than 2-hours")])

A["e9d24cbb"] = ("Use scenario 7, described as walking followed by motorcycle and then vehicle transport, which the authors call the most pragmatic scenario. It represents a journey in which a person first walks "
    "from home, then uses a motorcycle, then a vehicle, to reach the nearest urban centre.",
    [(KEN, "Methods, scenario list and pragmatic-scenario sentence", "scenario 7 is walking followed by motorcycle and then vehicle transport, and is considered the most pragmatic scenario"),
     (KEN, "Abstract, results sentence", "the walking-motorcycle-vehicle scenario is labelled the most pragmatic")])

# ---------------- Kenya: North Eastern counties ----------------
A["076e61fe"] = ("Wajir is lower on both measures. Total transport-asset ownership is 10.7 percent in Wajir against 14.5 percent in Garissa, and the pragmatic scenario-7 one-hour access share is "
    "24.21 percent in Wajir against 35.35 percent in Garissa. The ownership total and the access share are different measures and should not be substituted for one another.",
    [(KEN, "Table 1, total column for Garissa and Wajir", "total ownership 14.5 for Garissa and 10.7 for Wajir"),
     (KEN, "Table 3, Scenario 7 column for Garissa and Wajir", "scenario 7 one-hour share 35.35 [30.32-37.52] for Garissa and 24.21 [21.47-27.23] for Wajir")])

A["470ed480"] = ("Only Wajir qualifies. Even at the upper end of its published range its scenario-7 one-hour share is 27.23 percent, below the 30 percent ceiling, whereas Garissa reaches 37.52 percent "
    "and Mandera 45.67 percent at the upper end and therefore fail the test.",
    [(KEN, "Table 3, Scenario 7 column, upper bound of the range", "Wajir upper bound 27.23, Garissa 37.52, Mandera 45.67")])

A["63004a12"] = ("Ranked by the largest share of population outside the one-hour zone under scenario 7, the order is Wajir at 75.79 percent, Garissa at 64.65 percent and Mandera at 59.28 percent.",
    [(KEN, "Table 3, Scenario 7 column for the three counties", "within 1-hour shares 24.21 (Wajir), 35.35 (Garissa) and 40.72 (Mandera), so the outside shares are 75.79, 64.65 and 59.28 percent")])

A["748e2730"] = ("For Wajir under scenario 7, 75.79 percent of the population is outside the one-hour zone. Carrying the table's own range through the complement gives a range of 72.77 to 78.53 percent, "
    "because the published within-one-hour interval is 21.47 to 27.23 percent. That bracketed range is the paper's uncertainty range for the estimate and is not relabelled as a 95% confidence interval here.",
    [(KEN, "Table 3, Scenario 7 column for Wajir", "24.21 [21.47-27.23], so the complement is 75.79 [72.77-78.53] percent")])

A["d05d2011"] = ("Three counties join the list: Samburu, Mandera and West Pokot. Under vehicle only the more-than-two-hour group is Marsabit, Tana River, Turkana, Isiolo, Garissa, Wajir, Lamu and Kitui; "
    "the pragmatic scenario adds Samburu, Mandera and West Pokot.",
    [(KEN, "Results, most marginalised counties paragraph", "vehicle-only list of eight counties, and the pragmatic scenario also identified Samburu, Mandera and West Pokot as having an average travel time of more than 120 minutes")])

# ---------------- Accra: green space users ----------------
A["11a6a660"] = ("Of the green-space users, 3 said their physical health had improved and 54 said it had not, i.e. 5.3 percent against 94.7 percent of the 57 respondents.",
    [(ACC, "Table 4, Improvement in physical health from use of green spaces", "Yes 3 (5.3) and No 54 (94.7)")])

A["18a9e136"] = ("No single exact count is possible. The distance bands are <50 m with 13 respondents, 50 to 99 m with 4, 100 to 199 m with 10, 200 to 399 m with 12 and 400 m or more with 18. "
    "Everyone in the first two bands is certainly under 150 m, giving a minimum of 17, and adding the whole 100 to 199 m band gives the tightest possible maximum of 27, because that band straddles the 150 m cut.",
    [(ACC, "Table 3, Proximity of house to preferred green space (n = 57)", "13, 4, 10, 12 and 18 respondents in the five bands, so at least 17 and at most 27 are under 150 m")])

A["839480ab"] = ("145 respondents selected not suitable for children to play as their reason for not using a local green space, which is 26.7 percent of the 543 non-users. All 145 would fit inside a "
    "150-person outreach pilot, with 5 places to spare.",
    [(ACC, "Table 3, reasons for not using green spaces, and the use-of-green-spaces row", "not suitable for children to play 145 (26.7) against 543 non-users")])

A["93b6b84e"] = ("For the whole Accra household sample the headline figure is 9.50 percent: 57 of the 600 household heads reported using a community green space. That 9.5 percent in the table is computed on the "
    "full sample of 600, so it is not a share of the 31 percent who said green spaces were available in their area - against that narrower base of about 186 respondents the same 57 people would be 30.65 percent.",
    [(ACC, "Table 3, Use of green spaces in community/neighbourhood (n = 600)", "Yes 57 (9.5) and No 543 (90.5)"),
     (ACC, "Results, availability paragraph", "about 31% of household heads indicated that green spaces were available, so 57 of roughly 186 is 30.65%")])

A["de08df4b"] = ("Among the 57 green-space users, 37 said they went at least once a week: 8 daily, 14 once a week, 13 two to three times a week and 2 four to five times a week. That is 64.91 percent, "
    "and it excludes the 2 monthly, 1 twice-monthly and 17 occasional or public-holiday visitors.",
    [(ACC, "Table 3, Frequency of green space use (n = 57)", "Daily 8, 1x/Week 14, 2-3x/Week 13, 4-5x/Week 2, Once/Month 2, Twice/Month 1, Occasionally/Public Holidays 17; the weekly-or-more total is 37 = 64.91%")])

# ---------------- Accra: Table 2, dates, odds ratios, NDVI ----------------
A["0f0bc4fc"] = ("The male and female rows sum to 921 + 907 = 1,828, so 86 gender responses out of the stated 1,914 are unaccounted for - they sit in the Missing row, which carries no number. "
    "A denominator of 1,828 is consistent with the printed figures, since 921/1828 = 50.38 percent, which rounds to the printed 50.4 percent male.",
    [(ACC, "Table 2, Gender rows", "N = 1914 in the title, Male 921 (50.4), Female 907 (49.6) and an empty Missing row; 1914 - 1828 = 86 unaccounted")])

A["79b9a1c9"] = ("The household interviews took place in January 2022, with the sampling procedure based on the 2021 frame. The latest NDVI image is from 13 August 2020, derived from Landsat 8. "
    "Neither should be labelled as 2023 observations; the paper itself was published in 2023.",
    [(ACC, "Methods, data collection sentence", "data collection took place in January, 2022"),
     (ACC, "Methods, NDVI generation paragraph", "NDVI dates are 2000/02/12 from Landsat 7, 2015-01-01 and 2020-08-13 from Landsat 8")])

A["7c4fff15"] = ("Not in that form. The 6.92 is the adjusted odds ratio for female household heads (95% CI 3.13 to 15.26) from the multivariable model, while the crude odds ratio is 5.91 (2.83 to 12.35). "
    "It is also an odds ratio, not a probability, so the finding should be stated as about 6.92 times higher odds of using green spaces among female-headed households after adjustment.",
    [(ACC, "Table 6, Gender rows", "Female crude 5.91 (2.83, 12.35) and adjusted 6.92 (3.13, 15.26)"),
     (ACC, "Results, odds-ratio sentence", "had 6.9 times higher odds (OR = 6.92; 95% CI: 3.13, 15.26) of using green spaces")])

A["e14504f8"] = ("With Landsat 8 band 5 as near-infrared and band 4 as red, the paper's formula gives (0.42 - 0.18) / (0.42 + 0.18) = 0.24 / 0.60 = 0.400. "
    "Those band numbers must not be reused for the Landsat 7 image: for Landsat 7 the near-infrared range is band 4 and the red range is band 3.",
    [(ACC, "Methods, NDVI generation paragraph", "for Landsat 8 the NIR range is band 5 and red range is band 4, whereas for Landsat 7 the NIR range is band 4 and red range is band 3")])

A["65723dc8"] = ("No, they measure different things on different bases. The 83.8 percent is 503 of the 600 household heads surveyed about green spaces answering that the identified green spaces have lost or are "
    "losing their greenness. The 33.6 percent is 643 of all 1,914 household heads saying they felt green spaces in their neighbourhood or community were depleting. One is a judgement about greenness loss on a "
    "600-respondent base, the other a judgement about depletion on the full 1,914 base, so they cannot be placed side by side as two estimates of the same neighbourhood loss rate.",
    [(ACC, "Table 3, Green spaces lost/losing its greenness (n = 600)", "Yes 503 (83.8) and No 97 (16.2)"),
     (ACC, "Table 5, Feeling of green spaces depleting in neighbourhood/community (n = 1914)", "Yes 643 (33.6) and No 1271 (66.4)")])

A["851c36d1"] = ("No, the clear difference does not survive adjustment. For high-income districts the crude odds ratio for developing green spaces at home is 0.27 with a 95% interval of 0.18 to 0.41, "
    "which is clearly below 1, but the adjusted odds ratio is 0.97 with an interval of 0.63 to 1.50, which includes 1. After adjustment the estimate therefore no longer shows a clear reduction.",
    [(ACC, "Table 8, Income level of district rows", "Middle-income crude 0.42 (0.30, 0.59) adjusted 1.26 (0.85, 1.86); High-income crude 0.27 (0.18, 0.41) adjusted 0.97 (0.63, 1.50)")])

A["e8127164"] = ("The five type rows do not add up exactly to the stated total. Table 5 reports 406 households with green space at home, but the five type rows give 315 + 13 + 61 + 7 + 9 = 405, "
    "so one household is unaccounted for. The gap should be flagged as missing or unclassified rather than absorbed into an invented sixth category.",
    [(ACC, "Table 5, Availability of green space in house and Type of green spaces in house", "406 (21.2) households with green space at home against type rows summing to 405")])

# ---------------- Burgos: critical/non-critical checklist ----------------
A["54cc3f4c"] = ("There are 12 critical and 11 non-critical requirements. The critical set splits into 5 about reaching the stop (CA.1 to CA.5) and 7 about the stop itself (CS.1 to CS.7). "
    "The non-critical set splits into 2 about reaching the stop (NCA.1 and NCA.2) and 9 about the stop itself (NCS.1 to NCS.9).",
    [(BUR, "Table 3, requirements analysed Bus", "CA.1-CA.5 critical access, CS.1-CS.7 critical stop, NCA.1-NCA.2 non-critical access and NCS.1-NCS.9 non-critical stop"),
     (BUR, "Results, requirement classification paragraph", "a total of 12 critical requirements and 11 non-critical requirements were approved")])

A["59c283d8"] = ("No. The checklist prints the item as a seat height clearance of 0.45 cm with a tolerance of plus or minus 2 cm (NCS.7), which cannot be a workable construction specification, "
    "since a tolerance larger than the value itself would allow negative heights. The paper also reports that this requirement is already met in 98.71 percent of cases, so it is describing an "
    "existing measured condition rather than prescribing a build tolerance. Treat the printed unit as a transcription or units error and do not import it as a specification.",
    [(BUR, "Table 3, requirement NCS.7", "0.45 cm seat height clearance from ground +/- 2 cm in the shelter"),
     (BUR, "Results, non-critical requirements paragraph", "the seat height requirement (NCS7) is met in the majority of cases (98.71%)")])

A["d8a4bdae"] = ("Against the paper's own thresholds: the 1.60 m pavement passes CA.4, which requires pavements at least 1.50 metres wide; the 90 m step-free crossing passes CA.5, which the focus groups set at "
    "a distance under 100 metres; and the 0.85 m shelter entrance fails CS.3, which requires a minimum step access of 0.90 metres. CA.1, CA.2, CS.1, CS.2 and CS.4 cannot be judged from the three figures given, "
    "and CA.3 is about sidewalk slope rather than width, so it is not the item the 1.60 m figure addresses.",
    [(BUR, "Table 3, requirements CA.4, CA.5 and CS.3", "CA.4 pavements at least 1.50 m wide, CA.5 step-free crossing at a distance less than 100 m, CS.3 minimum step access 0.90 m"),
     (BUR, "Results, pavement width and lowered kerb paragraphs", "pavements must be at least 1.50 metres wide and 100 metres is the reasonable distance to a lowered kerb")])

A["ef3377fa"] = ("No, the paper reports very different conditions for the two. 94.32 percent of stops have manhole covers, grilles and gratings flush with the pavement (NCA.1), but a significant share of tree "
    "surrounds, 38.2 percent, are either not covered or not flush with the pavement (NCA.2). So the manhole item is largely met while the tree-surround item is frequently failed.",
    [(BUR, "Results, non-critical requirements paragraph", "94.32% of the stops have manhole covers, grilles, and gratings that are flush with the pavement, while 38.2% of tree surrounds are either not covered or not flush")])

# ---------------- Burgos: headline percentage and fieldwork ----------------
A["39bbd4e0"] = ("No. The 68.91 percent refers only to the critical requirements for access to the bus stop (the CA group); it is not a full-accessibility figure. Indeed, the paper states that none of the 431 stops "
    "met all seven critical stop requirements (CS), so describing almost 69 percent of stops as fully accessible would misstate the result.",
    [(BUR, "Results, critical requirements paragraph", "68.91% of the bus stops meet all critical requirements for access to the bus stop (CA)"),
     (BUR, "Results, critical stop requirements paragraph", "none of the 431 bus stops met all seven requirements")])

A["4955ecfb"] = ("Of the 431 stops assessed, 405 received the full checklist. The 26 stops that lacked any form of identification such as a shelter, signage or information display were not excluded from the analysis; "
    "instead the presence of a line post and/or a shelter was assessed for them, with both elements classified as No.",
    [(BUR, "Results, first paragraph", "431 bus stops assessed, 26 lacked any form of identification, and for the remaining 405 stops all requirements were reviewed")])

A["4c061b01"] = ("No. The authors state explicitly that the presence of a bus shelter (CS.2) at each stop is not a legislative requirement, though it improves comfort and weather protection. "
    "They treated shelter presence as desirable but conditional: 34.11 percent of stops had a shelter, and where a shelter exists it must meet the specific requirements CS.3, CS.4 and CS.6.",
    [(BUR, "Results, bus shelter paragraph", "the presence of a bus shelter (CS2) at each stop is not a legislative requirement, but if a stop has one it must meet specific requirements; 34.11% of the stops had a bus shelter")])

A["a7e846be"] = ("No, it is not a 2025 survey. The paper was received in January 2025, accepted in March 2025 and published on 29 April 2025, but the observations were conducted between January and June 2022, "
    "and the focus-group participants took part between 1 January and 30 June 2022.",
    [(BUR, "Abstract and article history", "received 20 January 2025, accepted 15 March 2025, published 29 April 2025"),
     (BUR, "Introduction/Conclusion", "conducted between January and June 2022"),
     (BUR, "Ethic statement", "participants were recruited and participated between 1 January 2022 and 30 June 2022")])

A["de16b9dc"] = ("The single whole-number count consistent with both printed percentages is 297 stops. 297 of 431 is 68.91 percent, and 297 of 405 is 73.33 percent, so the two denominators are 431, all assessed stops, "
    "and 405, the stops that had an identification element and could be reviewed against every requirement.",
    [(BUR, "Results, critical requirements paragraph", "68.91% and 73.33% after excluding stops that lacked identification"),
     (BUR, "Results, first paragraph", "431 stops assessed and 405 stops reviewed; 297/431 = 68.91% and 297/405 = 73.33%")])

# ---------------- Burgos: glass marking, Braille, displays ----------------
A["568f28d2"] = ("Because the requirement is not about having many stripes. CS.5 asks for two horizontal bands in a contrasting colour, each 5 to 10 cm wide, positioned at between 0.70 and 0.80 m and between 1.40 and 1.70 m "
    "from floor level, made of brightly coloured material. The authors report that the shelters in Burgos carry five horizontal bands of smaller width than required, so the number, the width and the specified heights all fail the item.",
    [(BUR, "Table 3, requirement CS.5", "signalled with 2 horizontal stripes of 5-10 cm in width at heights of 0.70 to 0.80 m and 1.40-1.70 m, made of brightly coloured material"),
     (BUR, "Results, bus shelter paragraph", "none of the installed bus shelters meet CS5; the current bus shelters have five horizontal bands of smaller width than required")])

A["a9aa8b52"] = ("Neither. The paper defines non-critical requirements as important according to regulations but manageable by people with physical disabilities without significantly affecting their autonomy and safety, "
    "so Braille and audio information are still regulatory requirements. They are not optional, and calling them non-critical is a statement about the size of the impact on autonomous use, not about importance.",
    [(BUR, "Results, requirement classification paragraph", "non-critical requirements, while important according to regulations, can be managed by people with physical disabilities without significantly affecting their autonomy and safety")])

A["c27d5b4e"] = ("Sixty-seven stops, 15.55 percent, were equipped with bus information displays (NCS.8), and none of those stops had an audible announcement system (NCS.9) for visually impaired users.",
    [(BUR, "Results, non-critical requirements paragraph", "sixty-seven bus stops (15.55%) are equipped with bus information displays (NCS8); none of these stops have an audible announcement system (NCS9)")])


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
