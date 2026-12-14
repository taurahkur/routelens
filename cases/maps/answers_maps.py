"""Answers for the 1886 Sanborn Tombstone map questions."""
import json

AN = "SRC_6bc0da1d4d44"
S1 = "SRC_78ae4e9d8616"
S2 = "SRC_cd7894632d0a"
GUIDE = "SRC_8a48d73d425b"

A = {}

A["0f22c57c-6c9e-4237-b4d1-e72411f4bdc7"] = (
    "In block L on sheet 2 the structure labelled FIRE ENG. HO. is drawn in the brown walling tint that the KEY "
    "assigns to adobe, its storey box reads 1, so it is a single-storey building, and its roof symbol is the small "
    "circle, which the KEY reads as a slate or tin roof. A hydrant marked HYD. stands immediately north of it on the "
    "block line.",
    [(S1, "sheet 1, REF / KEY block, colour list",
      "yellow is frame, red is brick, blue is stone, grey is iron, brown is adobe and green is specials, with a circle marking a slate or tin roof"),
     (S2, "sheet 2, block L, structure labelled 'FIRE ENG. HO.'",
      "brown adobe fill, storey number 1 and a circular roof symbol, with a hydrant marked HYD. to its north")])

A["117d1775-5e21-4216-be9f-93051de19297"] = (
    "The Stage is marked 2 storeys while the Theatre is marked 1½ storeys, so they differ and cannot both be labelled "
    "two-storey. They are parts of the same Scheffelin Hall frontage on Fremont Street, but the map gives each part its "
    "own storey figure.",
    [(S2, "sheet 2, block 32, 'Stage.' structure", "storey number 2"),
     (S2, "sheet 2, block 32, 'THEATRE' structure and its north edge", "storey number 1½, with the label SCHEFFELIN HALL. along the Fremont frontage")])

A["42ba3d19-558b-47b3-a615-4b305f8b8a34"] = (
    "The map states that streets are not paved and that the sidewalks are board sidewalks, so the streets should be "
    "described as unpaved and only the sidewalks as boarded; the two should not both be called paved.",
    [(S1, "sheet 1, FIRE DEPARTMENT note", "'Streets not paved. Board Sidewalks.'")])

A["4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95"] = (
    "There are five Miners Cabins, lettered A, B, C, D and E, lined up beside the fire-engine house in block L. Their "
    "yellow fill marks frame construction per the KEY, and the marking 1 X means one storey with a shingle roof, since "
    "X is the KEY's shingle-roof symbol; it is not an indication that the cabins are closed.",
    [(S2, "sheet 2, block L, 'MINER'S CABINS' A to E", "five cabins lettered A, B, C, D and E with yellow fill and the marking 1 X"),
     (S1, "sheet 1, REF / KEY block",
      "X is the shingle roof symbol, and yellow denotes frame rather than any occupancy or closure status")])

A["6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9"] = (
    "The index places Arizona Brewery on sheet 2, so the sheet to read is supplied, but its fill and its position "
    "relative to Fifth and Allen cannot be stated from the labels that can be read at full resolution on this copy: "
    "the blocks bounding Fremont, Allen, Fourth and Fifth carry dwelling, office, saloon and store labels rather than "
    "the brewery. The site therefore needs to be located from the brewery label on the sheet itself before its wall "
    "colour class and corner are reported.",
    [(S1, "sheet 1, INDEX, SPECIALS column", "Arizona Brewery is indexed to sheet 2"),
     (S2, "sheet 2, blocks 18, 19 and 33",
      "the legible structure labels in these blocks are dwellings, offices, saloons and stores, with no Arizona Brewery label")])

A["70af7ec3-d8d2-4410-93b9-03db53278e24"] = (
    "Green does not mean vegetation. In this KEY green is the colour for SPECIALS, a category of notable buildings, so "
    "counting green-filled footprints would count special buildings and could never give park or tree-cover totals. "
    "The KEY has no vegetation category at all.",
    [(S1, "sheet 1, REF / KEY block, colour list", "green is assigned to SPECIALS, alongside yellow frame, red brick, blue stone, grey iron and brown adobe"),
     (S1, "sheet 1, REF / KEY block, complete legend", "no colour or symbol in the KEY denotes vegetation, park or canopy")])

A["82d74f9a-8a44-44ee-8e9f-c20bd3adec1d"] = (
    "No. Uncoloured ground on an 1886 fire-insurance plan records that no structure was mapped there; it says nothing "
    "about access, ownership or whether a present-day pedestrian may cross it, and the source guidance states that a "
    "mapped use is not current condition, ownership or legal access.",
    [(AN, "Analysis.md, opening paragraph",
      "a symbol or mapped use is not current condition, ownership, legal access or an energy or vegetation measurement"),
     (GUIDE, "SourceGuide.md, paragraph on coverage", "geographic and factual coverage is historical and partial")])

A["91da2fe8-0d17-47f2-b7de-e9abf8e419a7"] = (
    "Use July 1886. The title block states July 1886 and the scale line reads 50 ft to an inch; the 1885 in the imprint "
    "is the copyright line, which is earlier than the edition date, so the month and year for the briefing is July 1886.",
    [(S1, "sheet 1, title block, edition date", "July 1886"),
     (S1, "sheet 1, imprint line under the title", "the copyright line carries 1885, which is a copyright year rather than the edition date"),
     (GUIDE, "SourceGuide.md, opening paragraph", "the original work is the Sanborn Map and Publishing Company plan of Tombstone, July 1886")])

A["968e0e92-15e1-461d-a408-121e6adfb525"] = (
    "At the stated scale of 50 feet to an inch, 1.6 inches on the original printed map represents 1.6 x 50 = 80 feet, "
    "which is 80 x 0.3048 = 24.3840 metres. Measuring 1.6 inches on a resized screen image would not carry the same "
    "guarantee, because the screen scale is not the printed scale and resizing changes the distance measured.",
    [(S1, "sheet 1, title block, scale", "SCALE, 50 FT. TO AN INCH"),
     (AN, "Analysis.md, paragraph on the scale exercise",
      "the exercise assumes 1.6 inches measured on the original printed map at its own stated scale, not physical inches on a resized display, and uses 1 international foot = 0.3048 metres exactly")])

A["96b19d08-10d6-405c-8ff5-de30bf6d6aff"] = (
    "The water note describes the Huachuca Water Co's works: a reservoir 26 miles away and 1800 feet above Allen "
    "Street, water conveyed in 7-inch pipes to the town limits, and 55 hydrants. The City Water Works Co's pipes are "
    "stated to be for family use only, so they are not part of the same stated fire-service provision.",
    [(S1, "sheet 1, WATER FACILITIES note",
      "Huachuca Water Co's works, reservoir 26 miles from and 1800 feet above Allen Street, water conveyed in 7 inch pipes to town limits, 55 hydrants"),
     (S1, "sheet 1, line following the water facilities note", "the City Water Works Co's pipe is stated to be for family use only")])

A["997501b5-df7f-4ded-811c-25db89dd17f0"] = (
    "They are in the same block, not on opposite sides of Allen Street. Both Pioneer Livery and the Occidental Hotel "
    "sit in block 4, which is bounded by Fourth Street on the west, Fifth Street on the east, Allen Street on the north "
    "and Tough-nut Street on the south, with the Occidental Hotel on the Allen Street frontage.",
    [(S2, "sheet 2, block 4", "contains both the OCCIDENTAL HOTEL label on the Allen Street frontage and the PIONEER LIVERY label inside the block"),
     (S2, "sheet 2, street labels around block 4", "the block is bounded by 4TH ST, 5TH ST, ALLEN and TOUGH-NUT")])

A["bc3e5a83-1ea9-47b2-991e-bcc8f35baec7"] = (
    "The index sends City Hall to sheet 3, Pioneer Livery to sheet 2 and Tombstone Gas Works to sheet 1. Only Pioneer "
    "Livery and Tombstone Gas Works can be inspected in the two supplied detail sheets, because the packet provides "
    "sheets 1 and 2 only; City Hall on sheet 3 is outside the supplied coverage.",
    [(S1, "sheet 1, INDEX, SPECIALS column", "City Hall is indexed to sheet 3, Pioneer Livery to sheet 2 and Tombstone Gas Works to sheet 1"),
     (GUIDE, "SourceGuide.md, opening paragraph", "the original edition has four sheets, and this packet provides only the first two")])

A["c1c9e15a-af5b-4305-8df0-86bf5af010a1"] = (
    "On Fremont Street the sheet shows two company-specific mains: an H.W. Co. 6-inch main from 1st to 9th Street, and "
    "a C.W. Co. 4-inch main, so the two sizes are 6 inches and 4 inches. That is not necessarily inconsistent with the "
    "7 inches in the supply note, because the note describes the Huachuca Water Co's supply pipes reaching the town "
    "limits, whereas the sheet annotates the in-town distribution mains of the two companies.",
    [(S2, "sheet 2, Fremont Street annotation", "H.W. CO. 6\" MAIN 1ST TO 9TH ST."),
     (S2, "sheet 2, Fremont Street frontage at blocks 18 and 19", "C.W. CO. 4\" MAIN"),
     (S1, "sheet 1, WATER FACILITIES note", "the Huachuca Water Co conveys water in 7 inch pipes to the town limits")])

A["cd37a3a8-824a-4e72-8d72-7c329b68a6e6"] = (
    "The fire note gives 2000 feet of hose and 4 independent hose carts, so an even split is 2000 / 4 = 500 feet per "
    "cart, which is 500 x 0.3048 = 152.4000 metres. This is the hypothetical equal split the exercise asks for, not the "
    "actual historical distribution.",
    [(S1, "sheet 1, FIRE DEPARTMENT note", "4 Independent Hose Carts and 2000 ft. of 2½ in. Hose"),
     (AN, "Analysis.md, paragraph on the equal-hose exercise",
      "the equal-hose exercise is explicitly hypothetical and divides the historical note's total hose length evenly across its stated independent hose carts")])

A["dc0d0f68-8574-4db3-8abc-3d00abe65431"] = (
    "The asterisks mean that only one side of the street is shown on that sheet, so neither entry promises that both "
    "sides of Fourth Street appear there. The note under the index states the convention explicitly.",
    [(S1, "sheet 1, INDEX, note under the street list", "'* Indicates only one side of Street shown.'"),
     (S1, "sheet 1, INDEX, STREETS column, Fourth Street", "Fourth is listed twice, Tough-nut to Safford, both marked with an asterisk and pointing to sheets 2 and 3")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\maps\answers_maps.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_maps.json")
