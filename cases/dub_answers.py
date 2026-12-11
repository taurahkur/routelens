"""Answers for the 5 Dublin tree-inventory clusters (17 questions)."""
import json, csv

DCC = "SRC_a9426f7d7b10"
DCCM = "SRC_9478c20ac637"
DLR = "SRC_3670aa7c7878"
DLRM = "SRC_2c9766a7c172"
AN = "SRC_36c9e32d5795"
COST = "SRC_5f982faa8874"
A = {}

A["18983a50"] = ("No. The DCC export has no coordinate columns at all: its fields are _id, ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height and Species, "
    "with no X, Y, latitude, longitude, easting or northing field. Before any mapping attempt, 1,241 of the 15,962 records have Street recorded as null.",
    [(DCC, "DCC.json, keys of every record", "record fields are _id, ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height, Species; no coordinate field exists"),
     (DCC, "DCC.json, field Street, all 15962 records", "1241 records have Street null")])

A["302f2280"] = ("61 DCC rows are labelled Suitable Planting Location. Two of those 61 also carry a Fair condition, recorded as 'Fair (Reduced Vitality/Some Defects)'. "
    "That still would not make them confirmed existing trees: the Species field value 'Suitable Planting Location' marks a planting site rather than a surveyed tree, "
    "and the supplied export is a historic inventory resource, not an asserted current census.",
    [(DCC, "DCC.json, field Species, value 'Suitable Planting Location'", "61 records carry that Species label"),
     (DCC, "DCC.json, those 61 records, field Condition", "2 records have Condition 'Fair (Reduced Vitality/Some Defects)', 58 null, 1 Stump"),
     (AN, "Analysis.md, first paragraph", "the files are complete selected historic inventory resources, not an asserted current census of all living trees")])

A["70c29c7b"] = ("The DCC export holds 15,962 rows carrying 15,824 distinct ID values. 22 ID values occur more than once, and an ID-only deduplication would discard 138 rows, "
    "leaving 15,824 records.",
    [(DCC, "DCC.json, array length and distinct values of field ID", "15962 rows, 15824 distinct IDs, 22 IDs repeated, 15962 - 15824 = 138 rows discarded")])

A["99ca2ec3"] = ("There are 518 distinct non-null Species labels in DCC, and 152 rows have no label at all. The distinct-label count is not a count of biological species: "
    "the labels mix taxa with site and status descriptions such as 'Suitable Planting Location' and with spelling variants, so several labels can refer to one species and one label can span many.",
    [(DCC, "DCC.json, field Species, distinct non-null values", "518 distinct non-null labels"),
     (DCC, "DCC.json, field Species, null or blank records", "152 rows carry no Species label"),
     (DCC, "DCC.json, sample Species values", "values include 'Suitable Planting Location', a site description rather than a taxon")])

A["c487c2b9"] = ("110 DCC rows carry the exact string '0.00E+00' in the ID field. It must not be converted to the number zero and collapsed into one confirmed tree: "
    "it is a literal source identifier repeated across 110 separate records that each describe their own position in the export, so collapsing them would delete 109 real records.",
    [(DCC, "DCC.json, field ID, exact string '0.00E+00'", "110 rows match that exact string, and no row stores it as the numeric value 0"),
     (AN, "Analysis.md, first paragraph", "preserve literal IDs, JSON nulls and source categories")])

A["e321b7aa"] = ("No. The DCC export has no per-record observation or survey date field: its fields are _id, ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height and Species. "
    "The portal file-update date is dataset-level metadata (issued 2024-04-30, updated 2024-05-01) and describes when the resource was published, not when any individual tree was inspected, "
    "so it cannot confirm a condition in November 2026.",
    [(DCC, "DCC.json, keys of every record", "no date, year, timestamp or survey field in the record schema"),
     (DCCM, "DCC_metadata.json, result.issued, result.updated and result.metadata_modified", "dataset-level dates 2024-04-30 and 2024-05-01 only")])

A["2bbd6309"] = ("After trimming spaces, 6,060 DLR records have nonblank Location text, which is 37.33 percent of the 16,235-record export. The remaining 10,175 records hold only whitespace.",
    [(DLR, "DLR.json, field Location, all 16235 records, trimmed", "6060 records nonblank after trim, 10175 blank, i.e. 37.33% nonblank")])

A["5b0c8179"] = ("The two fields are not always missing together. Among the 10,175 DLR rows with blank Location text, 32 still carry a nonblank Site_name and 10,143 have blank Site_name as well.",
    [(DLR, "DLR.json, rows where Location is blank after trim, field Site_name", "32 rows have nonblank Site_name and 10143 have blank Site_name")])

A["7357a6a2"] = ("Yes, a trim-aware check finds missing Site_name text that a null check reports as complete. The null count for Site_name is 0 in all 16,235 DLR records, "
    "but after removing ordinary leading and trailing spaces 10,143 records have blank Site_name text.",
    [(DLR, "DLR.json, field Site_name, JSON null count", "0 records have Site_name null"),
     (DLR, "DLR.json, field Site_name, blank after trim", "10143 records are empty after trimming"),
     (AN, "Analysis.md, first paragraph", "a null-only check differs from a trim-aware missing-text check, and blank text means empty after removing ordinary leading/trailing spaces")])

A["823836bf"] = ("The maximum Act_height is 89 and two DLR records reach it. Both have blank location text: Location is a single space and Site_name is a single space, and they are recorded as "
    "'Small-leaved Lime' with Spread 2 and 'Lime spp' with Spread 3. So we cannot place them reliably on a map from this export, because it carries no coordinate fields and no usable place name for these two records.",
    [(DLR, "DLR.json, field Act_height, maximum value and matching records", "maximum 89 with 2 records, both with Location ' ' and Site_name ' '"),
     (DLR, "DLR.json, record schema", "fields are FID, Tree_code, Tree_locn, Common_nam, Site_name, Location, Act_height, Height, Act_spread, Spread, Trunk, Age; no coordinates")])

A["536d820d"] = ("A 6 to 9 metre crown diameter gives radii of 3 to 4.5 metres, so the circular area range is 28.27 to 63.62 square metres at 2 decimals. "
    "4,456 DCC records carry that band, recorded as '6-9m (Diameter)'. Adding those circles would not give measured canopy cover: the calculation assumes a perfect circle from a banded diameter, "
    "the band is an interval rather than a measurement, and crowns overlap so the circles would double-count ground area.",
    [(DCC, "DCC.json, field Spread, value '6-9m (Diameter)'", "4456 records carry that band"),
     (AN, "Analysis.md, circular-crown sentence", "the exercise explicitly assumes a circle and uses the supplied diameter interval; it does not create observed canopy geometry")])

A["dd3d19ec"] = ("1,029 DCC records have no Height value, which is 6.45 percent of all 15,962 records.",
    [(DCC, "DCC.json, field Height, null records", "1029 of 15962 records, i.e. 6.45%")])

A["dddf2c7b"] = ("14,933 DCC records carry one of the six supplied height bands, and averaging the bands' lower edges over those records gives 8.98 metres. "
    "The same bands cannot give a finite upper bound, because the top band is 'Over 25m' and is unbounded above, and they cannot give an exact observed mean, "
    "because each band is an interval rather than a measured height.",
    [(DCC, "DCC.json, field Height, the six band values", "14933 records fall in the six bands; lower edges 0, 5, 10, 15, 20, 25 give a mean of 8.98 m"),
     (AN, "Analysis.md, lower-edge height paragraph", "use 0, 5, 10, 15, 20, 25 metres for the six bands and average only records with a supplied band; this is a conservative band-bound calculation"),
     (DCC, "DCC.json, field Height, value 'Over 25m'", "209 records sit in the open-ended top band, so no finite upper bound exists")])

A["0af88b7d"] = ("For Foxrock-Carrickmines the raw mean Act_height is 8.72 metres; keeping only strictly positive values gives 8.83 metres and removes 30 values. "
    "That does not identify the removed values as bad measurements: the reading guide states that raw summaries include zero unless a positive-only filter is asked for, and the explicit DLR exclusion screen "
    "targets the Common_nam values 'Stump', 'Vacant tree pit' and 'Unknown - Dead'. A zero can therefore be a stumped or vacant position rather than a broken measurement, and the export carries no quality flag to distinguish them.",
    [(DLR, "DLR.json, records where Location = Foxrock-Carrickmines, field Act_height", "2483 numeric values, raw mean 8.72 m; 30 zeros removed gives a 2453-value mean of 8.83 m"),
     (AN, "Analysis.md, DLR raw summary and exclusion-screen sentences", "raw Act_height summaries include zero; the exclusion screen removes only Stump, Vacant tree pit and Unknown - Dead")])

A["289a8f13"] = ("Foxrock-Carrickmines has 2,483 DLR records with a raw mean Act_height of 8.72 metres, and Ballinteer-Marley has 823 records with a raw mean of 9.24 metres. "
    "Foxrock-Carrickmines has more records, while Ballinteer-Marley has the higher mean.",
    [(DLR, "DLR.json, records where Location = Foxrock-Carrickmines", "2483 records, raw mean Act_height 8.72"),
     (DLR, "DLR.json, records where Location = Ballinteer-Marley", "823 records, raw mean Act_height 9.24")])

A["4e41abc3"] = ("Weston Park is not a Location value in this export, but it is a Site_name value, and 341 DLR records carry it. Using every matching record, the mean recorded Act_height is 7.54 metres.",
    [(DLR, "DLR.json, field Site_name, value 'Weston Park'", "341 records, all with Location Dundrum-Sweetmount; mean Act_height 7.54 m"),
     (DLR, "DLR.json, field Location, distinct values", "no Location value equals Weston Park, so the match is on Site_name")])

A["953f38f1"] = ("Applying the Poor-and-tall screen gives 173 DCC records. Under the 550-credit cap the best pair is bushy park together with fairview park: 440 + 110 = 550 credits, "
    "covering 33 + 17 = 50 screening records. The next best pair is griffith avenue with herbert park at 530 credits covering 45 records.",
    [(DCC, "DCC.json, Poor-and-tall screen over fields Condition, Height and Species, grouped by Street", "173 screening records; bushy park 33, griffith avenue 25, herbert park 20, fairview park 17"),
     (COST, "InspectionCosts.csv, all six rows", "bushy park 440, fairview park 110 sums to exactly 550 credits; griffith avenue 280 plus herbert park 250 is 530"),
     (AN, "Analysis.md, inspection-allocation paragraph", "choose exactly two distinct street names under a 550-credit cap to maximise Poor-and-tall rows covered")])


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
