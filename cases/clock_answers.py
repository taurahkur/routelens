"""Answers for the 24 ElectricityLoadDiagrams questions."""
import json, csv

CSV_ID = "SRC_c895480d4a54"
META = "SRC_320634154ffe"
A = {}

A["4dbd5921"] = ("No, the two clients do not agree with the blanket statement. At the label 2012-03-25 01:15 MT_162 is 0.00 kW, consistent with the zeroed spring-forward hour, "
    "but MT_003 reports 1.74 kW at that same label, so the claim that all points are zero between 01:00 and 02:00 does not hold for every series in this file.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, row timestamp 2012-03-25 01:15:00, columns MT_003 and MT_162", "MT_003 = 1,73761946133797 and MT_162 = 0"),
     (META, "data.additional_info.summary", "publisher states values between 1:00 am and 2:00 am are zero for all points on the March time-change day")])

A["9485d254"] = ("MT_162 has 8 zero rows on 25 March 2012, but they are not confined to 01:00 up to 02:00: the zero labels are 01:00, 01:15, 01:30, 01:45, 02:00, 02:15, 02:30 and 02:45, "
    "so four of the eight zeros fall after 02:00 and the zero block actually spans 01:00 to 02:45.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows with timestamp starting 2012-03-25, column MT_162", "8 rows equal to 0 at labels 01:00, 01:15, 01:30, 01:45, 02:00, 02:15, 02:30, 02:45")])

A["a56ab945"] = ("The publisher says the October time-change day has 25 hours and that the values between 1:00 am and 2:00 am aggregate the consumption of two hours. "
    "So the repeated hour was merged into a single aggregated value rather than being recorded twice, and duplicating the supplied rows cannot recover two separate observed hour profiles: "
    "the split between the two hours is already lost, and duplication would only double-count the same aggregate.",
    [(META, "data.additional_info.summary", "October time-change day has 25 hours and values between 1:00 and 2:00 aggregate the consumption of two hours")])

A["ae4e61f8"] = ("No. Both dates carry 96 rows because the publisher keeps 96 measures per day (24*4), but that is a row-count convention, not 24 physical hours. "
    "On 25 March the spring change day has only 23 real hours and the 01:00-02:00 block is zero-filled, while on 28 October the day has 25 real hours and the 01:00-02:00 block holds two hours merged together, "
    "so the mapping from rows to elapsed quarter-hours is not one-to-one on either day.",
    [(META, "data.additional_info.summary", "all days present 96 measures (24*4) while the March day has 23 hours and the October day 25 hours"),
     (CSV_ID, "EightClients_CompletePeriod.csv, rows with timestamp starting 2012-03-25 and 2012-10-28", "both dates contain exactly 96 rows from 00:00 to 23:45")])

A["2c2bb10d"] = ("For MT_162 on 25 March 2012 the mean of all 96 reported values is 164.34 kW, while the mean after dropping every zero is 179.28 kW over the 88 remaining rows. "
    "They do not measure the same thing: the first is the mean of the reported series including eight zero-filled or zero observations, the second is the conditional mean of the non-zero readings, "
    "and the 3944.06 kWh daily energy follows from the full 96-value sum divided by 4.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows with timestamp starting 2012-03-25, column MT_162", "96 values summing to 15776.246 kW giving 3944.06 kWh; mean 164.34 kW and mean of the 88 non-zero values 179.28 kW")])

A["4e8a831e"] = ("No. A lower total on the rows labelled 18 June 2013 than on 18 June 2012 is a comparison of two single days and cannot prove that a retrofit caused the change: "
    "the file has no intervention record, no weather or occupancy control, and the labels aggregate two different 15-minute hours on the October day only, not on June. "
    "A single pair of days can be moved by temperature, occupancy, holidays or reporting changes, so the most it supports is a hypothesis to test over a longer matched period.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-06-18 and 2013-06-18, column MT_162", "one day each, with no intervention or covariate fields"),
     (META, "data.additional_info.summary", "the metadata describes only kW readings and the daylight-saving convention, and names no retrofit or explanatory variable")])

A["75a152e3"] = ("MT_162 uses 7,531.02 kWh on the rows labelled 18 June 2012 and 6,812.83 kWh on the rows labelled 18 June 2013, a change of -9.54 percent relative to the 2012 value.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-06-18 and 2013-06-18, column MT_162", "sums of 30124.07211 and 27251.325557 kW, i.e. 7531.02 and 6812.83 kWh after dividing by 4; change -9.54%"),
     (META, "data.additional_info.summary", "values are in kW for each 15 minutes and must be divided by 4 to obtain kWh")])

A["bb5eeaf3"] = ("The 16 January 2012 baseline for MT_162 is 9,392.10 kWh. With a EUR 9000 budget the best subset is MT_125 plus MT_162: 8 percent plus 10 percent is 18 percent, "
    "or 1,690.58 kWh, at a cost of EUR 9000. The other combinations are worse or infeasible - MT_125 with MT_200 would cost EUR 10000 and MT_162 with MT_200 EUR 11000, both over budget, "
    "and the best single project, MT_162 at 10 percent, saves only 939.21 kWh.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, column MT_162", "sum 37568.398727 kW = 9392.10 kWh baseline"),
     (CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, column MT_125", "baseline series present for the same labels, so the 8 percent saving is applied to the same 9392.10 kWh baseline")])

A["1b5c617d"] = ("Our teaching CSV holds 8 client series: MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347 and MT_370. The original dataset it is projected from describes 370 points or clients, "
    "so this file is a narrow eight-column extract, not the full dataset.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, header row", "8 value columns after the timestamp column"),
     (META, "data.num_instances and data.abstract", "the original dataset contains electricity consumption of 370 points/clients and num_instances is 370")])

A["54bf8891"] = ("35,136 rows carry a 2012 timestamp. That is larger than a 365-day year at 96 readings per day, which would be 35,040, but it is not evidence of duplicate readings: "
    "2012 is a leap year, so 366 days x 96 = 35,136 exactly. The surplus is the extra leap day, not repetition.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, timestamps starting 2012", "35136 rows, exactly 366 x 96"),
     (META, "data.additional_info.summary", "all days present 96 measures (24*4)")])

A["cd9a942f"] = ("No, 96 readings per day is not literally true for every date label in the supplied file, including the endpoints. 1,460 dates carry 96 rows, "
    "but 2011-01-01 carries only 95 rows because the file starts at 00:15 rather than 00:00, and 2015-01-01 carries a single row at 00:00.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, first and last rows", "first timestamp 2011-01-01 00:15:00 and last timestamp 2015-01-01 00:00:00"),
     (CSV_ID, "EightClients_CompletePeriod.csv, grouped by date label", "1460 dates with 96 rows, one date with 95 rows and one date with 1 row")])

A["f622b025"] = ("No. The actual first timestamp is 2011-01-01 00:15:00 and the last is 2015-01-01 00:00:00. The only 2015 row is that single instant at the very end of the extraction, "
    "so it is a boundary timestamp rather than a year of 2015 consumption, and the year label misleads because the coverage stops at the first quarter-hour of 2015.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, last data row", "timestamp 2015-01-01 00:00:00, the only row whose label starts with 2015"),
     (CSV_ID, "EightClients_CompletePeriod.csv, first data row", "timestamp 2011-01-01 00:15:00")])

A["43979b89"] = ("MT_162 reaches its highest reported load on 16 January 2012 at the label 2012-01-16 09:30:00, where it reports 622.48 kW.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, column MT_162", "maximum value 622.481442205726 kW at timestamp 2012-01-16 09:30:00"),
     (META, "data.additional_info.summary", "values are in kW, so the reported figure is a power, not an energy")])

A["828abd00"] = ("The 96 rows labelled 16 January 2012 sum to 37,568.398727 kW, and because each value covers 15 minutes the energy is that sum divided by 4, i.e. 9,392.10 kWh. "
    "The plain sum of the power column would overstate the energy four times over.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, column MT_162", "sum 37568.398727; divided by 4 gives 9392.10 kWh"),
     (META, "data.additional_info.summary", "values are in kW of each 15 min and must be divided by 4 to obtain kWh")])

A["cc0f0c5f"] = ("The mean of the reported MT_162 power values for 16 January 2012 is 391.34 kW. Dividing the daily energy total by 96 gives 97.83, which is the mean kWh per 15-minute interval, "
    "not the mean power, so the colleague's figure is a different quantity and is 293.50 kW lower than the mean power.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, column MT_162", "96 values summing to 37568.398727 kW, so the mean power is 391.34 kW while 9392.10/96 = 97.83"),
     (META, "data.additional_info.summary", "each value is a kW reading for a 15-minute interval")])

A["d8839dcf"] = ("No, it is not a six-figure load. The file uses a semicolon separator and a Portuguese decimal comma, so 158,006362672322 is 158.006362672322 kW. "
    "The field measures average power in kW over the 15-minute interval, which is why three decimals appear and why the value must be divided by 4 to become kWh.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, row timestamp 2011-01-01 00:15:00, column MT_162", "stored text 158,006362672322 with a decimal comma"),
     (META, "data.additional_info.variable_info and summary", "the file is semicolon-separated with float values in kW for each 15 minutes")])

A["12a9ebdb"] = ("For MT_162 on 16 January 2012 the labels before 07:00 carry 1,575.29 kWh and the remaining labels 7,816.81 kWh. At EUR 0.12 and EUR 0.25 per kWh respectively the total is "
    "EUR 2,143.24, before tax and fixed charges and without moving any timestamp.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, column MT_162", "1575.291622 kWh before 07:00 and 7816.808059 kWh from 07:00, giving 189.03 + 1954.20 = 2143.24"),
     (META, "data.additional_info.summary", "kW values are divided by 4 to obtain kWh")])

A["178eba84"] = ("For 16 January 2012 the highest simultaneous reported total for MT_125, MT_162 and MT_200 is 1,605.64 kW, at the label 2012-01-16 18:45:00. "
    "Adding the three separate maxima gives 1,682.72 kW, so the coincident peak is 77.08 kW lower than the sum of the individual peaks because the three clients do not peak at the same time.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, columns MT_125, MT_162 and MT_200", "maximum of the row-wise sum is 1605.639458 at 18:45; separate maxima sum to 1682.719015")])

A["62cce95b"] = ("No, a 1600 kW cap would not cover every label. The combined reported power exceeds it once, at 2012-01-16 18:45:00, where the total is 1,605.64 kW, "
    "so the largest excess is 5.64 kW at that label. All other 95 labels on that date stay at or below 1600 kW.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, columns MT_125, MT_162 and MT_200", "one label above 1600 kW with excess 5.639458, the rest at or below the cap")])

A["7d5799b2"] = ("Capping the combined reported power of MT_125, MT_162 and MT_200 at 1250 kW at each label on 16 January 2012 removes 2,888.41 kWh of energy. "
    "61 of the 96 labels exceed the cap, and the sum of the per-label reductions divided by 4 gives the removed energy, with no rebound added later.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, rows labelled 2012-01-16, columns MT_125, MT_162 and MT_200", "61 labels above 1250 kW; sum of reductions 11553.6536 kW, i.e. 2888.41 kWh after dividing by 4"),
     (META, "data.additional_info.summary", "the quarter-hour conversion divides kW by 4 to obtain kWh")])

A["1e95c9f4"] = ("No. MT_370 is zero for every label in 2011 and 2012, but the publisher states that clients created after 2011 had their earlier consumption recorded as zero, "
    "so the run of zeros means the series did not exist rather than that the customer used no electricity. Its first positive value is at 2013-01-01 00:15:00.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, column MT_370", "zero for all 2011 and 2012 rows and first positive value at timestamp 2013-01-01 00:15:00"),
     (META, "data.additional_info.summary", "some clients were created after 2011 and in these cases consumption was considered zero")])

A["f187afa6"] = ("No. The file contains only a timestamp column and eight anonymous client codes MT_003 to MT_370; there is no building name, address, customer class, ward or geography field, "
    "and the publisher metadata exposes no dictionary linking the codes to premises. Any office or ward mapping would have to come from outside this packet.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, header row", "one timestamp column and eight anonymised MT_ client columns, with no descriptive fields"),
     (META, "data.additional_info", "the metadata describes 370 points/clients and the kW convention, with no client names or locations")])

A["f5de2d14"] = ("The last positive MT_347 timestamp is 2014-12-18 12:45:00, followed by 1,293 zero rows. That cannot be called a confirmed closure date: the series simply stops reporting load, "
    "which may be a closure, a metering or export change, or the same zero-filling the publisher uses for periods without data, and the packet contains no cessation or status field.",
    [(CSV_ID, "EightClients_CompletePeriod.csv, column MT_347", "last value greater than zero at timestamp 2014-12-18 12:45:00, with 1293 zero rows after it"),
     (META, "data.additional_info.summary", "the metadata declares no missing values and no status or cessation field, so a zero cannot be distinguished from an absent client")])

A["fdad4079"] = ("No. The publisher's statement that the data set has no missing values means no empty cells, so every cell carries a number - it does not mean every zero is an observed zero load. "
    "The same metadata says clients created after 2011 had their earlier consumption recorded as zero, and the March time-change hour is zero-filled for all points, "
    "so zeros in this file mix genuine zero demand with structural placeholders.",
    [(META, "data.has_missing_values and data.additional_info.summary", "no missing values is declared, while clients created after 2011 were given zero consumption and the March 1:00-2:00 values are zero for all points"),
     (CSV_ID, "EightClients_CompletePeriod.csv, column MT_370", "zeros for all of 2011 and 2012 followed by positive values from 2013, showing structural rather than observed zeros")])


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
