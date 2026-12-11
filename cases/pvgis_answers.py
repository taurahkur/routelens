"""Answers for the 16 PVGIS Status Report 2024 questions."""
import json, csv

PDF = "SRC_bcf6d961527d"
A = {}

A["0d64fd67"] = ("Using the approximate worst-case SID counts quoted in the report, SARAH-3 gives about 1,300 NaN hourly timestamps out of almost 166,536, i.e. 0.78 percent, and SARAH-2 about 8,670 out of 140,232, "
    "i.e. 6.18 percent. A clean ERA5LandPlus check does not justify saying the SARAH series contain no gaps: the report says no NaN values were found in the developed ERA5LandPlus dataset, but some were found in the original "
    "files of both SARAH versions, so the ERA5LandPlus result validates that pipeline only.",
    [(PDF, "physical page 14, missing-data discussion", "SARAH-3 higher SID NaN count close to 1300 out of almost 166536 over the 19-year range, i.e. 0.78%; SARAH-2 close to 8670 out of 140232 over 16 years, i.e. 6.18%"),
     (PDF, "physical page 14, ERA5LandPlus sentence", "no NaN values were found in the developed ERA5LandPlus dataset, but some were found in the original files of both SARAH versions")])

A["23c0498d"] = ("PVGIS 5.3 was released on 22 September 2024, and the latest data year included in that release is 2023, with the radiation and meteorological series now spanning 2005 to 2023.",
    [(PDF, "physical page 13, PVGIS 5.3 Release section", "PVGIS 5.3 was released on 22 September 2024"),
     (PDF, "physical page 23, Summary and Conclusions", "the release extended the temporal coverage of the solar radiation and meteorological datasets up to the year 2023, now 2005 to 2023")])

A["701a5247"] = ("No, Table 2 does not support a finer grid. It records the solar radiation spatial resolution as 5 km for the satellite dataset and 31 km for the reanalysis dataset, and marks both as unchanged between PVGIS 5.2.1 and 5.3, "
    "so neither resolution improved in this release.",
    [(PDF, "physical page 15, Table 2, Dataset changes from PVGIS 5.2.1 to PVGIS 5.3", "solar radiation spatial resolution 5 km and reanalysis spatial resolution 31 km, both marked unchanged")])

A["a93c1a07"] = ("No. The report states that the out-dated NSRDB dataset previously available for large parts of America has now been removed from PVGIS 5.3, and that a newer version of NSRDB could be considered in the future. "
    "It also lists NSRDB among the datasets taken offline, so it cannot be described as one of the supplied 5.3 radiation datasets.",
    [(PDF, "physical page 13, PVGIS 5.3 Release section", "the out-dated NSRDB dataset previously available for large parts of America has now been removed"),
     (PDF, "physical page 11, migration note", "the JRC-ERA-Interim and NSRDB datasets have been taken offline")])

A["c14dc2ce"] = ("Counting both end years, the old range 2005 to 2020 covers 16 calendar years and the new range 2005 to 2023 covers 19. The new range is 3 years longer, which is 18.75 percent of the old range.",
    [(PDF, "physical page 12, PVGIS versions and datasets paragraph", "the datasets run from 2005 to 2020 for PVGIS 5.2.1 and from 2005 to 2023 for PVGIS 5.3"),
     (PDF, "physical page 14, SARAH temporal ranges", "the SARAH-2 series spans 16 years and SARAH-3 spans 19 years, confirming the year counts")])

A["d400e19a"] = ("The report states that data availability in PVGIS 5.3 is extended to cover 25 km of coastal waters. On that statement alone the 10 km site falls inside the extension and the 30 km site falls outside it. "
    "That is a coverage statement only: it says nothing about data quality at either site, so it cannot be turned into a promise of good data for the 10 km location or of unusable data for the 30 km one.",
    [(PDF, "physical page 13, PVGIS 5.3 Release section", "data availability is extended to cover 25 km outside the coastline and inside the water areas"),
     (PDF, "physical page 23, Summary and Conclusions", "the extension covers 25 km from the coastline of the sea and large inland water bodies")])

A["f10ceec8"] = ("No. The report says that following the introduction of 5.3, access to PVGIS 5.1 was removed from both the GUI and the API, but that users can continue to use PVGIS 5.2, and the versions section confirms that "
    "5.2.1 and 5.3 are both available online with 5.3 as the default. So 5.2.1 remains usable and it is 5.1 that is decommissioned.",
    [(PDF, "physical page 11, migration note", "access to PVGIS 5.1 was removed from the GUI and the API, however users can continue to use PVGIS 5.2"),
     (PDF, "physical page 13, PVGIS 5.3 Release section", "both PVGIS 5.2.1 and 5.3 (default) are available online, and PVGIS 5.1 is decommissioned")])

A["350ff8f9"] = ("No, that is not a fair reading. The calibration study reports a Mean Absolute Bias Error of less than 1 percent in almost all cases with the updated coefficients, against over 3.5 percent with the current coefficients, "
    "so the figure is an aggregate model-accuracy result over the tested modern crystalline silicon modules, not a per-roof error guarantee. The updated coefficients had also not been rolled into the online model in this snapshot: "
    "the study was submitted to a journal and under review, and the report says the online model will be updated once it is published.",
    [(PDF, "physical pages 17-18, PV performance modelling section", "MABE of less than 1% in almost all cases with updated coefficients against over 3.5% with the current coefficients"),
     (PDF, "physical page 18, same section", "the study was submitted to a scientific journal and is under review; once published, the online PV performance model in PVGIS will be updated")])

A["8b1ec48a"] = ("No. The default horizon calculation is based on the SRTM-3 digital elevation model at 90 m x 90 m and only accounts for shadows from nearby hills or mountains. If surrounding buildings need to be considered, the user has to insert "
    "the corresponding data manually for each case, so the neighbouring buildings must be supplied by the assessor rather than assumed to be handled.",
    [(PDF, "physical page 18, Horizon shading profiles section", "PVGIS uses the SRTM-3 DEM at 90 m x 90 m and calculates horizon shading from nearby hills or mountains; if the user needs surrounding buildings considered, that data must be inserted manually per case")])

A["fd1d8d3c"] = ("No. The report says the project to modernise the code was approved in July 2024 with the goal of releasing PVGIS 6 in mid-2025, and that the main energy-production functionalities are available via a web-API running on a "
    "development server. A working development API and a target date describe work in progress, not a launched public service, and the document records the new version as a development project.",
    [(PDF, "physical pages 23-24, Summary and Conclusions", "the goal is to release the new version PVGIS 6 in mid-2025, and the main functionalities are now available via a web-API running on a development server"),
     (PDF, "physical page 6, development projects in progress", "development projects in progress include the completion of PVGIS 6.0")])

A["241eb132"] = ("The European share of visitors falls from 69 percent to 54 percent, which is a decline of 15 percentage points, or a relative decrease of 21.74 percent of the 69 percent base. "
    "This is the report's measure of where website traffic comes from, not a statement about the share of European citizens who use solar energy.",
    [(PDF, "physical page 10, geographic breakdown of visitors", "54% of queries originate from IPs in Europe, down from 69% last year and 75% the year before")])

A["380ee610"] = ("No. Footnote 2 defines unique visitors as all views occurring from the same IP address per day, including spiders, and the report notes that this definition might be debatable. So 7.4 million is a count of "
    "daily IP-address-based visit units, not 7.4 million different people, and section 3.1 should not be cited as proving a number of distinct human users.",
    [(PDF, "physical page 11, footnote 2", "unique visitors refer to all views occurring from the same IP address per day, including spiders, and the definition might be debatable"),
     (PDF, "physical page 10, section 3.1", "7.4 million unique visitors in 2024")])

A["44e888ea"] = ("From 2023 to 2024 requests fell 18.10 percent, from 1 billion hits to 819 million, while unique visitors rose 23.33 percent, from 6 million to 7.4 million. The two moved in opposite directions.",
    [(PDF, "physical page 10, section 3.1 Internet Access", "819 million hits (total requests) and 7.4 million unique visitors in 2024, with hits down from 1 billion and visitors up from 6 million in 2023")])

A["4a234914"] = ("The API row shows 33 emails against a reported total of 194, so the API share is 17.01 percent. That cannot be read as the share of all service users who needed API help: 194 is only the number of assistance emails "
    "received by the functional mailbox, and the report itself warns that for 2024 only a fraction of those emails were sorted by subject.",
    [(PDF, "physical page 11, Table 1, Counts of emails received to the PVGIS functional mailbox", "API 33 in the 2024 column against a Total of 194"),
     (PDF, "physical page 11, section 3.2 User Queries", "for 2024 only a fraction of the emails were sorted by subject")])

A["6dce37d5"] = ("No, it is not a contradiction. Twelve months at an average of 11.4 TB per month gives 136.8 TB, which is the reported 137 TB for the whole year once rounding is applied. "
    "The graph is not a sound basis for claiming monthly demand grew over time: the report states that the traffic mix varied over the period and that the graph is only shown to give a broad idea of the data volume rather than to draw conclusions "
    "about variation over time, and it also records an overall decline in point requests this year apart from June.",
    [(PDF, "physical page 12, data volume sentence", "11.4 TB of data were provided on average monthly by PVGIS, and a total of 137 TB for the whole year"),
     (PDF, "physical page 12, caveat before the figures", "the graph is only shown to give a broad idea of the data volume generated rather than to draw conclusions of variations over time"),
     (PDF, "physical page 10, section 3.1", "an overall decline in the number of point requests this year compared to previous years, with the exception of June")])

A["eccb78f2"] = ("The PDF contains two different 2024 pairs and does not settle which is correct. Section 3.1 on Internet Access reports 819 million hits (total requests) with 7.4 million unique visitors, while the Summary and Conclusions reports "
    "963 million hits and 6 million unique visitors up to December 2024. Both pairs appear in the same document with no reconciliation, so the discrepancy should be flagged to the publisher rather than resolved by choosing one.",
    [(PDF, "physical page 10, section 3.1 Internet Access", "819 million hits (total requests) and 7.4 million unique visitors in 2024"),
     (PDF, "physical page 22, Summary and Conclusions", "963 million hits (total requests) and 6 million unique visitors up to December 2024")])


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
