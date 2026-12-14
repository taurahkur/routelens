"""Answers for the monthly table, certificate snapshots, DLR and DCC inventories."""
import json

MONTHLY = "SRC_1ca120860499"
AN = "SRC_965feae5515b"
META = "SRC_b12998e7aab5"
C22 = "SRC_7001d790487c"
C23 = "SRC_132890ec7ad3"
C25 = "SRC_cbb06cd08102"
DLR = "SRC_3670aa7c7878"
DLRM = "SRC_2c9766a7c172"
DCC = "SRC_a9426f7d7b10"
DCCM = "SRC_9478c20ac637"
ANAL = "SRC_36c9e32d5795"

A = {}

# ---------------- monthly table ----------------
A["06ac27b3-c6e6-4a34-a4bb-8bb0fca5fb19"] = (
    "Yes, this CSV does contain a full 2008 column: all 12 months are populated and they total 5,292,351, matching the "
    "Totals row. The catalogue statement about monthly readings from November 2009 and this table are different "
    "vintages of the same series, and the cause of the date difference is not stated in the supplied material, so I "
    "will not guess it.",
    [(MONTHLY, "historic-monthly.csv, column 2008, rows January to December", "12 populated months totalling 5,292,351"),
     (MONTHLY, "historic-monthly.csv, Totals row", "the 2008 total is repeated as 5292351, matching the monthly sum")])

A["08632a10-8d56-4220-90d1-dafbf2c1c615"] = (
    "Adding the twelve 2010 months gives 5,785,469, which agrees exactly with the 5,785,469 in the Totals row, so the "
    "old table's 2010 total is internally consistent.",
    [(MONTHLY, "historic-monthly.csv, column 2010, rows January to December", "the twelve monthly values sum to 5,785,469"),
     (MONTHLY, "historic-monthly.csv, Totals row, column 2010", "the stored total is 5785469, identical to the recomputed sum")])

A["0946babd-9f63-4e6c-94d4-d0fc7e8f6a36"] = (
    "No, the peak moved. In 2009 the highest month was October at 594,067, while in 2010 the highest month was July at "
    "532,181, so the annual peak shifted from autumn to midsummer between the two years.",
    [(MONTHLY, "historic-monthly.csv, column 2009, month October", "594,067 is the highest 2009 monthly value"),
     (MONTHLY, "historic-monthly.csv, column 2010, month July", "532,181 is the highest 2010 monthly value")])

A["5368dab4-9404-4eca-84bc-0d772128861a"] = (
    "No. The table gives bare monthly numbers with no stated unit, no energy carrier and no reporting boundary, and it "
    "carries no emission factor. Before any conversion to tonnes of CO2 you would need at least the unit of the "
    "figures, whether they are metered energy or something else, which fuel or grid mix applies, a dated emission "
    "factor with its source, and the organisational and time boundary the totals cover.",
    [(MONTHLY, "historic-monthly.csv, header row", "the columns are only the years 2008 to 2011 with no unit row"),
     (MONTHLY, "historic-monthly.csv, Totals row", "totals are bare numbers with no unit and no carrier label"),
     (AN, "Analysis.md, paragraph on proxies", "do not infer missing units, fuel breakdowns or field definitions from a file extension or title")])

A["e19d4f2f-f0bc-40c2-a14d-536a6180af31"] = (
    "The 2011 column has only 4 populated months, January to April, and May through December are blank. Its sum of "
    "1,760,368 covers four months and must not be reported as a full-year reduction against the complete 2010 total of "
    "5,785,469, because that would compare four months with twelve.",
    [(MONTHLY, "historic-monthly.csv, column 2011, rows January to April", "four populated values totalling 1,760,368"),
     (MONTHLY, "historic-monthly.csv, column 2011, rows May to December", "eight blank cells, so the year is incomplete"),
     (MONTHLY, "historic-monthly.csv, Totals row, column 2011", "the total cell for 2011 is empty, confirming the year is incomplete")])

A["e55936f2-2a19-4bb9-8b3b-98dd0e9406dd"] = (
    "January to April 2010 totals 1,888,208 and January to April 2011 totals 1,760,368, a change of -6.77 per cent "
    "relative to 2010. Comparing like months removes the incompleteness of the 2011 column.",
    [(MONTHLY, "historic-monthly.csv, column 2010, January to April", "the four values sum to 1,888,208"),
     (MONTHLY, "historic-monthly.csv, column 2011, January to April", "the four values sum to 1,760,368"),
     (AN, "Analysis.md, paragraph on percentage change", "percentage change uses the earlier stated period as denominator")])

# ---------------- certificates ----------------
A["b7a5258c-89bc-4de3-8e19-5537a73b5ee9"] = (
    "Civic Offices has the larger annualised heating proxy. In the 2025 snapshot Coolock Swimming Pool has the top "
    "heating intensity at 1092.73 kWh/m2/year over 782 m2, giving 854,514.86 kWh/year, while Civic Offices has a much "
    "lower intensity of 83.13 kWh/m2/year but over 40,862 m2, giving 3,396,858.06 kWh/year. Intensity ranks Coolock "
    "first; total annual heating ranks Civic Offices about four times higher.",
    [(C25, "certificates-2025.csv, row 'Coolock Swimming Pool'",
      "Heating kWh/m2/yr 1092.73 and Total m2 782, so the annual proxy is 854,514.86 kWh/year"),
     (C25, "certificates-2025.csv, row 'Civic Offices'",
      "Heating kWh/m2/yr 83.13 and Total m2 40862, so the annual proxy is 3,396,858.06 kWh/year"),
     (AN, "Analysis.md, paragraph on annualised energy proxies",
      "multiply the listed floor area by the listed intensity, and a floor-area-weighted mean differs from a simple mean")])

A["fed8e8e3-8121-471d-8eb7-3cdfbf2c979f"] = (
    "Civic Offices carries ID 935 in the 2022 snapshot, ID 852 in the 2023 snapshot and ID 935 again in the 2025 "
    "snapshot. The join is wrong because the ID is not a stable building key: it changes between snapshots, so joining "
    "on ID cannot pair the same building across years and instead attaches whichever row happens to share that "
    "snapshot-local number. Civic Offices should be tracked by its Building name, which the guidance states is an "
    "exact unique string within each snapshot.",
    [(C22, "certificates-2022.csv, row 'Civic Offices'", "ID 935"),
     (C23, "certificates-2023.csv, row 'Civic Offices'", "ID 852, so the identifier changed between 2022 and 2023"),
     (C25, "certificates-2025.csv, row 'Civic Offices'", "ID 935 again, while no row with ID 852 exists in this snapshot"),
     (AN, "Analysis.md, opening paragraph", "building names are exact unique strings within each supplied certificate snapshot")])

# ---------------- DLR ----------------
A["1f776d8e-f5a9-4305-9eac-40821f7c4ce3"] = (
    "For Tree_code 607 the record stores Act_height 15, Height 4 and Age 0. Age 0 does not establish that the tree was "
    "newly planted this year: the supplied material gives no dictionary for the Age field, so 0 is an undocumented "
    "code value and cannot be read as a planting year.",
    [(DLR, "DLR.json, record Tree_code 607", "Act_height 15, Height 4, Age 0, Common_nam 'Cypress spp'"),
     (ANAL, "Analysis.md, paragraph on DLR raw Act_height summaries",
      "report the recorded numerical statistic without inventing unit conversions or undocumented class-code meanings")])

A["305d78ae-c44e-4100-9629-82f6e03fa1e8"] = (
    "The stored maximum Act_height is 89, attained by Tree_code 194608 and Tree_code 205204, both recorded as "
    "Small-leaved Lime and Lime spp with Height 5. It should not be silently changed to 8.9: the value is the source "
    "record, the decimal point is not implied anywhere in the supplied files, and rewriting it would fabricate data.",
    [(DLR, "DLR.json, column Act_height, maximum value", "89, held by two records"),
     (DLR, "DLR.json, records Tree_code 194608 and 205204",
      "both have Act_height 89 with Height code 5 and lime species labels"),
     (ANAL, "Analysis.md, paragraph on DLR raw Act_height summaries",
      "use every matching numeric value and report the recorded numerical statistic without inventing conversions")])

A["5c2a53c3-11cf-47c5-ac1d-c345cc0d7f1f"] = (
    "Removing exactly those three Common_nam values removes 118 Stump records, 40 Vacant tree pit records and 8 "
    "Unknown - Dead records, 166 in total, leaving 16,069 records. That remainder is not a verified living-tree census: "
    "the exclusion screen only removes three named categories and does not certify that everything left is alive.",
    [(DLR, "DLR.json, column Common_nam", "Stump 118, Vacant tree pit 40 and Unknown - Dead 8, so 166 removed"),
     (DLR, "DLR.json, all records", "16,235 records less 166 leaves 16,069"),
     (ANAL, "Analysis.md, paragraph on the explicit DLR exclusion screen",
      "the screen removes only those three exact values and does not certify the remaining records")])

A["78088205-9547-4e76-acae-a70afc6e0b5a"] = (
    "No. Tree_code 607 carries Tree_locn 'Back Garden of neighbouring hse', which places it on private land. Appearing "
    "in the council's inventory records that the council holds the record, not that it owns the land or that the public "
    "may enter it.",
    [(DLR, "DLR.json, record Tree_code 607, column Tree_locn", "'Back Garden of neighbouring hse'"),
     (DLRM, "DLR_metadata.json, result section", "the file is a data export describing inventory records rather than a land-ownership register"),
     (ANAL, "Analysis.md, opening paragraph",
      "the files are selected historic inventory resources, not an asserted current census of all living trees")])

A["9310d50e-6908-47a0-91ec-bb2cd3223b6f"] = (
    "Yes, that is possible: 359 DLR records hold Act_height 0, and 264 of them have a Common_nam other than Stump. So a "
    "zero Act_height is not confined to stumps and must not be read as proof of a stump.",
    [(DLR, "DLR.json, column Act_height equal to 0", "359 records"),
     (DLR, "DLR.json, records with Act_height 0 and Common_nam other than Stump", "264 records"),
     (ANAL, "Analysis.md, paragraph on DLR raw Act_height summaries", "use every matching numeric value, including zero")])

A["d52e8a63-fdd4-458c-b672-162f4b3f2b4b"] = (
    "Yes, they retain different rows: Height greater than zero holds 16,139 records while Act_height greater than zero "
    "holds only 15,876, a difference of 263. The two columns are not interchangeable, Height being a coded band and "
    "Act_height a measured value.",
    [(DLR, "DLR.json, column Height greater than 0", "16,139 records"),
     (DLR, "DLR.json, column Act_height greater than 0", "15,876 records, 263 fewer"),
     (ANAL, "Analysis.md, paragraph on DLR raw Act_height summaries", "Height and Act_height are separate fields and must not be treated as interchangeable")])

A["f5bf4d23-d35d-41e5-ad96-a32ba035d284"] = (
    "There are 743 records with Height code 4, and their raw Act_height runs from 15 to 19.5. That does not support "
    "reading the code as a four-metre measurement; the code is a band label, and the measured values under it sit "
    "between fifteen and nineteen and a half.",
    [(DLR, "DLR.json, records with Height equal to 4", "743 records"),
     (DLR, "DLR.json, Act_height across those 743 records", "minimum 15 and maximum 19.5"),
     (ANAL, "Analysis.md, paragraph on DLR raw Act_height summaries",
      "report recorded numerical statistics without inventing unit conversions or class-code meanings")])

# ---------------- DCC ----------------
A["04bdf36c-3bd6-4168-8f92-bfc7846e0d9f"] = (
    "1,122 DCC records are marked Poor. That is 7.03 per cent of all 15,962 rows, or 7.47 per cent of the 15,015 rows "
    "that have a recorded condition, since 947 rows leave the condition empty.",
    [(DCC, "DCC.json, column Condition, value 'Poor (Low Vitality/Extensive Defects)'", "1,122 records"),
     (DCC, "DCC.json, all records", "15,962 rows in total, of which 15,015 carry a condition, so 947 are empty"),
     (ANAL, "Analysis.md, paragraph on null-only checks", "a null-only check differs from a trim-aware missing-text check")])

A["6d57ac5d-6dba-43e9-a83a-57a659773b9f"] = (
    "30 DCC records are Ancient and 120 are Over Mature. Those labels cannot be averaged into an average age in years, "
    "because they are categorical lifespan classes rather than numbers, and the supplied material gives no years for "
    "each class.",
    [(DCC, "DCC.json, column Age, value 'Ancient (Ruin)'", "30 records"),
     (DCC, "DCC.json, column Age, value 'Over Mature (In natural decline)'", "120 records"),
     (ANAL, "Analysis.md, paragraph on categorical preservation", "preserve source categories rather than inventing numeric values")])

A["7b96f9b6-3662-4fad-8181-8023c7ba8517"] = (
    "949 Poor records have no tall height band, because they carry no height band at all or one of the shorter bands. "
    "The tall-height screen must not treat them as measured zero-height trees: an absent band is an unknown height, "
    "not a measurement of zero.",
    [(DCC, "DCC.json, columns Condition and Height", "949 of the 1,122 Poor records fall outside the tall bands"),
     (DCC, "DCC.json, column Height, distinct values", "1,029 records have no band at all"),
     (ANAL, "Analysis.md, paragraph on the Poor-and-tall screening rule",
      "a record with unknown height does not satisfy a known height-band criterion and is not a measured zero")])

A["a40b495c-d7c6-4594-a4e0-961bc5003541"] = (
    "185 DCC records are marked Dead and 17 are marked Stump. They are separate categories and must be reported "
    "separately.",
    [(DCC, "DCC.json, column Condition, value 'Dead'", "185 records"),
     (DCC, "DCC.json, column Condition, value 'Stump'", "17 records"),
     (ANAL, "Analysis.md, paragraph on preserving categories", "preserve source categories rather than merging distinct ones")])

A["a70e1b34-08a7-4963-9ca2-3377924bd9da"] = (
    "3,648 DCC records have a Species value starting with Acer followed by a space. 259 of them are Poor, which is 7.10 "
    "per cent of that group.",
    [(DCC, "DCC.json, column Species, values beginning 'Acer '", "3,648 records"),
     (DCC, "DCC.json, those records with Condition 'Poor (Low Vitality/Extensive Defects)'", "259 records, i.e. 7.10%"),
     (ANAL, "Analysis.md, paragraph on text checks", "blank text means empty after removing ordinary leading and trailing spaces")])

A["b9f0f184-8568-4b98-96f7-ae0bb4133841"] = (
    "173 DCC records qualify under the Poor-and-tall screen, which requires Condition exactly 'Poor (Low "
    "Vitality/Extensive Defects)', Height in 15 to 20m, 20 to 25m or Over 25m, and excludes Species exactly 'Suitable "
    "Planting Location'. All 173 of them have nonblank Street text, so the full set is available for a follow-up.",
    [(DCC, "DCC.json, columns Condition, Height and Species filtered on the stated screen", "173 qualifying records"),
     (DCC, "DCC.json, column Street across those 173 records", "all 173 have nonblank Street text"),
     (ANAL, "Analysis.md, paragraph on the Poor-and-tall screening rule",
      "the screen is an organiser-defined inspection screen, not a diagnosis")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\trees\answers_trees.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_trees.json")
