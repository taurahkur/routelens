"""Answers for the 8 Montreal tree-snapshot questions."""
import json, csv

OUT = "SRC_18ad7d6486a3"
NOR = "SRC_ed743ed98277"
A = {}

A["0109ed59"] = ("No. There are no blank DHP values in the 7,683 Outremont rows, but a non-blank field is not a positive measurement: 3 rows carry a DHP value of zero or below, and the recorded minimum is 0.0 against a maximum of 146.0. "
    "So every row has a value, and 7,680 of them are strictly positive.",
    [(OUT, "outremont.csv, column DHP, all 7683 data rows", "0 blank values, 3 values at or below zero, minimum 0.0 and maximum 146.0")])

A["42b16149"] = ("The file is not UTF-8 in its body. Decoding as UTF-8 fails on byte 0xF4 at position 408, while the file decodes cleanly as cp1252, so it should be read as CP1252 (or as latin-1) to keep the accents: the text decodes to 'sur le cote facade' with the accents on o, e and c. "
    "The value 11,00 uses a comma as the decimal separator, so it is 11.00, not 1,100; reading the comma as a thousands separator would inflate every diameter a hundredfold.",
    [(OUT, "outremont.csv, byte 408 and the Emplacement value on the first data row", "byte 0xF4 breaks UTF-8 but decodes as CP1252 to the accented text 'sur le cote facade'"),
     (OUT, "outremont.csv, column DHP, first data row", "stored as 11,00, i.e. a French decimal comma meaning 11.00"),
     (OUT, "outremont.csv, columns Coord X and Coord Y of the first data row", "stored as 295649,90 and 5041556,82, confirming the comma decimal convention throughout")])

A["73c301d2"] = ("It cannot be done from this file. INV_TYPE is empty in all 7,683 Outremont rows, so there is no street-versus-off-street classification recorded, even though 7,682 rows carry a street name in Rue "
    "and the address column No_civique is populated.",
    [(OUT, "outremont.csv, column INV_TYPE, all 7683 data rows", "every value is empty, so no split can be derived"),
     (OUT, "outremont.csv, columns Rue and No_civique", "7682 rows carry a street name and the address field is populated, so the addresses exist but the type flag does not")])

A["c937a180"] = ("Yes, projected coordinates are still available. Zero rows have a complete Latitude/Longitude pair, while 7,679 of the 7,683 rows have complete Coord_X/Coord_Y values, so the map should be built from the projected coordinate pair "
    "instead of the empty geographic fields.",
    [(OUT, "outremont.csv, columns Latitude and Longitude, all 7683 data rows", "no row has both fields populated"),
     (OUT, "outremont.csv, columns Coord_X and Coord_Y", "7679 rows have both values populated, e.g. 295649,90 and 5041556,82")])

A["238b8e38"] = ("No. There are 155 distinct Essence_Latin labels in Montreal-Nord, but the label set is not a species list: SANS REMPLACEMENT appears on 600 rows and means no replacement rather than a taxon, and labels also include cultivar forms "
    "such as ACER PLATANOIDES 'DRUMMONDII'. A species count would need the labels cleaned of these non-taxonomic and infraspecific values.",
    [(NOR, "north.csv, column Essence_Latin, distinct values", "155 distinct non-blank labels"),
     (NOR, "north.csv, column Essence_Latin, value SANS REMPLACEMENT", "600 rows carry that label, which is not a species"),
     (NOR, "north.csv, column Essence_Latin, example value", "ACER PLATANOIDES 'DRUMMONDII' is a cultivar form of the species")])

A["458438b2"] = ("Montreal-Nord has 11,158 data rows but only 11,009 distinct Arrond/Invent/No_empl combinations, so counting rows would overcount the recorded keys. 129 combinations occur more than once and those repeated combinations "
    "account for 278 rows, so row count exceeds the distinct key count by 149.",
    [(NOR, "north.csv, columns Arrond, Invent and No_empl, all 11158 rows", "11158 rows and 11009 distinct combinations, with 129 combinations repeated across 278 rows")])

A["4997f6a7"] = ("2,320 Montreal-Nord rows have a blank DHP value. Among the 8,838 rows that do carry a value, 150 are zero or negative, leaving 8,688 strictly positive measurements.",
    [(NOR, "north.csv, column DHP, all 11158 rows", "2320 blank values, 150 values at or below zero and 8688 strictly positive")])

A["7278acdc"] = ("No. The Montreal-Nord file supplies no usable coordinates: the X and Y columns are empty in all 11,158 rows, and the file contains no bus-stop reference or transit data at all. "
    "Nearest-stop assignment would need a coordinate pair for each tree and a separate stop layer.",
    [(NOR, "north.csv, columns X and Y, all 11158 rows", "no row has X or Y populated"),
     (NOR, "north.csv, header row", "the columns are Invent, Arrond, Nom_arrond, Rue, Cote, No_Civiq, No_empl, Type_empl, X, Y, Sigle, Essence_Latin and related descriptive fields, with no stop identifier")])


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
