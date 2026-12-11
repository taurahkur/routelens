"""Answers for the 12 Kenya road-safety report questions."""
import json, csv

PDF = "SRC_78771532494d"
PAGEMAP = "SRC_f92efb06582c"
ATTR = "SRC_38966ab70608"
GUIDE = "SRC_e8127c3e9140"
A = {}

A["0044bdd2"] = ("Taking the report literally, a US$2 per day fall that equals a 46 percent reduction implies a pre-intervention repair cost of about US$4.35 per day (2 / 0.46) and a post-intervention figure of about US$2.35 per day. "
    "These are rough back-of-envelope values: the report gives a single rounded pair, so the before figure inherits the rounding and should not be quoted as a measured average.",
    [(PDF, "page 23, Monitoring in Small Firms section", "repair costs decreased by US$2 per day (46 percent)"),
     (GUIDE, "SourceGuide.txt", "the supplied file is a cover-omitted excerpt; physical excerpt pages are valid citations")])

A["10005598"] = ("Applying the report's Nairobi shares to 1,000 deaths and 2,000 injuries would attribute 550 deaths (55 percent) and 1,060 injuries (53 percent) to the 200 high-risk locations. "
    "This is only a scaling of the published shares and assumes the same mix as the 2012 to 2018 Nairobi analysis.",
    [(PDF, "page 11, early findings from the analysis of RTCs in Nairobi from 2012-2018", "200 high-risk locations in Nairobi represent 55% of the deaths and 53% of the injuries across the city")])

A["1f2196ba"] = ("The 71 percent figure is not national. It comes from the early findings of the Nairobi crash analysis for 2012 to 2018, where 71 percent of RTC deaths were pedestrians. "
    "A defensible headline is therefore '71 percent of road-traffic crash deaths in Nairobi between 2012 and 2018 were pedestrians', which keeps both the place and the period.",
    [(PDF, "page 11, box of early findings from the analysis of RTCs in Nairobi from 2012-2018", "71% of RTC deaths are pedestrians"),
     (PDF, "page 11, same box heading", "the findings relate to Nairobi RTCs from 2012-2018")])

A["29606bcf"] = ("Of 870,000 transport-related tweets, 45,000 were reports of crashes, which is 5.17 percent, and those 45,000 reports represent 30,000 unique crashes, i.e. 1.5 reports per distinct crash.",
    [(PDF, "page 6, multiyear crash dataset derived from X tweets", "870,000 transport-related tweets, of which 45,000 were reports of crashes, which represent 30,000 unique crashes")])

A["2a717a40"] = ("What is missing is the spillover in the other direction. The report states that reductions during curfew hours were offset, indeed can be fully offset, by an increase in crashes in the hours before the curfew, "
    "when people rushed home and driving speeds rose. So a summary that only reports fewer crashes during curfew hours omits the pre-curfew increase that determines the net effect on total road deaths.",
    [(PDF, "pages 25-26, The Unintended Consequences of Curfews on Road Safety", "reductions during curfew hours can be fully offset by an increase in crashes during the hours before the curfew, attributed to increased driving speed")])

A["39ebdbbd"] = ("The two figures are 0.3 percentage points apart, and that gap is consistent with rounding rather than a contradiction. Both statements describe the same finding - the share of Kenya's crash fatalities occurring in the eight "
    "highest-crash counties - with 45.7 percent carried at one decimal place and 46 percent rounded to a whole number.",
    [(PDF, "page 10, paragraph on risk mapping", "45.7 percent of fatalities in Kenya occur in 8 (out of 47) counties"),
     (PDF, "page 7, multiyear dataset for fatal crashes", "the eight counties with the highest number of crashes represent 46 percent of fatalities across Kenya")])

A["41fbafa1"] = ("The figure is titled Top Eight High-Risk Counties in Kenya, 2021-23, sourced from the 2021-23 national crash-fatality records shared by the National Police Service with NTSA. "
    "Its colour scale carries the risk-mapping measure the report describes, the number of fatal crashes per kilometre along corridor segments, so the red end of the legend marks the highest-risk corridor segments where the most fatal "
    "crashes per kilometre are recorded, and the cooler end the lower-risk segments. The eight county names are drawn as map labels inside the figure image, so they are not recoverable from the text layer of this excerpt.",
    [(PDF, "page 9, Figure 2 caption", "Figure 2. Top Eight High-Risk Counties in Kenya, 2021-23, source 2021-23 data shared by National Police Service with NTSA on national crash fatalities"),
     (PDF, "page 16, Crash Maps and Risk Mapping section", "risk mapping targets corridor road segments with the highest number of fatal crashes per kilometer"),
     (GUIDE, "SourceGuide.txt", "physical excerpt pages are valid citations and PageMap relates them to the original pages")])

A["4d72e11f"] = ("Of the 77 minibuses in the passenger-feedback pilot, telematics devices were installed on 25, which is 32.47 percent, and 52 minibuses collected passenger feedback without any telematics device. "
    "Collecting feedback on the vehicles without devices still matters because the crowdsourced ratings and open-ended comments carried information the sensors cannot: why a driver may be driving unsafely, such as tiredness or distraction, "
    "and passenger preferences beyond safety.",
    [(PDF, "page 24, Pilot Data on Passenger Feedback and Telematics Data for Matatus", "passengers provided feedback across 77 minibuses, and on 25 of these vehicles telematics devices were installed"),
     (PDF, "page 24, same section", "open-ended comments give information on why a vehicle may be at risk of unsafe driving and on passenger preferences beyond safety")])

A["5f8d6e69"] = ("It matters a great deal. The report records that passengers did not respond to safety information they received privately, but after large signs were erected across the transit station publicising that these companies were being tracked with GPS, "
    "consumers who had received the safety pamphlet became more likely to choose the safe bus, and safety improved among the lowest-performing companies, including a 25 percent drop in speeding alerts. "
    "So private information alone produced no change, while public disclosure changed behaviour.",
    [(PDF, "pages 23-24, Providing information on markets section", "passengers do not respond to the safety information they receive privately; after signs publicising GPS tracking were erected, behavioural changes materialized including a 25 percent drop in speeding alerts")])

A["8be76725"] = ("No, that would be misleading. The 15,000 paper-based NPS reports and the 30,000 crowdsourced crashes come from different sources covering overlapping ground, so the same crash can appear in both and the sums cannot be added. "
    "They also differ in scope: the crowdsourced set covers Nairobi for 2012 to 2023 and is already deduplicated from 45,000 tweets to 30,000 unique crashes. The combined summary should report the two sources separately, or state that deduplicated "
    "union of the sources is unknown from the supplied text.",
    [(PDF, "page 6, multiyear crash dataset derived from X tweets", "870,000 transport-related tweets, of which 45,000 were crash reports representing 30,000 unique crashes, for Nairobi 2012-23"),
     (PDF, "page 6, national paper reports", "15,000 paper-based reports containing crash information"),
     (PDF, "page 10, digitizing of paper crash records", "the digitized NPS paper records were combined with crowdsourcing and private sector data into one crash map")])

A["ac0f2f90"] = ("It should say that 35 percent of deaths occurred within 20 metres of a matatu (minibus) stop. The slide as written reverses the direction of the statistic: the finding is about where deaths happen relative to stops, "
    "not about the share of stops that caused a fatal crash, and it carries no causal claim that a stop causes a crash.",
    [(PDF, "page 11, box of early findings from the analysis of RTCs in Nairobi from 2012-2018", "35% of deaths are within 20 meters of a matatu (minibus) stop")])

A["c68a97aa"] = ("125 of 255 is 49.02 percent, so calling that group 'half' is a rounding to the nearest convenient fraction. The number of firms outside that information-recipient group is 130.",
    [(PDF, "page 23, Monitoring in Small Firms section", "a monitoring device for 255 firms, with information provided to half (125) the firms in the sample"),
     (PDF, "page 23, same section", "255 - 125 = 130 firms were not in the information-recipient group, so 125/255 = 49.02%")])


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
