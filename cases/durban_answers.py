"""Answers for the 8 Durban (eThekwini) cases — 24 questions."""
import json, csv

ELEC, FBE, DICT, CAT, GUIDE = "SRC_2c00a653a45a", "SRC_023c01f251ef", "SRC_fc4cf6b1c950", "SRC_e7bcea2ef31f", "SRC_a33bc3a02572"
A = {}

A["285f7282"] = ("The reported average FBE claims figure rose from 96,541 in 16/17 to 103,378 in 17/18. "
    "That is an absolute increase of 6,837 claims, which is a 7.08 percent increase relative to the 16/17 figure.",
    [(FBE, "Sheet1, cells A10:B10 (16/17) and A11:B11 (17/18), column 'Average FBE claims per year'",
      "16/17 = 96541 and 17/18 = 103378; difference 6837 and 6837/96541 = 7.08%")])

A["2f0c8d1a"] = ("The free-basic-electricity workbook supplies 10 period records with the labels 08/09, 09/10, 10/11, 11/12, 12/13, 13/14, 14/15, 15/16, 16/17 and 17/18. "
    "Its value column is headed 'Average FBE claims per year', so the quantity is an average annual number of claims, not a count of households or of people.",
    [(FBE, "Sheet1, column A rows 2-11 and column B header 'Average FBE claims per year'",
      "10 populated period labels 08/09 through 17/18; the value column is explicitly an average per year")])

A["34e9567c"] = ("The largest reported average FBE claims figure is 125,304, under the source label 15/16.",
    [(FBE, "Sheet1, cell B9 under label A9 = 15/16", "maximum of the column is 125304 at label 15/16")])

A["605fad4c"] = ("The 10/11 value is 64,385.72 to two decimals. A fractional value cannot be a count of unique households, "
    "because the column reports an average number of claims per year rather than a headcount.",
    [(FBE, "Sheet1, cell B4 under label A4 = 10/11", "stored value 64385.722222222226, i.e. 64385.72 to two decimals"),
     (FBE, "Sheet1, column B header", "the column is 'Average FBE claims per year', an average rather than a count")])

A["0281d61c"] = ("Between 2007/2008 and 2018/2019 customer accounts rose from 632,112 to 777,143, a change of +145,031 or +22.94 percent. "
    "Over the same comparison energy sold fell from 11,163,191,491.6894 kWh to 10,316,741,850.16 kWh, a change of -846,449,641.53 kWh or -7.58 percent. "
    "Both use 2007/2008 as the base.",
    [(ELEC, "Sheet1, row for 2007/2008 and row for 2018/2019, columns 'Number of customers' and 'Energy (kWh) sold'",
      "customers 632112 -> 777143 (+22.94%); energy sold 11163191491.6894 -> 10316741850.16 kWh (-7.58%)")])

A["76163b71"] = ("The 17/18 average FBE claims figure of 103,378 divided by the 768,064 customer accounts reported for 2017/2018 is 13.46 percent. "
    "That is not a proven coverage rate among eligible households: the numerator is an average number of claims (a payment or claim count), not a count of distinct "
    "households, and the denominator is all utility customer accounts including commercial and industrial customers, not indigent households that pass the consumption test.",
    [(FBE, "Sheet1, cell B11 under label A11 = 17/18", "average FBE claims = 103378"),
     (ELEC, "Sheet1, row for 2017/2018, column 'Number of customers'", "customer accounts = 768064; 103378/768064 = 13.46%"),
     (CAT, "resources[5].description (Annual Free Basic Electricity Claims)", "eligibility is limited to indigent households consuming less than 150 kWh per month"),
     (DICT, "page 1, row 'Number of customers'", "the column counts eThekwini Municipality customers, not households")])

A["e626d735"] = ("For 2018/2019, 10,316,741,850.16 kWh sold across 777,143 reported customer accounts gives 13,275.22 kWh per account. "
    "That cannot be presented as average household electricity use, because the denominator counts every customer account, including commercial, industrial and "
    "bulk customers, and not only domestic households.",
    [(ELEC, "Sheet1, row for 2018/2019, columns 'Energy (kWh) sold' and 'Number of customers'",
      "10316741850.16 / 777143 = 13275.22 kWh per account"),
     (DICT, "page 1, row 'Number of customers'", "the field counts eThekwini Municipality customers of all types, not households")])

A["1d73f7b8"] = ("No. The final record is labelled 2018/2019, which is the publisher's financial-style period label, not a calendar year. "
    "The workbook records labels only and no start or end dates, so a January-to-December 2019 interval cannot be established from these files.",
    [(ELEC, "Sheet1, cell A42 value '2018/2019' and the 'Year' column generally", "the last label is the slash-form period 2018/2019, not calendar year 2019"),
     (DICT, "page 1, table of fields", "no field defines period start or end dates")])

A["acd38301"] = ("They are not reported as zero: the power factor and average monthly load factor cells for 1978/1979 are blank, meaning the value was not supplied, "
    "and they must not be read as 0. The loss percentage actually reported for that period is 0.05 as stored, which is 5.00 percent.",
    [(ELEC, "Sheet1, row for 1978/1979, columns 'Power factor at system peak (%)' and 'Average monthly load factor (%)'", "both cells are empty, not numeric zero"),
     (ELEC, "Sheet1, row for 1978/1979, column 'Percent loss (%)'", "stored value 0.05"),
     (DICT, "page 1, row 'Percent loss (%)'", "value x 100 = percent, so 0.05 corresponds to 5.00%")])

A["e107d082"] = ("41 period records are actually populated with a label and data, running from the first label 1978/1979 to the last label 2018/2019. "
    "The extra height of the sheet is empty rows, not additional periods.",
    [(ELEC, "Sheet1, column A, populated range", "41 rows carry a Year label, first 1978/1979 and last 2018/2019")])

A["7fe12ae7"] = ("They moved in opposite directions. Energy sold fell 1.99 percent from 2014/2015 to 2015/2016, while energy purchased rose 1.32 percent. "
    "The reported loss share went from 0.07696689669133716 to 0.1071, a rise of 3.01 percentage points.",
    [(ELEC, "Sheet1, rows 2014/2015 and 2015/2016, columns 'Energy (kWh) sold', 'Energy (kWh) purchased', 'Percent loss (%)'",
      "sold 10186830978.35 -> 9984286923.12 (-1.99%); purchased 11036257466.64 -> 11182249956.78 (+1.32%); loss 0.07697 -> 0.1071 = +3.01 pp")])

A["8457add5"] = ("For 2009/2010 the published 'Percent loss (%)' cell holds 0.05, i.e. 5.00 percent. Recomputing from the energy columns gives "
    "100 x (11,495,870,884 - 10,924,656,709) / 11,495,870,884 = 4.97 percent. The two differ by about 0.03 percentage points, so the source figure of 5.00 percent "
    "should be retained as the published value and the 4.97 percent reported as the recomputation.",
    [(ELEC, "Sheet1, row for 2009/2010, column 'Percent loss (%)'", "stored 0.05, i.e. 5.00%"),
     (ELEC, "Sheet1, row for 2009/2010, columns 'Energy (kWh) purchased' and 'Energy (kWh) sold'",
      "11495870884 and 10924656709 give 100*(purchased-sold)/purchased = 4.97%")])

A["9c31aaef"] = ("The highest energy sold in the file is the 2007/2008 period at 11,163,191,491.6894 kWh, which is 11,163.19 GWh.",
    [(ELEC, "Sheet1, row for 2007/2008, column 'Energy (kWh) sold'", "11163191491.6894 kWh, the column maximum; /1e6 = 11163.19 GWh")])

A["ab945b47"] = ("Energy sold grew 0.76 percent in 2018/2019 relative to 2017/2018. The stored 'Percent energy growth (%)' cell holds 0.007629681198728708, "
    "which as an ordinary percentage is 0.76 percent.",
    [(ELEC, "Sheet1, row for 2018/2019, column 'Percent energy growth (%)'", "stored fraction 0.007629681198728708 = 0.76%")])

A["c667a09c"] = ("Pooling 2014/2015 through 2018/2019, total purchases minus total sales over total purchases gives a loss of 7.93 percent. "
    "A simple average of the five reported loss percentages is 7.92 percent, so the pooled ratio is only 0.01 percentage points higher.",
    [(ELEC, "Sheet1, rows 2014/2015 to 2018/2019, columns 'Energy (kWh) purchased', 'Energy (kWh) sold', 'Percent loss (%)'",
      "pooled 100*(sum purchased - sum sold)/sum purchased = 7.93%; unweighted mean of the five loss cells = 7.92%")])

A["d808f079"] = ("In 2018/2019, 11,031,571,314.33 kWh was purchased and 10,316,741,850.16 kWh was sold, so 714,829,464.17 kWh went unsold. "
    "That is 714.83 GWh, or 6.48 percent of energy purchased.",
    [(ELEC, "Sheet1, row for 2018/2019, columns 'Energy (kWh) purchased' and 'Energy (kWh) sold'",
      "11031571314.33 - 10316741850.16 = 714829464.17 kWh = 714.83 GWh = 6.48% of purchases")])

A["c57af44e"] = ("The first period 1978/1979 already publishes a maximum-kVA growth figure of 0.0423, i.e. 4.23 percent. "
    "It cannot be independently reconstructed from this workbook, because 1978/1979 is the earliest record and no preceding peak value is supplied; "
    "the percentage therefore has an external base year that is not in the file.",
    [(ELEC, "Sheet1, row for 1978/1979, column 'Percent growth'", "stored 0.0423 = 4.23% on the first data row"),
     (ELEC, "Sheet1, column A, populated range", "1978/1979 is the earliest period, so no earlier peak value exists in the workbook")])

A["deb66739"] = ("No, maximum kVA was not exactly unchanged. It fell from 1,585,122 kVA in 1996/1997 to 1,585,060 kVA in 1997/1998, a decrease of 62 kVA. "
    "The growth cell shows 0 because the change was rounded or floored for display, so a stored zero does not prove no change.",
    [(ELEC, "Sheet1, rows 1996/1997 and 1997/1998, column 'Maximum kVA'", "1585122 -> 1585060, a change of -62 kVA"),
     (ELEC, "Sheet1, row for 1997/1998, column 'Percent growth'", "stored value is exactly 0 despite the -62 kVA change")])

A["f6c07c4f"] = ("The largest recorded maximum kVA is 1,897,005 kVA in 2008/2009. This is a power quantity in kilovolt-amperes, not an energy quantity in kWh.",
    [(ELEC, "Sheet1, row for 2008/2009, column 'Maximum kVA'", "1897005 kVA, the column maximum; 2011/2012 is next at 1893125.16 kVA"),
     (DICT, "page 1, row 'Maximum kVA'", "the field is maximum power in kilovolt amperes reached during the billing period")])

A["30a08018"] = ("No, that reconstruction is not exact. Multiplying maximum kVA by 8760 and by the average monthly load factor mixes units and assumptions: kVA is apparent power, "
    "so a power factor is needed to obtain real kW; a single annual average monthly load factor cannot reproduce monthly variation; and 8760 assumes every hour of the year is represented, "
    "while the recorded periods are financial-style year labels with no stated start or end dates.",
    [(DICT, "page 1, rows 'Maximum kVA' and 'Average monthly load factor (%)'", "kVA is apparent power and the load factor is a monthly ratio, so they do not combine into exact annual kWh"),
     (ELEC, "Sheet1, column 'Year'", "periods are slash-form labels with no recorded start or end dates")])

A["505ad393"] = ("Using P(kW) = S(kVA) x recorded power factor for 2018/2019 gives 1,708,346.72 kVA x 0.9898 = 1,690,921.58 kW. "
    "This is a hypothetical estimate from the reported system-peak values, not a measured load.",
    [(ELEC, "Sheet1, row for 2018/2019, columns 'Maximum kVA' and 'Power factor at system peak (%)'", "1708346.72 x 0.9898 = 1690921.58 kW")])

A["2fa84d08"] = ("Four period labels qualify under the hypothetical screen of reported loss strictly above 7 percent and at least 700,000 customer accounts: "
    "2014/2015 (7.70 percent, 724,477 accounts), 2015/2016 (10.71 percent, 734,005 accounts), 2016/2017 (7.58 percent, 743,331 accounts) and "
    "2017/2018 (7.12 percent, 768,064 accounts). 1998/1999 and 1999/2000 exceed 7 percent loss but fail the account threshold, and 2018/2019 fails on loss.",
    [(ELEC, "Sheet1, all populated rows, columns 'Percent loss (%)' and 'Number of customers'",
      "qualifying rows: 2014/2015, 2015/2016, 2016/2017, 2017/2018; 1998/1999 and 1999/2000 have loss above 7% but fewer than 700000 accounts")])

A["046cefe8"] = ("Under the consumption test quoted in the frozen FBE catalogue description - only indigent households who consume less than 150 kWh per month are eligible - "
    "149 kWh would pass the test, because it is strictly below 150, while exactly 150 kWh would not pass, because the test is 'less than 150' and not 'at most 150'. "
    "This is a historical rule example from the catalogue text, not a current entitlement decision.",
    [(CAT, "resources[5].description (Annual Free Basic Electricity Claims)", "only indigent households who consume less than 150 kWh per month are eligible")])

A["f7150f4c"] = ("No. The supplied files report kWh sold and purchased, but no price, tariff or revenue field for 2018/2019. One concrete missing input is the sector tariff rate "
    "applied to each customer class: the revenue workbook 'EThekwini electricity use and revenue (1996 - 2019)' and the 'EThekwini Electricity Tariff Booklet 2018_2019.pdf' "
    "are only named in the catalogue metadata and are not supplied files, so revenue cannot be derived without inventing a price.",
    [(CAT, "resources[2] 'EThekwini electricity use and revenue (1996 - 2019)' and resources[5] 'EThekwini Electricity Tariff Booklet 2018_2019.pdf'",
      "revenue and tariff resources exist only as catalogue metadata; they are not among the supplied files"),
     (GUIDE, "SourceGuide.txt, sentence about catalogue metadata", "a resource mentioned in catalogue metadata is not necessarily a supplied file"),
     (ELEC, "Sheet1, header row (columns A-J)", "no revenue, price or tariff column is present")])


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
