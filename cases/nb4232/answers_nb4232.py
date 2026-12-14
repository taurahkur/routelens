"""Answers for the NB4232 Outer Hebrides raster and point-cloud questions."""
import json

AN = "SRC_4d4d5999b8ba"
DSM = "SRC_6341327af7f5"
DTM = "SRC_d6fbb6c886a0"
LAZ = "SRC_f0fbee606ae6"
AREAS = "SRC_157f7bbe36d1"
COST = "SRC_f717c60ec3d8"
META = "SRC_9610497c9efb"

A = {}

A["01711f46-41be-44b0-86a3-da28d430f6a6"] = (
    "Inside the Eastern blocks study, with the excluded hole respected by excluding hole interiors from the "
    "selection, 252,471 selected pixels have a raw surface-minus-terrain difference of at least 6 m. At the native "
    "0.25 m cell, 0.0625 m2 per pixel, that is 15,779.44 m2.",
    [(DSM, "surface.tif read as float64, 4000x4000 grid, 0.25 m cells, EPSG:27700",
      "surface minus terrain on the identical source grid"),
     (AREAS, "StudyAreas.geojson feature 'Eastern blocks study', outer ring and excluded hole ring",
      "pixel centres on or inside the outer ring and outside the hole are selected"),
     (DSM, "Eastern blocks selection, raw difference >= 6 m inclusive",
      "252,471 pixels at or above 6 m, times 0.0625 m2 per pixel = 15,779.4375 m2")])

A["045f80fd-c218-45b4-930a-62732069e130"] = (
    "In the Southern jetty study 11,490 of the 1,386,248 selected pixels reach at least 6 m of raw difference, which is "
    "0.83 per cent. That cannot be labelled tree-canopy cover: the surface-minus-terrain difference registers any "
    "above-ground object, including buildings, walls and vehicles, and the source guidance forbids inferring a semantic "
    "label that the data does not carry.",
    [(DSM, "Southern jetty selection, raw difference >= 6 m", "11,490 qualifying pixels of 1,386,248 selected, i.e. 0.83%"),
     (AN, "Analysis.md, paragraph on raw height differences",
      "do not infer a semantic label for an unexplained classification code"),
     (AREAS, "StudyAreas.geojson feature 'Southern jetty study'",
      "the area is organiser-authored hypothetical geometry, not an official parcel or boundary")])

A["0c038a49-9bfa-463e-8902-77cb2e8dadc9"] = (
    "For North quay the mean raw height difference is 2.9065 m and the mean after the admissibility filter, keeping "
    "0 <= difference <= 30 m, is 2.9143 m. The difference between the two means, calculated before rounding, is "
    "-0.0078 m, so the filtered mean is higher because 3,405 out-of-range pixels were dropped.",
    [(DSM, "North quay selection, raw difference values",
      "mean 2.9065317351702715 over 1,300,914 valid selected pixels"),
     (DSM, "North quay selection, admissible values 0 <= difference <= 30",
      "1,297,509 values remain and their mean is 2.914347614973741"),
     (AN, "Analysis.md, paragraph on admissible statistics",
      "only when a question asks for the admissible statistic, retain 0 <= DSM-DTM <= 30 metres inclusive, with no clipping")])

A["2d348a43-192f-4cd9-9e84-1c18222f6157"] = (
    "The North quay polygon's geometric area is 81,306.89 m2 and the selected-pixel support area is 81,307.125 m2, so "
    "the support exceeds the polygon by 0.235 m2. That is not necessarily a projection mistake: the support area is "
    "the count of 0.25 m cells whose centre is inside the polygon, so the boundary is quantised to whole cells and a "
    "fractional-cell difference is expected.",
    [(AREAS, "StudyAreas.geojson feature 'North quay study'", "geometric polygon area 81,306.890 m2"),
     (DSM, "North quay centre-selected pixels at 0.25 m",
      "1,300,914 pixels x 0.0625 m2 = 81,307.125 m2 of raster support"),
     (AN, "Analysis.md, paragraph on raster analysis",
      "calculate selected raster support area from the selected pixel count and the native pixel width and height, and note that a geometric polygon area and centre-selected raster support area are different measurements")])

A["53949fcf-9dc3-4002-95f9-db954b866796"] = (
    "For Eastern blocks the 95th percentile of classification-code-2 point Z is 9.859 and the 95th percentile of the "
    "admissible raster height difference is 11.5560 m. They are not both heights above ground: the point-cloud Z is an "
    "absolute elevation coordinate, with the whole file spanning Z from -108.36 to 661.57, so 9.859 is an elevation "
    "percentile, whereas the admissible surface-minus-terrain difference is a height above terrain.",
    [(LAZ, "survey.laz, points inside the Eastern blocks polygon, classification code 2",
      "95th percentile of Z is 9.859, and points inside the polygon total 3,135,675"),
     [(LAZ, "survey.laz, header and Z range", "Z spans -108.362 to 661.574, so Z is an absolute elevation rather than a height above ground")][0],
     (AN, "Analysis.md, paragraph on raw height differences",
      "preserve source elevations and distinguish point Z from surface-minus-terrain height")])

A["539eea94-8859-47f1-9050-8ac8958e1bd1"] = (
    "Harbour-crossing selects more code-9 point records: 712,739 against 282,068 for Northern pocket. Those are record "
    "counts from the point cloud and must not be converted into a square-metre estimate, because the number of returns "
    "depends on flight and surface characteristics rather than on plan area.",
    [(LAZ, "survey.laz, points inside the Harbour-crossing polygon, classification code 9", "712,739 records"),
     (LAZ, "survey.laz, points inside the Northern pocket polygon, classification code 9", "282,068 records"),
     (AN, "Analysis.md, paragraph on point selections", "count actual point records, not unique ground locations or objects")])

A["97eb78f5-c53a-46de-bea9-15f7ebcc5de1"] = (
    "No, the two areas must be unioned before counting. The naive sum is 19,654.375 plus 3,752.5, i.e. 23,406.875 m2, "
    "while unioning the two study polygons first and then counting qualifying pixels gives 20,871.125 m2, so 2,535.75 m2 "
    "would be double counted. The combined polygon covers 86,356.51 m2.",
    [(AREAS, "StudyAreas.geojson features 'North quay study' and 'Inspection corridor'", "the two polygons overlap"),
     (DSM, "union of the two polygons, raw difference >= 6 m",
      "union counting gives 333,938 qualifying pixels, i.e. 20,871.125 m2, against a naive sum of 23,406.875 m2"),
     (AN, "Analysis.md, paragraph on raster analysis", "for combined areas union the selection before counting pixels")])

A["9a1a2f89-cc16-4d4b-9c7b-57bc40c3389b"] = (
    "The Inspection corridor contains 60,040 pixels at or above 6 m of raw difference, which is 3,752.5 m2 at 0.0625 m2 "
    "per cell. That is not enough to tell a bus operator the route is obstructed: a surface-minus-terrain difference "
    "only shows that something stands above the ground, such as a tree, pole, building or parked vehicle, and no route "
    "geometry, carriageway width or vertical clearance is supplied, so obstruction cannot be concluded.",
    [(DSM, "Inspection corridor selection, raw difference >= 6 m", "60,040 qualifying pixels, i.e. 3,752.5 m2"),
     (AN, "Analysis.md, paragraph on raw height differences",
      "do not infer a semantic label for an unexplained classification code, and preserve source elevations"),
     (AREAS, "StudyAreas.geojson feature 'Inspection corridor'",
      "the area is organiser-authored hypothetical geometry and not a road alignment")])

A["c55d7801-50a3-4aa7-b6ff-13dff7112ce8"] = (
    "Ranked by share of raw differences at or above 6 m, the Inspection corridor is highest at 29.02 per cent, with "
    "3,752.5 m2 of qualifying area, followed by North quay at 24.17 per cent, Eastern blocks at 16.85 per cent, "
    "Harbour-crossing at 1.10 per cent, Southern jetty at 0.83 per cent and Northern pocket at 0.74 per cent. Eastern "
    "blocks holds the largest qualifying area, 15,779.44 m2, but not the highest share, which is why the shares must be "
    "ranked rather than the areas.",
    [(DSM, "all six study selections, qualifying pixels divided by selected pixels",
      "Inspection corridor 29.02%, North quay 24.17%, Eastern blocks 16.85%, Harbour-crossing 1.10%, Southern jetty 0.83%, Northern pocket 0.74%"),
     (DSM, "Inspection corridor selection, raw difference >= 6 m", "60,040 pixels of 206,874 selected, i.e. 3,752.5 m2"),
     (DSM, "Eastern blocks selection, raw difference >= 6 m", "252,471 pixels, i.e. 15,779.44 m2, the largest area but a lower share")])

A["da72f4f8-abdc-4e6a-9c30-c346b7f60e41"] = (
    "For the North quay study 314,470 selected pixels reach at least 6 m of raw difference, which is 19,654.38 m2 and "
    "24.17 per cent of the 1,300,914 selected pixels.",
    [(DSM, "North quay selection, raw difference >= 6 m", "314,470 qualifying pixels"),
     (DSM, "North quay selection at 0.25 m cells", "314,470 x 0.0625 = 19,654.375 m2 out of 1,300,914 selected pixels, i.e. 24.17%")])

A["ee3dff0a-88d2-4b97-9d5f-da624fd0154a"] = (
    "Within North quay 3,050,313 actual point records fall inside the polygon, and 1,152,209 of them are classification "
    "code 2, which is 37.77 per cent.",
    [(LAZ, "survey.laz, points inside the North quay polygon", "3,050,313 records, including boundary points"),
     (LAZ, "survey.laz, those records with classification code 2", "1,152,209 records, i.e. 37.7735%"),
     (AN, "Analysis.md, paragraph on point selections",
      "include polygon boundaries and exclude hole interiors, and count actual point records")])

A["f1a37565-28bb-4012-b3e1-fdfdb369117f"] = (
    "Eastern blocks has the higher admissible p95 at 11.5560 m against 10.3074 m for North quay, while North quay has "
    "the larger raw area at or above 6 m, 19,654.38 m2 against 15,779.44 m2 for Eastern blocks. The two metrics point "
    "in opposite directions, so neither substitutes for the other.",
    [(DSM, "North quay and Eastern blocks admissible selections, 95th percentile",
      "North quay 10.3074 m and Eastern blocks 11.5560 m"),
     (DSM, "North quay and Eastern blocks, raw difference >= 6 m",
      "North quay 19,654.375 m2 and Eastern blocks 15,779.4375 m2"),
     (AN, "Analysis.md, paragraph on admissible statistics", "percentiles use linear interpolation between sorted sample values")])

A["f66e1f41-d46a-44e1-861e-b8002e9ebc36"] = (
    "The raw maximum difference in Eastern blocks is 415.2468 m. 2,148 pixels fail the admissibility rule by falling "
    "outside 0 to 30 m, and after removing them the 95th percentile is 11.5560 m.",
    [(DSM, "Eastern blocks selection, raw difference values", "maximum raw difference 415.246787071228 m"),
     (DSM, "Eastern blocks selection, admissibility test on 0 <= difference <= 30",
      "2,148 of 1,498,523 pixels fail, leaving 1,496,375 admissible values"),
     (DSM, "Eastern blocks admissible values, 95th percentile", "11.556022167205812 m")])

A["ffb2961c-a827-4658-9eda-729a96df4e2e"] = (
    "The excluded hole in Eastern blocks has a geometric area of 2,366.19 m2. Filling it would add 37,840 pixels, of "
    "which only 43 reach 6 m, so the at-or-above-6 m result would rise from 15,779.4375 to 15,782.125 m2, an "
    "overstatement of just 2.6875 m2. The two numbers differ because the hole is mostly low ground, so its area is "
    "large relative to its qualifying area.",
    [(AREAS, "StudyAreas.geojson feature 'Eastern blocks study', interior ring", "hole geometric area 2,366.19 m2"),
     (DSM, "Eastern blocks with and without the hole, pixels at or above 6 m",
      "15,779.4375 m2 respecting the hole against 15,782.125 m2 with it filled, an overstatement of 2.6875 m2"),
     (DSM, "Eastern blocks with the hole filled, selected pixel count",
      "1,536,363 pixels against 1,498,523 unfilled, so the hole contributes 37,840 pixels")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\nb4232\answers_nb4232.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_nb4232.json")
