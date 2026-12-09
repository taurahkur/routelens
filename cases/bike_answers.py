"""Answers for the 6 Capital Bikeshare cases — 24 questions."""
import json, csv

DAY, HOUR, RM, META = "SRC_7824dbf4af25", "SRC_9653e8986c3b", "SRC_486d9b9703eb", "SRC_2b60cf6d4341"
A = {}

A["1677ccc8"] = ("We have been given the two-year span 1 January 2011 to 31 December 2012. The yr code is 0 for 2011 and 1 for 2012, and day.csv contains 731 daily records "
    "(all 365 days of 2011 and all 366 days of 2012, including 29 February).",
    [(DAY, "day.csv, column dteday rows 2-732 and column yr", "first date 2011-01-01, last date 2012-12-31, 731 rows"),
     (RM, "Readme.txt, section Dataset characteristics, field yr", "yr: year (0: 2011, 1:2012)")])

A["30fe1345"] = ("No. A complete grid of 731 dates x 24 hours would be 17,544 date-hour pairs, and hour.csv holds 17,379, so 165 date-hour pairs are absent and they fall on 76 affected dates. "
    "Every date has at least one hourly row, and there are no blank cells in hour.csv, so 'no missing values' means no empty fields, not a complete hourly grid.",
    [(HOUR, "hour.csv, columns dteday and hr, 17379 rows", "731 distinct dates but 165 date-hour combinations missing across 76 dates"),
     (DAY, "day.csv, 731 daily records", "731 dates imply a 17544-cell date-hour grid"),
     (META, "data.has_missing_values", "the catalogue declares no missing values, which refers to empty cells rather than absent rows")])

A["629669a8"] = ("The catalogue figure of 17,389 hourly records does not match the supplied file: hour.csv contains 17,379 rows, so the two counts are 10 apart. "
    "The file is the frozen record of what we actually hold.",
    [(HOUR, "hour.csv, all data rows", "17379 populated rows in the supplied file"),
     (META, "data.num_instances", "the catalogue reports 17389 instances, 10 more than the supplied file")])

A["befcb93c"] = ("No, instant is a per-file record index and cannot be used as a join key. In day.csv instant 2 is the daily aggregate for 2011-01-02, while in hour.csv instant 2 is the single hour "
    "2011-01-01 at hour label 1. The keys run 1 to 731 in day.csv and 1 to 17,379 in hour.csv and refer to different units of observation. To join, aggregate hour.csv to dteday and match on the date.",
    [(DAY, "day.csv, row with instant = 2", "instant 2 corresponds to dteday 2011-01-02, a full-day record"),
     (HOUR, "hour.csv, row with instant = 2", "instant 2 corresponds to dteday 2011-01-01, hr = 1"),
     (RM, "Readme.txt, section Dataset characteristics, field instant", "instant is described only as a record index")])

A["50e252e0"] = ("The first hourly record has temp = 0.24. Under the Readme convention, where the values are divided by the maximum of 41, the temperature is 0.24 x 41 = 9.84 degrees Celsius. "
    "Under the current publisher metadata convention, where the ratio is (t - t_min)/(t_max - t_min) with t_min = -8 and t_max = 39, the temperature is 0.24 x 47 - 8 = 3.28 degrees Celsius. "
    "The two documents therefore disagree by 6.56 degrees on the same stored value, and neither can be silently preferred.",
    [(HOUR, "hour.csv, row 2 (first data record), column temp", "stored normalised temp = 0.24"),
     (RM, "Readme.txt, section Dataset characteristics, field temp", "Normalized temperature in Celsius; values divided to 41 (max)"),
     (META, "data.variables[10] name temp", "(t-t_min)/(t_max-t_min) with t_min=-8 and t_max=+39")])

A["76e8dde8"] = ("The dashboard should show 81.00 percent, because hum is documented as normalised humidity divided by 100, so 0.81 x 100 = 81 percent.",
    [(HOUR, "hour.csv, row 2 (first data record), column hum", "stored hum = 0.81"),
     (RM, "Readme.txt, section Dataset characteristics, field hum", "Normalized humidity; the values are divided to 100 (max)")])

A["a19321b2"] = ("The two supplied documents genuinely conflict, so the label cannot be resolved from them. The Readme lists season as 1:springer, 2:summer, 3:fall, 4:winter, "
    "while the current publisher metadata lists 1:winter, 2:spring, 3:summer, 4:fall. Code 1 is therefore called spring by one document and winter by the other, "
    "and any seasonal label must state which document it follows.",
    [(RM, "Readme.txt, section Dataset characteristics, field season", "season (1:springer, 2:summer, 3:fall, 4:winter)"),
     (META, "data.variables[2] name season", "1:winter, 2:spring, 3:summer, 4:fall")])

A["d28c224c"] = ("The last hourly row has windspeed = 0.1343, and undoing the documented division by 67 gives 0.1343 x 67 = 8.9981. The supplied documents do not establish that this is metres per second: "
    "the Readme only says the values are divided by 67 (max) and the publisher metadata declares no unit for the field, so the physical unit remains unstated.",
    [(HOUR, "hour.csv, last data row (instant 17379), column windspeed", "stored windspeed = 0.1343; 0.1343 x 67 = 8.9981"),
     (RM, "Readme.txt, section Dataset characteristics, field windspeed", "Normalized wind speed; the values are divided to 67 (max); no unit is given"),
     (META, "data.variables[13] name windspeed", "description repeats the division by 67 and units is null")])

A["0e000229"] = ("No, leap day was not dropped: 29 February 2012 is present in hour.csv with 23 hourly rows, and the absent hour label is 4. The daily file also has a full record for that date.",
    [(HOUR, "hour.csv, rows where dteday = 2012-02-29, column hr", "23 rows present with hour labels 0,1,2,3 and 5 through 23; hour label 4 is absent"),
     (DAY, "day.csv, row where dteday = 2012-02-29", "one daily record exists for the leap day with cnt = 1834")])

A["35422437"] = ("For 30 October 2012 we have 11 hourly rows, covering the hour labels 13 through 23 consecutively; the first recorded hour label is 13 and the last is 23. "
    "Labels 0 to 12 are simply not recorded and must not be filled in.",
    [(HOUR, "hour.csv, rows where dteday = 2012-10-30, column hr", "11 rows with hr = 13..23; first 13, last 23")])

A["7ed885b2"] = ("The lowest daily cnt in day.csv is 2012-10-29 with 22 rentals, and that date has exactly 1 hourly row, for hour label 0. The absent hours cannot be read as proof that the service was closed: "
    "the export simply does not record them, and the same files show 165 absent date-hour pairs spread over 76 dates, which is an export artefact rather than an operational statement.",
    [(DAY, "day.csv, row where dteday = 2012-10-29, column cnt", "cnt = 22, the minimum of the column"),
     (HOUR, "hour.csv, rows where dteday = 2012-10-29", "only 1 row is present, at hour label 0"),
     (HOUR, "hour.csv, columns dteday and hr", "165 date-hour pairs are absent overall across 76 dates")])

A["a34b2f74"] = ("For 2 January 2011 the absent hour label is 5, leaving 23 recorded rows. The mean normalised temp over the recorded hours is 0.363478, while inserting zero for hour 5 and dividing by 24 gives 0.348333. "
    "The recorded-hours mean, 0.363478, is the one that matches the daily temp of 0.363478 in day.csv to six decimals.",
    [(HOUR, "hour.csv, rows where dteday = 2011-01-02, columns hr and temp", "23 rows present, hour label 5 absent; sum of temp / 23 = 0.363478 and / 24 = 0.348333"),
     (DAY, "day.csv, row where dteday = 2011-01-02, column temp", "daily temp = 0.363478")])

A["25f916dc"] = ("No. Weather category 4 does not mean there were no rentals: hour.csv contains 3 recorded hourly examples with weathersit = 4 and their cnt values are 36, 164 and 23, giving a mean of 74.33 rentals per hour. "
    "The evidence is thin - only 3 of 17,379 hourly records - so it shows that rentals occurred under that category but cannot support a reliable rate or a statement about unrecorded hours.",
    [(HOUR, "hour.csv, rows where weathersit = 4, column cnt", "3 rows with cnt 36, 164 and 23; mean 74.33"),
     (RM, "Readme.txt, section Dataset characteristics, field weathersit", "4: Heavy Rain + Ice Pallets + Thunderstorm + Mist, Snow + Fog, a weather category not a demand level")])

A["2d0f79df"] = ("No. These files contain no station dimension at all: they are city-wide aggregates by hour and by day, with no station identifier, no location, and no per-station inventory. "
    "To answer a resident we would additionally need a station table with station IDs and coordinates, dock capacity, and a real-time or historical record of bicycles available per station at 08:00 on the relevant date.",
    [(HOUR, "hour.csv, header row", "columns are instant, dteday, season, yr, mnth, hr, holiday, weekday, workingday, weathersit, temp, atemp, hum, windspeed, casual, registered, cnt - no station field"),
     (RM, "Readme.txt, section Data Set", "the data are aggregates of the rental log, not a station-level feed")])

A["3bd94b72"] = ("For 29-30 October 2012 the recorded hourly rows give 89 casual and 1,029 registered rentals across the two dates, and both dates have at least one recorded rental. "
    "The hypothetical budget is therefore 0.50 x 89 + 0.20 x 1,029 + 15 x 2 = 44.50 + 205.80 + 30.00 = 280.30 credits.",
    [(HOUR, "hour.csv, rows where dteday = 2012-10-29 and 2012-10-30, columns casual and registered",
      "29 Oct has 1 row (casual 2, registered 20); 30 Oct has 11 rows (casual 87, registered 1009); totals 89 and 1029"),
     (HOUR, "hour.csv, columns dteday", "both dates appear in the file, so both earn the 15-credit date term")])

A["ee60e635"] = ("The highest recorded daily demand is 15 September 2012 with 8,714 rentals, of which 3,160 are casual, i.e. 36.26 percent. "
    "These are rental counts, not distinct visitors, so the day should be described in rentals.",
    [(DAY, "day.csv, row where dteday = 2012-09-15, columns cnt and casual", "cnt = 8714, the column maximum; casual = 3160 = 36.26% of cnt"),
     (RM, "Readme.txt, section Dataset characteristics, field cnt", "cnt is the count of total rental bikes including both casual and registered, not a count of people")])

A["20abdd42"] = ("Recorded annual rentals were 1,243,103 in 2011 and 2,049,576 in 2012. That is a growth of 806,473 rentals, or 64.88 percent using 2011 as the baseline.",
    [(DAY, "day.csv, column cnt grouped by yr", "sum for yr = 0 (2011) is 1243103 and for yr = 1 (2012) is 2049576; growth 806473 = 64.88%")])

A["29d5566f"] = ("The daily and hourly files reconcile exactly. day.csv totals 3,292,679 rentals and the hourly rows also total 3,292,679, and there are 0 dates on which the summed hourly cnt disagrees with the daily cnt.",
    [(DAY, "day.csv, column cnt", "column total = 3292679"),
     (HOUR, "hour.csv, columns dteday and cnt aggregated by date", "column total = 3292679 and every date total equals the corresponding daily cnt, so 0 disagreements")])

A["634441d4"] = ("Yes. cnt equals casual plus registered in every record of both files: there are 0 exceptions among the 731 daily records and 0 among the 17,379 hourly records, not just in the first few rows.",
    [(DAY, "day.csv, columns casual, registered and cnt, all 731 rows", "0 rows where cnt != casual + registered"),
     (HOUR, "hour.csv, columns casual, registered and cnt, all 17379 rows", "0 rows where cnt != casual + registered")])

A["8bf7bd6f"] = ("The calendar month with the most recorded rentals in 2012 is month 9, September, with 218,573 rentals.",
    [(DAY, "day.csv, column cnt grouped by yr = 1 and mnth", "month 9 (September) totals 218573, the largest 2012 month total")])

A["475a06f0"] = ("On working days the hour label with the highest mean cnt is 17, with a mean of 525.29 rentals per recorded hourly row. On other days the highest is hour label 13, with a mean of 372.73. "
    "Both averages use only the recorded hourly rows.",
    [(HOUR, "hour.csv, rows where workingday = 1, grouped by hr, column cnt", "hour 17 has the highest mean, 525.29 over 499 recorded rows"),
     (HOUR, "hour.csv, rows where workingday = 0, grouped by hr, column cnt", "hour 13 has the highest mean, 372.73 over 231 recorded rows")])

A["4fa4902f"] = ("Using the supplied workingday flag and one observation per date, the average daily cnt is 4,584.82 across the 500 working days and 4,330.17 across the 231 other days.",
    [(DAY, "day.csv, columns workingday and cnt, one row per date", "workingday = 1: 500 dates with mean cnt 4584.82; workingday = 0: 231 dates with mean cnt 4330.17")])

A["77a19e2e"] = ("No. Christmas Day 2012 is recorded with holiday = 1 and workingday = 0, even though its weekday code is 2 (Tuesday). The supplied rule sets workingday to 1 only when the day is neither a weekend nor a holiday, "
    "so a weekday holiday is flagged as not a working day.",
    [(DAY, "day.csv, row where dteday = 2012-12-25, columns weekday, holiday and workingday", "weekday = 2, holiday = 1, workingday = 0"),
     (RM, "Readme.txt, section Dataset characteristics, field workingday", "if day is neither weekend nor holiday is 1, otherwise is 0")])

A["f35043c9"] = ("At hour label 17 on working days the two denominators give different answers. Over the 499 recorded hourly rows the mean cnt is 525.29, while treating an absent hour as zero across all 500 working dates "
    "gives 524.24. The first is the correct mean of recorded demand; the second silently converts one missing hour into a zero-rental hour.",
    [(HOUR, "hour.csv, rows where workingday = 1 and hr = 17, column cnt", "499 recorded rows summing to 262,120, mean 525.29"),
     (DAY, "day.csv, column workingday", "500 dates carry workingday = 1, so the zero-filled denominator is 500 and the mean is 524.24")])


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
