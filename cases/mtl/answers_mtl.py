"""Answers for the remaining Montreal, certificate and GeoJSON questions."""
import json

CUR = "SRC_0de361fa3c73"
HIST = "SRC_6df6aac073d6"
COVER = "SRC_802b7f615d88"
DICT = "SRC_38ac8a9325e9"
CAT = "SRC_1da2ffe130b7"
NORTH = "SRC_ed743ed98277"
OUTRE = "SRC_18ad7d6486a3"
C22 = "SRC_7001d790487c"
C23 = "SRC_132890ec7ad3"
C25 = "SRC_cbb06cd08102"
CMETA = "SRC_85d53be174a0"
AN = "SRC_965feae5515b"
G22 = "SRC_001ef98f058f"
G25 = "SRC_ed3535b00aaa"

A = {}

A["0a6abad0-8a30-4929-9db5-8954c8208223"] = (
    "The first join should use the identifier pair, matching the history's RAD_TYPE and RAD_EMP_NO to the consolidated "
    "file's INV_TYPE and EMP_NO. Joining on the Latin species name is not enough, because a species label is shared by "
    "thousands of records, so it cannot pair a measurement with the tree it belongs to.",
    [(HIST, "history.csv, columns RAD_TYPE and RAD_EMP_NO", "the history keys each measurement by a type and number pair"),
     (CUR, "current.csv, columns INV_TYPE and EMP_NO", "the consolidated file carries the same type and number pair, and those 336,295 pairs are unique"),
     (CUR, "current.csv, column Essence_latin", "species labels repeat across very many rows and cannot serve as a record key")])

A["20547dbd-ac17-4440-babf-6b5023697715"] = (
    "No. The coverage table records that Outremont is not included in the city's unified file and that its data were "
    "not available to that compilation, but this package does contain a separate Outremont snapshot, so telling your "
    "colleague there is no Outremont file would be wrong.",
    [(COVER, "coverage.csv, row 15 Outremont", "both street and off-street columns say no, inclusion is no, and the last delivery is 'données non disponibles'"),
     (OUTRE, "outremont.csv, header row", "a separate Outremont extract is present in the package with 7,683 data rows")])

A["25902f49-b821-486a-979e-45bb375fe481"] = (
    "No, the dictionary does not support that. Coord_X and Coord_Y are defined as the x and y coordinates of the "
    "centre point of the location, which is a projected coordinate pair, and the files carry separate Latitude and "
    "Longitude columns for geographic positions.",
    [(DICT, "dictionary.pdf, field entries for Coord_X and Coord_Y",
      "defined as the x and y coordinate of the centre point of the location"),
     (OUTRE, "outremont.csv, header row", "separate Latitude and Longitude columns exist alongside Coord X and Coord Y")])

A["283d15fb-fb85-4643-8cdf-1453355d1e27"] = (
    "In this consolidated snapshot 219,419 records are street trees, with INV_TYPE R for arbre de Rue, and 116,876 are "
    "off-street records, with INV_TYPE H for Hors rue, totalling 336,295 records.",
    [(CUR, "current.csv, column INV_TYPE counted over all data rows", "R 219,419 and H 116,876, totalling 336,295"),
     (DICT, "dictionary.pdf, Invent field", "H stands for Hors rue and R for arbre de Rue")])

A["5266a198-becd-4f58-b04d-0b6ed0d281e5"] = (
    "They disagree. The dictionary lists L'Île-Bizard-Sainte-Geneviève as administrative unit 24, and Lachine is also "
    "listed as 24, while the coverage CSV gives L'Île-Bizard / Sainte-Geneviève the number 22. Joining on the borough "
    "number would therefore mismatch, so the join should key on the borough name.",
    [(DICT, "dictionary.pdf, Unité géographique list", "L'Île-Bizard-Sainte-Geneviève (24) and Lachine (24)"),
     (COVER, "coverage.csv, row for L'Île-Bizard / Sainte-Geneviève", "the Numéro column gives 22, not 24")])

A["5d9abeb5-baba-4125-8e96-42074f3559f2"] = (
    "No. The dictionary describes a collection of municipally owned public trees, split into street trees and "
    "off-street trees in parks and public places, surveyed on the ground by borough inspectors; trees in private "
    "gardens are outside that scope, and the coverage table shows that some boroughs are not included at all.",
    [(DICT, "dictionary.pdf, Description field",
      "a collection of municipal public-property trees, called the public domain, the street trees and off-street trees in parks and public places"),
     (COVER, "coverage.csv, inclusion column", "several boroughs are marked as not included in the unified file, including Outremont and L'Île-Bizard / Sainte-Geneviève")])

A["6f153d11-7949-472b-8630-67ae37cf72d2"] = (
    "H and R are not height categories. In the inventory field they denote the kind of record: H for Hors rue, meaning "
    "off-street, and R for arbre de Rue, meaning a street tree.",
    [(DICT, "dictionary.pdf, Invent field", "Invent is the type of tree inventoried, H for Hors rue and R for arbre de Rue"),
     (CUR, "current.csv, column INV_TYPE", "only the two values H and R occur, with counts 116,876 and 219,419")])

A["73266d38-1194-4260-9a05-5cd77e0cde03"] = (
    "They should be kept separate: 140 records have a blank DHP value, while 383 records carry a DHP of zero or below. "
    "Only the first is a missing value, so bucketing them together misstates both.",
    [(CUR, "current.csv, column DHP, blank values", "140 records are empty"),
     (CUR, "current.csv, column DHP, values at or below zero", "383 records are zero or negative"),
     (DICT, "dictionary.pdf, DHP field", "DHP is a measured trunk diameter, so a blank is not the same as a measured zero")])

A["74b88ae4-e699-4ec5-8365-c2f57953b96b"] = (
    "Yes, in this snapshot the pair does identify one row: the file has 336,295 data rows and exactly 336,295 distinct "
    "INV_TYPE and EMP_NO combinations, with no combination repeated. That is a finding about this snapshot only.",
    [(CUR, "current.csv, columns INV_TYPE and EMP_NO", "336,295 distinct combinations across 336,295 data rows, so no duplicates")])

A["7dd4a2f7-5084-4ff9-afb1-2e9d9c00ca98"] = (
    "No, subtracting is not a valid estimate of trees removed. The history holds 811,555 measurement rows over 375,064 "
    "distinct identifier pairs, while the consolidated file has 336,295 rows, so the two counts measure different "
    "things: repeated measurements inflate the history, and snapshot coverage differs between the files.",
    [(HIST, "history.csv, all rows", "811,555 measurement rows and 375,064 distinct RAD_TYPE and RAD_EMP_NO pairs"),
     (CUR, "current.csv, all rows", "336,295 data rows in the consolidated snapshot"),
     (COVER, "coverage.csv, inclusion column", "some boroughs are excluded from the unified file, so the shorter file is not a surviving subset")])

A["91aa028e-88bf-42ff-ac8c-37b7b44f2b43"] = (
    "The history file holds 811,555 measurement rows and 375,064 distinct RAD_TYPE and RAD_EMP_NO pairs. The row count "
    "cannot be called a tree count, because a tree appears once per measurement occasion, so many rows belong to the "
    "same tree.",
    [(HIST, "history.csv, all data rows", "811,555 measurements"),
     (HIST, "history.csv, distinct RAD_TYPE and RAD_EMP_NO", "375,064 distinct identifier pairs"),
     (DICT, "dictionary.pdf, DHP field", "DHP records the date of the last diameter measurement, so one tree can hold several measurement rows")])

A["ab426c4d-94cd-439b-ad31-e633554ba83d"] = (
    "876 history measurements have a DHP value at or below zero. That does not tell us how many dead trees there were: "
    "a non-positive diameter is a recorded value in a measurement series, and the file carries no mortality or "
    "condition field to support a death count.",
    [(HIST, "history.csv, column RAD_DHP, values at or below zero", "876 measurements"),
     (DICT, "dictionary.pdf, DHP field", "DHP is a trunk diameter measurement at breast height, with no condition or mortality attribute")])

A["cd09af7f-4610-459d-9c99-324121cba342"] = (
    "No, DHP is not the height of the tree. The dictionary defines it as the trunk diameter measured at breast height, "
    "which it states is 1.4 m above the highest ground level, so the 1.4 m you saw is the height at which the diameter "
    "is measured, not the height of the tree.",
    [(DICT, "dictionary.pdf, DHP field",
      "DHP is the trunk diameter measured at breast height, equivalent to 1.4 m from the highest ground level")])

A["be4f604e-7c6a-44d9-ab57-cfe0c00a2139"] = (
    "The 2022 file lists 22 buildings, the 2023 file 22 and the 2025 file 42, and 22 buildings appear in all three "
    "snapshots, so the 2025 snapshot adds 20 names. Those extra entries cannot be called newly built council "
    "properties: a building appearing in a certificate snapshot shows that it holds a certificate in that snapshot, "
    "not that it was constructed then.",
    [(C22, "certificates-2022.csv, all rows", "22 buildings"),
     (C23, "certificates-2023.csv, all rows", "22 buildings"),
     (C25, "certificates-2025.csv, all rows", "42 buildings, and the 22 names present in 2022 and 2023 all appear here"),
     (AN, "Analysis.md, opening paragraph", "building names are exact unique strings within each supplied snapshot, and a live certificate must not be substituted for a historical row")])

A["1f485499-dc32-4bff-af25-19fbe1592e36"] = (
    "No. The two GeoJSON files carry 22 and 42 features respectively, but not one feature in either file has a "
    "geometry object, so there are no coordinates to place them on a map. The attributes are present; the locational "
    "part is not.",
    [(G22, "certificates-2022.geojson, features array", "22 features and none with a geometry"),
     (G25, "certificates-2025.geojson, features array", "42 features and none with a geometry"),
     (CMETA, "certificate-metadata.json, result section", "the supplied metadata describes a tabular export rather than a mapped layer")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\mtl\answers_mtl.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_mtl.json")
