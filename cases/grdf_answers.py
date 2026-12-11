"""Answers for the 10 GRDF gas-statistics questions."""
import json, csv

REG = "SRC_d760112284e3"
REGJ = "SRC_a5221da998c8"
MON = "SRC_2c622d61f6e8"
MONJ = "SRC_fecc47785380"
META_M = "SRC_059cdbb8cd36"
META_R = "SRC_f96336b9f842"
DEF = "SRC_caab194617f5"
GUIDE = "SRC_dc100a94ccc0"
A = {}

A["17a24aeb"] = ("The combination is not usable as a personal bill correction. The published P011 ratio is a monthly aggregate ratio: for February 2024 the profile-P011 ratio of corrected to raw consumption is 1.136, "
    "and the separate climate-correction ratio for P011 is 1.128. Multiplying 125 MWh by 1.136 would give 142.0 MWh in that illustrative arithmetic, but the ratio describes the average relationship across the "
    "network for that profile and month, not a customer-specific climate correction, so it cannot be applied to one bill as if it were measured for that customer.",
    [(MON, "records.csv, row mois_annee 2024-02-01, column ratio_consommation_corrigee_consommation_brute_profil_p011_grdf", "profile P011 ratio 1.136 for February 2024"),
     (MON, "records.csv, row mois_annee 2024-02-01, column ratio_correction_climatique_car_p011_grdf", "climate-correction ratio for P011 is 1.128"),
     (META_M, "DatasetMetadata.json, fields list", "the ratio fields are documented as consumption ratios per profile, a network-level quantity")])

A["29422909"] = ("For the July 2026 row the corrected consumption is 5,442 GWh and the raw consumption 5,386 GWh, so subtracting raw from corrected gives 56 GWh, while the separately published correction_climatique_grdf "
    "field shows 55 GWh. The two differ by 1 GWh, which is a rounding difference rather than a real gap, and the row is marked version Definitive. The same 1 GWh discrepancy appears in January 2024, which is marked "
    "Definitive corrigee, so the correction column is not always an exact arithmetic restatement of corrected minus raw.",
    [(MON, "records.csv, row mois_annee 2026-07-01", "consommation_brute_grdf 5386, consommation_corrigee_grdf 5442 and correction_climatique_grdf 55, a 1 GWh difference"),
     (MON, "records.csv, row mois_annee 2024-01-01", "brut 40429, corrigee 40524 and correction 94, again 1 GWh apart, with version Definitive corrigee")])

A["377d1f5b"] = ("The supplied definitions attachment cannot settle the reference period from this snapshot: the eight-page PDF is an image-only document, and extracting its text yields no readable sentences, so the new reference climate "
    "and its basis are not machine-readable here. What the supplied tables do establish is that a climate-correction reference is applied month by month and that the correction changed in magnitude across 2024, so any "
    "before-and-after comparison must state which reference climate each figure uses rather than treating all corrected values as a single series.",
    [(DEF, "correction_climatique_definitions_v2_pdf.pdf, all eight pages", "the attachment is image-based with no extractable text, so the reference-period statements cannot be read from the supplied bytes"),
     (GUIDE, "SourceGuide.txt, second paragraph", "the definitions PDF is an unchanged attachment and is largely image-based; absent extracted text does not mean its pages are empty"),
     (MON, "records.csv, column correction_climatique_grdf by month", "the correction ranges from -1587 GWh in September 2024 to +7792 GWh in February 2024, confirming a reference-climate adjustment is applied")])

A["720e41c9"] = ("Residential gas use in Ile-de-France in 2023 was 10,676.2 kWh per delivery point: 24,748,592.78 MWh across 2,318,107 delivery points, which is 10.676208 MWh per point.",
    [(REG, "records.csv, row annee_consommation 2023, libelle_region_administrative ILE-DE-FRANCE, libelle_grand_secteur_activite Residentiel", "consommation_annuelle_en_mwh 24748592.78 and nombre_points_de_livraison 2318107, giving 10.676208 MWh per point")])

A["8d75f85c"] = ("No, they did not change at the same rate. Total residential consumption in Ile-de-France fell 5.54 percent between 2022 and 2023, from 26,200,821.77 MWh to 24,748,592.78 MWh, "
    "while use per delivery point fell only 3.98 percent, from 11,119.3 kWh to 10,676.2 kWh, because the number of delivery points also fell from 2,356,345 to 2,318,107.",
    [(REG, "records.csv, rows for ILE-DE-FRANCE Residentiel in 2022 and 2023", "26200821.77 MWh over 2356345 points in 2022 and 24748592.78 MWh over 2318107 points in 2023"),
     (REG, "records.csv, same rows", "total change -5.5427% against per-point change -3.9846%")])

A["aa54d895"] = ("On annual totals, the climate-corrected GRDF consumption is 103.51 percent of raw consumption for 2024: 232,846 GWh corrected against 224,951 GWh raw, so the correction adds 3.51 percent "
    "when the twelve monthly totals are summed rather than averaged month by month.",
    [(MON, "records.csv, all twelve rows with annee 2024, columns consommation_brute_grdf and consommation_corrigee_grdf", "totals 224951 GWh raw and 232846 GWh corrected, so 232846/224951 = 103.5097%")])

A["bacc0272"] = ("For January 2024 GRDF reports 40,429 GWh of raw network consumption and 40,524 GWh of climate-corrected consumption. The adjustment is +95 GWh, which is 0.235 percent of the raw figure.",
    [(MON, "records.csv, row mois_annee 2024-01-01, columns consommation_brute_grdf and consommation_corrigee_grdf", "40429 and 40524 GWh, a difference of 95 GWh or 0.235% of raw")])

A["d3f45957"] = ("The largest climate correction in magnitude during 2024 is February, with a signed correction of +7,792 GWh, i.e. corrected consumption exceeds raw consumption by that amount.",
    [(MON, "records.csv, rows with annee 2024, column correction_climatique_grdf", "February 2024 is +7792 GWh, the largest absolute value; the smallest is -1587 GWh in September 2024")])

A["e9cec25c"] = ("Rolling up all twelve months of 2024 gives 224.951 TWh of raw GRDF consumption and 232.846 TWh of climate-corrected consumption. The corrected total is 7,895 GWh higher.",
    [(MON, "records.csv, all twelve rows with annee 2024", "sum of consommation_brute_grdf is 224951 GWh and of consommation_corrigee_grdf is 232846 GWh, a 7895 GWh difference")])

A["ebc720ee"] = ("In 2023 residential gas use per delivery point was 10,676.2 kWh in Ile-de-France and 7,725.6 kWh in Bretagne: 3,911,369.02 MWh over 506,287 points. Bretagne is therefore 27.64 percent below "
    "Ile-de-France, and Ile-de-France is 1.38 times the Bretagne figure.",
    [(REG, "records.csv, row annee_consommation 2023, ILE-DE-FRANCE Residentiel", "24748592.78 MWh over 2318107 points = 10.676208 MWh per point"),
     (REG, "records.csv, row annee_consommation 2023, BRETAGNE Residentiel", "3911369.022 MWh over 506287 points = 7.725596 MWh per point, which is 27.6373% below Ile-de-France")])

A["11a6a660_placeholder"] = ("", [])


def merge():
    src = list(csv.DictReader(open("Test.csv", encoding="utf-8")))
    pref = {}
    for r in src:
        pref.setdefault(r["ID"][:8], []).append(r["ID"])
    out = json.load(open("answers.json", encoding="utf-8"))
    added = 0
    for k, (ans, ev) in A.items():
        if not ans:
            continue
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
