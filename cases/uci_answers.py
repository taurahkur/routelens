"""Answers for the 8 UCI ENB2012 (energy efficiency) cases — 24 questions."""
import json, csv

WB, CSVF, META, GUIDE = "SRC_5d3e57420268", "SRC_a08b15340994", "SRC_584fe4da9221", "SRC_ef090e9a42da"
A = {}

A["4d96b5e9"] = ("The orientation field X6 takes the integer codes 2, 3, 4 and 5 in this workbook. The supplied catalogue does not say which code means north: "
    "it describes X6 only as 'Orientation' with no units and no code legend, so a compass meaning must not be added.",
    [(WB, "Sheet Φύλλο1, column F (X6), rows 2-769", "the distinct values are 2, 3, 4 and 5"),
     (META, "data.variables[5] name X6", "description is 'Orientation', units null, no code legend supplied"),
     (GUIDE, "SourceGuide.txt, paragraph on the frozen UCI metadata", "use supplied codes without adding an unprovided compass legend")])

A["5681338e"] = ("Holding the seven other features fixed and grouping by X6 gives 192 matched groups, and every group has exactly 4 records covering all four orientations "
    "2, 3, 4 and 5. So each design configuration is replicated once per orientation with no gaps.",
    [(WB, "Sheet Φύλλο1, rows 2-769", "grouping on X1..X5, X7, X8 yields 192 groups, each containing X6 = 2, 3, 4, 5 exactly once")])

A["78c765f9"] = ("No, all 24 pairs are not present. Only 16 distinct (X7, X8) pairs occur: the four glazing areas 0, 0.1, 0.25 and 0.4 combined with distributions 1 to 5 give 20 combinations, "
    "but the pair (0, 0) also occurs, so the realised grid is 1 + 15 = 16 pairs. Distribution code 0 occurs only when glazing area X7 = 0: all 48 records with X8 = 0 have X7 = 0, "
    "and no other X7 value is combined with X8 = 0.",
    [(WB, "Sheet Φύλλο1, columns G (X7) and H (X8), rows 2-769", "16 distinct (X7, X8) pairs; all 48 rows with X8 = 0 have X7 = 0"),
     (META, "data.num_instances and data.variables[6..7]", "the catalogue reports 768 samples but no complete factorial design")])

A["9c6c053b"] = ("For worksheet row 2, X4 = 110.25 and X2 = 514.5, so X4 is 21.43 percent of X2. X3 + X4 = 294 + 110.25 = 404.25, which is 110.25 below X2 = 514.5 in the native numeric values "
    "(that gap equals X4 itself, consistent with X2 = X3 + 2 x X4).",
    [(WB, "Sheet Φύλλο1, row 2, cells B2 (X2), C2 (X3), D2 (X4)", "514.5, 294, 110.25; 110.25/514.5 = 21.43% and 514.5 - 404.25 = 110.25")])

A["a917ea1a"] = ("The identity X2 = X3 + 2 x X4 holds in every one of the 768 configurations: zero rows violate it, at native precision and with no rounding tolerance needed.",
    [(WB, "Sheet Φύλλο1, columns B, C and D, rows 2-769", "0 rows where |X2 - (X3 + 2*X4)| > 1e-9")])

A["b31a0aa5"] = ("Each compactness value X1 maps to exactly one surface area X2: the 12 X1 values 0.62 to 0.98 correspond one-to-one with the 12 X2 values 808.5 down to 514.5. "
    "So the table gives one distinct X2 per X1, and it does not let us vary compactness while holding X2 fixed. Compactness and surface area are perfectly collinear here, "
    "so a compactness-only effect cannot be isolated from this data.",
    [(WB, "Sheet Φύλλο1, columns A (X1) and B (X2), rows 2-769", "each of the 12 X1 values appears with exactly one X2 value, giving a 1:1 mapping")])

A["094b1a00"] = ("At X1 = 0.98 and X6 = 2 the mean Y1 is 15.55 for X7 = 0 and 24.38 for X7 = 0.10. This is not a matched comparison on glazing distribution: with X7 = 0 only one distribution "
    "is recorded (X8 = 0, a single record), while X7 = 0.10 is averaged over five distributions X8 = 1 to 5, so the glazing-distribution setting is not held constant across the two sides.",
    [(WB, "Sheet Φύλλο1, row 2 (X7=0, X8=0) and rows 50/98/146/194/242 (X7=0.1, X8=1..5), column I (Y1)",
      "X7=0 gives one record with Y1 = 15.55; X7=0.1 gives five records whose mean is 24.376, i.e. 24.38")])

A["24e7193a"] = ("For X1 = 0.74, X6 = 2 and X7 = 0.40, the smallest Y2 is 16.08 and it is achieved by distribution setting X8 = 3. There are no ties: the other settings give 16.94 (X8=1), "
    "16.43 (X8=2), 16.61 (X8=4) and 16.69 (X8=5).",
    [(WB, "Sheet Φύλλο1, rows 530-674 pattern for X1=0.74/X6=2/X7=0.40, columns H (X8) and J (Y2)",
      "Y2 by X8: 1 -> 16.94, 2 -> 16.43, 3 -> 16.08, 4 -> 16.61, 5 -> 16.69; minimum 16.08 at X8 = 3")])

A["4bae11fa"] = ("With X1 = 0.74, X6 = 2 and X8 = 1, Y1 is 10.36 when X7 = 0.10 and 14.52 when X7 = 0.40. That is an increase of 4.16, which is 40.15 percent relative to the X7 = 0.10 configuration.",
    [(WB, "Sheet Φύλλο1, rows for X1=0.74/X6=2/X8=1 with X7=0.1 and X7=0.4, column I (Y1)",
      "Y1 = 10.36 at X7 = 0.10 and 14.52 at X7 = 0.40; +4.16 = +40.15%")])

A["6c3d4728"] = ("Worksheet row 26 has Y1 = 6.07 and Y2 = 10.90; row 28 has Y1 = 6.01 and Y2 = 10.94. Under the hypothetical score aY1 + (1-a)Y2 with lower preferred, they tie at a = 0.40, "
    "where both score 8.97. On the Y2-only side (a = 0) row 26 is preferred at 10.90 versus 10.94, and on the Y1-only side (a = 1) row 28 is preferred at 6.01 versus 6.07.",
    [(WB, "Sheet Φύλλο1, rows 26 and 28, columns I (Y1) and J (Y2)", "row26 Y1=6.07 Y2=10.90; row28 Y1=6.01 Y2=10.94; tie at a = 0.10a = 0.04 -> a = 0.40, score 8.968")])

A["7d20894b"] = ("Only two configurations satisfy Y2 <= 11: worksheet row 26 (Y2 = 10.90) and row 28 (Y2 = 10.94). Among them the smallest Y1 is row 28, with Y1 = 6.01 and Y2 = 10.94.",
    [(WB, "Sheet Φύλλο1, column J (Y2) filtered to <= 11, then column I (Y1)", "two qualifying rows 26 and 28; minimum Y1 = 6.01 at row 28")])

A["f41b77bf"] = ("Exactly two configurations are Pareto-optimal when minimising both responses: worksheet row 28 with (Y1, Y2) = (6.01, 10.94) for the lowest heating load, and "
    "worksheet row 26 with (Y1, Y2) = (6.07, 10.90) for the lowest cooling load. The other 766 rows are all dominated.",
    [(WB, "Sheet Φύλλο1, columns I (Y1) and J (Y2), rows 2-769", "only rows 28 (6.01, 10.94) and 26 (6.07, 10.90) are non-dominated; 766 rows are dominated")])

A["53989afc"] = ("For X1 = 0.98, X7 = 0.40 and X8 = 1 the four orientations give Y1 = 32.26 (X6=2), 32.26 (X6=3), 32.49 (X6=4) and 32.53 (X6=5), "
    "so the spread between the largest and smallest Y1 is 0.27.",
    [(WB, "Sheet Φύλλο1, the four rows with X1=0.98, X7=0.4, X8=1, columns F (X6) and I (Y1)",
      "Y1 values 32.26, 32.26, 32.49, 32.53; max - min = 32.53 - 32.26 = 0.27")])

A["5d8c502c"] = ("With S = (Y1 + Y2) / 2 the scores are 32.815 (X6=2), 32.800 (X6=3), 32.660 (X6=4) and 32.785 (X6=5). Orientation code 4 minimises S at 32.66, "
    "and there are no ties.",
    [(WB, "Sheet Φύλλο1, the four rows with X1=0.98, X7=0.4, X8=1, columns F, I and J",
      "S by X6: 2 -> 32.815, 3 -> 32.80, 4 -> 32.66, 5 -> 32.785; unique minimum at X6 = 4")])

A["70c7007e"] = ("For X1 = 0.74, X7 = 0 and X8 = 0, the lowest Y1 belongs to orientation code 4 with Y1 = 6.01, and the lowest Y2 belongs to orientation code 2 with Y2 = 10.90. "
    "These are supplied integer codes, not compass directions.",
    [(WB, "Sheet Φύλλο1, rows 26-29, columns F (X6), I (Y1) and J (Y2)",
      "Y1 by X6: 2 -> 6.07, 3 -> 6.05, 4 -> 6.01, 5 -> 6.04; Y2 by X6: 2 -> 10.90, 3 -> 11.19, 4 -> 10.94, 5 -> 11.17")])

A["1dcc2703"] = ("Joining the workbook and the CSV on all eight features matches all 768 feature tuples, so the CSV is complete and one-to-one against the workbook. "
    "After that join exactly 1 Y1 cell differs by more than 1e-10, and 0 Y2 cells do.",
    [(WB, "Sheet Φύλλο1, columns A-H, rows 2-769", "768 distinct eight-feature tuples"),
     (CSVF, "data.csv, columns X1-X8", "768 distinct eight-feature tuples; all 768 join to the workbook"),
     (WB, "Sheet Φύλλο1, cell I32 and the joined CSV record", "one Y1 cell differs by more than 1e-10; no Y2 cell does")])

A["c249ed1f"] = ("Worksheet cell I32 holds Y1 = 6.366 at native precision for the feature tuple (0.71, 710.5, 269.5, 220.5, 3.5, 4, 0, 0). The CSV record with the same eight features holds "
    "Y1 = 6.37, because the CSV stores two decimals. The two differ by 0.004, and the matching Y2 is 11.29 in both files.",
    [(WB, "Sheet Φύλλο1, cell I32 (row 32 = sample 31)", "Y1 = 6.366 and Y2 = 11.29 for X1=0.71 ... X8=0"),
     (CSVF, "data.csv, the row with X1=0.71, X2=710.50, X3=269.50, X4=220.50, X5=3.50, X6=4, X7=0.00, X8=0", "Y1 = 6.37 and Y2 = 11.29; difference from I32 is 0.004")])

A["cea935a4"] = ("No. The supplied catalogue gives Y1 as 'Heating Load' and Y2 as 'Cooling Load' with units null for every variable, and the source guide explicitly says not to add an unprovided "
    "physical energy or area unit. So an 'annual kWh per square metre' label is not established by these sources; it would have to be brought in from outside literature.",
    [(META, "data.variables[8] and data.variables[9] (Y1, Y2)", "descriptions are Heating Load and Cooling Load with units null"),
     (GUIDE, "SourceGuide.txt, paragraph on field meanings", "use supplied codes and descriptions without adding an unprovided physical energy/area unit")])

A["3f9efa94"] = ("Summing all 768 Y1 values gives 17,131.93, but it cannot be labelled the city's annual heating consumption. Every record is one simulated design alternative for the same residential "
    "form family, so the 768 rows are alternative configurations rather than 768 real buildings; they are not a city inventory, no site or address is attached, the responses carry no stated "
    "physical energy or area unit, and the same physical form is counted many times across orientations and glazing settings.",
    [(WB, "Sheet Φύλλο1, column I (Y1), rows 2-769", "sum of the 768 Y1 values = 17131.93"),
     (META, "data.additional_info.summary", "768 samples are simulated building shapes produced with Ecotect, not measured buildings"),
     (GUIDE, "SourceGuide.txt, final data paragraph", "the data are simulation alternatives, not bills or an addressed municipal inventory")])

A["ab07606c"] = ("Mean Y1 is 13.34 for X5 = 3.5 and 31.28 for X5 = 7, and each mean rests on 384 configurations, so the two groups are equally weighted here.",
    [(WB, "Sheet Φύλλο1, columns E (X5) and I (Y1), rows 2-769", "X5 = 3.5: n = 384, mean Y1 = 13.34; X5 = 7: n = 384, mean Y1 = 31.28")])

A["bdc783c6"] = ("In 100 of the 768 supplied configurations Y1 is larger than Y2, which is 13.02 percent of the sample table.",
    [(WB, "Sheet Φύλλο1, columns I (Y1) and J (Y2), rows 2-769", "100 rows have Y1 > Y2; 100/768 = 13.02%")])

A["b4bd486a"] = ("There are no missing cells in the actual data table A2:J769: all 768 rows x 10 columns are populated. The blank rows below row 769 and the empty columns K and L are outside the data table, "
    "so they are formatting extent and must not be counted as missing observations.",
    [(WB, "Sheet Φύλλο1, range A2:J769", "0 empty cells among the 7680 data cells"),
     (WB, "Sheet Φύλλο1, sheet extent A1:L1297 and columns K:L", "rows below 769 and all of columns K:L are empty; no data values present")])

A["c40b8c03"] = ("The data sit on the worksheet named Φύλλο1 (the other two sheets, Φύλλο2 and Φύλλο3, are empty). It contains 768 nonempty samples and 10 data columns, A to J. "
    "The formatted extent of A1:L1297 is not the sample count.",
    [(WB, "Sheet Φύλλο1", "768 populated data rows (rows 2-769) and 10 populated columns (A-J); sheets Φύλλο2 and Φύλλο3 are empty"),
     (META, "data.num_instances", "the catalogue reports 768 instances, matching the populated rows")])

A["f73f91fd"] = ("Grouping by the five geometric features X1 to X5 gives 12 distinct templates, and each template holds exactly 64 configurations (4 orientations x 16 glazing area/distribution pairs = 768 rows).",
    [(WB, "Sheet Φύλλο1, columns A-E, rows 2-769", "12 distinct (X1,X2,X3,X4,X5) tuples with counts {64}")])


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
