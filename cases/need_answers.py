"""Answers for the 12 NEED 2024 headline-consumption questions."""
import json, csv

EWX = "SRC_7b50b79b250d"
EWO = "SRC_ca354360133e"
SCX = "SRC_86a14458ffab"
SCO = "SRC_c45cdb4bb8d8"
GUIDE = "SRC_68eec9486ea6"
A = {}

A["185c14fc"] = ("For the 2024 England-and-Wales gas sample the mean is 11,191.4 kWh and the median is 10,012.3 kWh across 18,942,019 dwellings. "
    "The mean sits 11.78 percent above the median, so typical use is best described by the median and the mean is pulled up by high-consumption homes.",
    [(EWX, "Table_5, Table 5b and Table 5c, row Year = 2024, column All dwellings", "mean 11191.38595410471 kWh, median 10012.25327364865 kWh, sample 18942019"),
     (EWX, "Table_5, Table 5a, row Year = 2024, column All dwellings", "18,942,019 dwellings in the 2024 gas sample")])

A["1d6a4082"] = ("Detached houses used 15,295.8 kWh on average against 6,591.3 kWh for purpose-built flats, so detached homes used 8,704.6 kWh more, "
    "which is 2.32 times the flat figure.",
    [(EWX, "Table_5, Table 5b, row Year = 2024, columns Detached and Purpose built flat", "15295.81350122108 and 6591.263109249981 kWh; difference 8704.55 kWh and ratio 2.3206")])

A["3127a6d0"] = ("Multiplying the matched 2024 gas sample of 18,942,019 dwellings by its mean of 11,191.4 kWh gives about 2.12e11 kWh, i.e. roughly 211.99 TWh. "
    "That is an estimate for the matched sample only, not for all dwellings in England and Wales.",
    [(EWX, "Table_5, Table 5a and Table 5b, row Year = 2024, column All dwellings", "18942019 dwellings x 11191.38595410471 kWh = 2.119874e11 kWh = 211.99 TWh"),
     (GUIDE, "SourceGuide.txt, first paragraph", "retain sample definitions; the matched sample is the scope of these tables")])

A["45ef6630"] = ("80 detached homes at 15,295.8 kWh plus 120 purpose-built flats at 6,591.3 kWh gives a baseline of 2,014,616.7 kWh. A 12 percent fall is 241,754.0 kWh, "
    "i.e. 241.75 MWh, which at GBP 0.07 per kWh is GBP 16,922.78 ignoring other charges.",
    [(EWX, "Table_5, Table 5b, row Year = 2024, columns Detached and Purpose built flat", "15295.81350122108 and 6591.263109249981 kWh, giving 2014616.6532 kWh for 200 homes"),
     (EWX, "Table_5, Table 5b, row Year = 2024", "12% of the baseline is 241753.9984 kWh = 241.75 MWh, and x GBP 0.07 = GBP 16922.78")])

A["5a6fdc12"] = ("Neither series is a calendar year. From 2018 onwards the gas year runs mid-May to mid-May, so gas year 2024 covers mid-May 2024 to mid-May 2025; earlier gas years are different windows again "
    "(October to September up to 2015, mid-July 2016 to mid-July 2017 for 2016, mid-June 2017 to mid-June 2018 for 2017). The electricity year runs February to January, so electricity year 2024 covers "
    "February 2024 to January 2025. Both labels need the period attached before being called calendar-year 2024.",
    [(EWX, "Cover sheet, gas years and electricity years paragraphs", "gas years from 2018 onwards are mid-May to mid-May and the electricity years cover February to January"),
     (EWX, "Cover sheet, earlier gas years bullet list", "2014 and 2015 are October to September, 2016 is mid-July 2016 to mid-July 2017 and 2017 is mid-June 2017 to mid-June 2018")])

A["95a0bbc8"] = ("No. The 201 to 250 square metre column is suppressed as no data in 2024, and Note 1 records that the 201 to 250 and Over 250 bands were combined from 2011 because of small sample sizes. "
    "So the Over 200 column is a combined category covering everything above 200 square metres, and it is not a mean for the 201 to 250 band alone.",
    [(EWX, "Table_1, Table 1b, row Year = 2024, columns 201 - 250 and Over 250", "both cells read [no data], while Over 200 reports 23589.75289845687 kWh"),
     (EWX, "Notes, Note 1", "properties over 200 square metres were split into 201 to 250 and Over 250, but due to small sample sizes these two categories have been combined from 2011")])

A["9ee9edec"] = ("The 2024 electricity sample is larger by 4,542,606 dwellings: 23,484,625 against 18,942,019 for gas. That difference does not tell us how many homes have no gas, "
    "because the two samples are built by independently matching gas and electricity meters to the property frame, so the shortfall mixes homes without a gas connection with homes whose gas meter "
    "did not match or whose consumption fell outside the 100 to 50,000 kWh inclusion range.",
    [(EWX, "Table_6, Table 6a, row Year = 2024, column All dwellings", "23484625 dwellings in the 2024 electricity sample"),
     (EWX, "Table_5, Table 5a, row Year = 2024, column All dwellings", "18942019 dwellings in the 2024 gas sample, a difference of 4542606"),
     (EWX, "Cover sheet, methodology and inclusion-range paragraph", "only properties to which meters were successfully matched are included, and gas is restricted to 100 to 50,000 kWh")])

A["b8a01e53"] = ("For detached homes the 2024 gas-sample mean is 16,615.5 kWh in Scotland against 15,295.8 kWh in England and Wales, so Scotland is 8.63 percent higher.",
    [(SCX, "Table_3, Table 3b, row Year = 2024, column Detached", "16615.4520685985 kWh"),
     (EWX, "Table_5, Table 5b, row Year = 2024, column Detached", "15295.81350122108 kWh, so the Scottish figure is 8.63% higher")])

A["bc6e84f3"] = ("The actual 2024 gas-sample total is 18,942,019 dwellings. The property-type columns are nested: All houses 16,492,207 plus All flats 2,449,812 equals exactly 18,942,019, so the individual "
    "type columns sit underneath those two subtotals and adding every column together double counts the sample.",
    [(EWX, "Table_5, Table 5a, row Year = 2024", "All houses 16492207, All flats 2449812 and All dwellings 18942019, with 16492207 + 2449812 = 18942019")])

A["d649ff0a"] = ("No, they cannot be shown at the same precision. Consumption values up to 2019 are rounded to the nearest 100 kWh, while values from 2020 onwards are published unrounded, and sample sizes were rounded "
    "to the nearest 10 up to 2019 and unrounded from 2020. The change takes effect from the 2020 year, so the 2019 figures carry at most 100-kWh precision and should not be displayed with decimals that imply more.",
    [(EWX, "Cover sheet, Units and no data paragraph", "consumption values up to 2019 are rounded to the nearest 100 kWh and provided unrounded from 2020 onwards; sample sizes rounded to the nearest 10 up to 2019")])

A["ff20fcab"] = ("Weighting the two lower floor-area bands by their dwelling counts gives a combined mean of 9,130.2 kWh for the 11,525,188 homes up to 100 square metres: "
    "(1,709,135 x 6,235.3 + 9,816,053 x 9,634.2) / 11,525,188.",
    [(EWX, "Table_1, Table 1a and Table 1b, row Year = 2024, columns 50 or less and 51 - 100", "1709135 homes at 6235.301426996794 kWh and 9816053 homes at 9634.193975136106 kWh, giving 11525188 homes at 9130.153068 kWh")])

A["08a9074e"] = ("No. Weighting two published medians by their dwelling counts does not produce the median of the combined group, because a median is a position in a distribution rather than an additive mean. "
    "The correct combined median requires the underlying distribution of consumption across both groups - ideally the property-level data or at least the pooled quantiles - so something more than the two published medians is needed.",
    [(EWX, "Table_5, Table 5c, row Year = 2024, columns Detached and Purpose built flat", "median gas consumption 13771.10823530467 and 5703.767078938074 kWh for the two groups"),
     (GUIDE, "SourceGuide.txt, first paragraph", "means, medians, sample counts and population totals are different quantities")])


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
