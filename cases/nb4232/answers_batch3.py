"""Answers for the whole-tile raster checks, the audit optimisation, and the cross-export comparisons."""
import json

AN = "SRC_4d4d5999b8ba"
DSM = "SRC_6341327af7f5"
DTM = "SRC_d6fbb6c886a0"
LAZ = "SRC_f0fbee606ae6"
AREAS = "SRC_157f7bbe36d1"
COST = "SRC_f717c60ec3d8"
META = "SRC_9610497c9efb"
DCC = "SRC_a9426f7d7b10"
DLR = "SRC_3670aa7c7878"
ANAL = "SRC_36c9e32d5795"
DCCM = "SRC_9478c20ac637"
DLRM = "SRC_2c9766a7c172"

A = {}

A["29d0ff6c-c085-4545-a9e0-754b60b6c803"] = (
    "Across the tile 54,562 valid surface-minus-terrain pairs are negative, which is 0.34 per cent of the 16,000,000 "
    "valid pairs. They are kept as recorded, not zeroed: the supplied conventions say raw height differences retain "
    "negative and extreme values, and only the admissible statistic restricts the range.",
    [(DSM, "surface.tif minus terrain.tif as float64 over the identical 4000x4000 grid",
      "16,000,000 valid pairs, of which 54,562 are negative"),
     (AN, "Analysis.md, paragraph on raw height differences",
      "raw height differences retain negative and extreme values, and only the admissible statistic applies 0 to 30 metres")])

A["8dfeceb1-c59c-4825-bebd-c71d072dad8c"] = (
    "The LAZ header declares 24,049,593 point records, and it does not supply an embedded coordinate reference system: "
    "the vertical and horizontal CRS fields are empty, so the header alone cannot tell you which projection the "
    "coordinates use.",
    [(LAZ, "survey.laz, LAS public header block, point count", "24,049,593 records at point format 1, LAS version 1.2"),
     (LAZ, "survey.laz, LAS header CRS fields", "no parseable CRS is embedded, so the header carries no projection"),
     (AN, "Analysis.md, paragraph on the point cloud", "the LAZ header does not embed a CRS, and the supplied download provenance assigns EPSG:27700")])

A["ac280272-800e-4ac7-bf7c-53acac799f71"] = (
    "The recorded maximum Z is 661.574 m, and it must not be described as the height of the tallest building. The "
    "header bounds show Z running from -108.362 m to 661.574 m, so the maximum is the highest single return in the "
    "file, which may be vegetation, a mast or an edge artefact; the conventions also require source elevations to be "
    "preserved rather than reinterpreted as building heights.",
    [(LAZ, "survey.laz, LAS header minimum and maximum Z", "-108.362 m to 661.574 m"),
     (AN, "Analysis.md, paragraph on raw height differences",
      "preserve source elevations and distinguish point Z from surface-minus-terrain height")])

A["b0c7ef9d-c362-494f-80f8-f7e1a31c6e31"] = (
    "One pixel represents exactly 0.0625 m2, because the native cell size is 0.25 m by 0.25 m and the grids are in "
    "metres, so 0.25 x 0.25 = 0.0625.",
    [(DSM, "surface.tif, affine transform", "pixel size 0.25 m by -0.25 m in EPSG:27700 metres"),
     (AN, "Analysis.md, paragraph on raster analysis",
      "calculate selected raster support area from the selected pixel count and the native pixel width and height")])

A["c7c8644a-ae35-4816-99fd-6caeb29b1b22"] = (
    "22 November 2019 is the LAS file creation date recorded in the header, which is when the file was written, not "
    "the date the survey was flown. The flight date is a separate acquisition fact and is not established by that "
    "header field; the conventions also warn that source dates and processing dates are different concepts.",
    [(LAZ, "survey.laz, LAS header creation date field", "the header records 2019-11-22"),
     (AN, "Analysis.md, paragraph on the point cloud",
      "the header supplies file-level values, and source provenance is supplied separately from the coordinates")])

A["e386822f-1c08-4bb0-b126-f212ba20aa83"] = (
    "Over the full one-square-kilometre tile the file carries 24,049,593 point records, so the arithmetic density is "
    "24,049,593 points per square kilometre, i.e. about 24.05 points per square metre. That does not by itself prove a "
    "nominal 16 points per square metre specification is wrong: the records include every return and every "
    "classification, they are not spread evenly across the tile, and a nominal specification describes a target rather "
    "than the realised count.",
    [(LAZ, "survey.laz, LAS header point count", "24,049,593 records"),
     (LAZ, "survey.laz, LAS header bounds", "the points span 142000 to 142999.999 easting and 932000 to 932999.999 northing, i.e. one square kilometre"),
     (AN, "Analysis.md, paragraph on point selections", "count actual point records, not unique ground locations or objects")])

A["191501a2-bcbd-466c-809e-a67a8c352af8"] = (
    "727,810 records carry code 21. That code cannot be renamed trees from this packet: the supplied materials give "
    "no meaning for code 21, and the conventions explicitly forbid inferring a semantic label for an unexplained "
    "classification code.",
    [(LAZ, "survey.laz, classification column, value 21", "727,810 records"),
     (AN, "Analysis.md, paragraph on raw height differences",
      "do not infer a semantic label for an unexplained classification code")])

A["6705ba92-037d-46a7-9974-448a3958be9e"] = (
    "Across the complete point file, 9,270,522 records carry code 2 and 5,169,935 carry code 9. Code 2 is therefore "
    "38.55 per cent of all 24,049,593 point records.",
    [(LAZ, "survey.laz, classification column, value 2", "9,270,522 records"),
     (LAZ, "survey.laz, classification column, value 9", "5,169,935 records"),
     (LAZ, "survey.laz, all classification values", "9,270,522 of 24,049,593 records, i.e. 38.55%")])

A["1253846b-a687-4337-8d9d-bd84c1e9100f"] = (
    "The optimum within the 23,000-unit budget is the Inspection corridor together with the North quay study, at a "
    "combined cost of 17,538.88 units. Their union of pixels with raw surface-minus-terrain at or above 6 m is 333,938 "
    "pixels, which is 20,871.13 m2 counted once.",
    [(COST, "AuditCosts.csv, rows 'Inspection corridor' and 'North quay study'",
      "costs 6,034.33 and 11,504.55, summing to 17,538.88 within the 23,000 budget"),
     (AREAS, "the six StudyAreas features used for the pairwise union",
      "15 candidate pairs evaluated, and the Inspection corridor plus North quay pair gives the largest in-budget union"),
     (DSM, "union of the two polygons, raw difference >= 6 m", "333,938 qualifying pixels, i.e. 20,871.125 m2")])

A["3c58d4ae-a490-459d-8e0e-928d990ef5f1"] = (
    "That pair does not fit the budget. North quay at 11,504.55 plus Eastern blocks at 12,492.46 comes to 23,997.01 "
    "units, which is 997.01 over the 23,000-unit budget, so it cannot be chosen even though its union of qualifying "
    "pixels, 566,941, would otherwise be the largest.",
    [(COST, "AuditCosts.csv, rows 'North quay study' and 'Eastern blocks study'", "11,504.55 and 12,492.46, summing to 23,997.01"),
     (COST, "AuditCosts.csv, hypothetical budget", "the budget is 23,000 units, so the pair exceeds it by 997.01"),
     (DSM, "union of North quay and Eastern blocks, raw difference >= 6 m", "566,941 qualifying pixels would be covered, but the pair is not affordable")])

A["013024a7-2f68-4456-9895-83705b069bb4"] = (
    "After case-and-space normalisation GRIFFITH AVENUE is the largest DCC street label with 1,005 records. Searching "
    "only the exact string GRIFFITH AVENUE returns 1,003, because 2 further records are stored as Griffith Avenue in "
    "mixed case, so the exact search misses them.",
    [(DCC, "DCC.json, column Street normalised to upper case with collapsed spaces", "GRIFFITH AVENUE holds 1,005 records, the highest of 559 distinct labels"),
     (DCC, "DCC.json, column Street raw values containing Griffith", "1,003 stored as GRIFFITH AVENUE and 2 stored as Griffith Avenue")])

A["444c12be-3af3-4af7-8323-0e6269ce91ff"] = (
    "BUSHY PARK supplies the most Poor-and-tall screening records with 33. The street with the largest overall "
    "inventory does not win this ranking: GRIFFITH AVENUE has 1,005 records in total but only 25 of them qualify under "
    "the screening rule.",
    [(DCC, "DCC.json, Poor-and-tall screen grouped by normalised Street", "BUSHY PARK 33, GRIFFITH AVENUE 25, HERBERT PARK 20"),
     (DCC, "DCC.json, all records grouped by normalised Street", "GRIFFITH AVENUE is the largest overall with 1,005 records"),
     (ANAL, "Analysis.md, paragraph on the Poor-and-tall screening rule", "the screen is an organiser-defined inspection screen")])

A["94e61108-ddd9-4456-9755-0c573da75e97"] = (
    "Ignoring letter case the Fairview Park total is 865 records, split as 414 stored in upper case and 451 stored as "
    "Fairview Park, so the search that returned 451 found only the mixed-case spelling.",
    [(DCC, "DCC.json, column Street, both spellings of Fairview Park", "414 upper case and 451 mixed case, together 865"),
     (ANAL, "Analysis.md, paragraph on street normalisation",
      "ignore English letter case when a question asks for street normalisation, and do not merge abbreviations or other spelling variants")])

A["65aae79b-da56-4e5b-a238-6044443bc8ce"] = (
    "No, those inputs are not comparable. The DCC Height field is a band label such as 15 to 20m, so a midpoint would "
    "be an imposed value, while the DLR Height field is a small integer code whose meaning the supplied material does "
    "not define as metres. Averaging them would mix an interpolated band midpoint with an undocumented code.",
    [(DCC, "DCC.json, column Height", "values are bands such as 00 to 05m, 05 to 10m and Over 25m"),
     (DLR, "DLR.json, column Height", "values are small integers, with code 4 covering raw Act_height 15 to 19.5"),
     (ANAL, "Analysis.md, paragraph on the lower-edge height calculation",
      "averaging uses documented band lower edges and is a conservative band-bound calculation, not midpoint imputation")])

A["89bdc4d2-0e98-4a9e-bc64-aa16d7519be7"] = (
    "DCC holds 518 distinct non-null Species labels and DLR holds 181 distinct non-null Common_nam labels. The larger "
    "count is not enough to rank the two areas' biodiversity: the vocabularies are different, one includes "
    "non-taxonomic values such as Suitable Planting Location, and label counts measure recording practice as much as "
    "species richness.",
    [(DCC, "DCC.json, column Species, distinct non-empty values", "518 distinct labels"),
     (DLR, "DLR.json, column Common_nam, distinct non-empty values", "181 distinct labels"),
     (ANAL, "Analysis.md, paragraph on preserving categories", "preserve source categories rather than merging or reinterpreting them")])

A["9d24effd-5648-43b0-8ac9-cf3e70b2b0af"] = (
    "451 DLR records carry Age code 0, while 617 DCC records carry the explicit Newly Planted (Within 5 years) label. "
    "They cannot be counted as the same age group: the DCC value states a five-year window in words, whereas the DLR "
    "value is an undocumented numeric code for which the supplied material gives no interpretation.",
    [(DLR, "DLR.json, column Age, value 0", "451 records"),
     (DCC, "DCC.json, column Age, value 'Newly Planted (Within 5 years)'", "617 records"),
     (ANAL, "Analysis.md, paragraph on DLR raw Act_height summaries",
      "report recorded values without inventing undocumented class-code meanings")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\nb4232\answers_batch3.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_batch3.json")

