"""GRDF gas statistics: regional annual table and monthly climate-correction table."""
import os, csv, json, collections

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
REG = os.path.join(SRC, "SRC_d760112284e3__records.csv")
MON = os.path.join(SRC, "SRC_2c622d61f6e8__records.csv")


def semi(path):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        hdr = next(csv.reader(fh, delimiter=";"))
        import io
        rd = csv.DictReader(fh, fieldnames=hdr, delimiter=";", quoting=csv.QUOTE_NONE)
        for r in rd:
            rows.append(r)
    return rows


reg = semi(REG)
mon = semi(MON)
print("region rows:", len(reg), "| months rows:", len(mon))
print("region years:", sorted({r["annee_consommation"] for r in reg}))
print("regions:", sorted({r["libelle_region_administrative"] for r in reg}))
print("sectors:", sorted({r["libelle_grand_secteur_activite"] for r in reg}))
print("versions:", collections.Counter(r["version"] for r in mon))
print("months range:", sorted({r["mois_annee"] for r in mon})[:3], "...", sorted({r["mois_annee"] for r in mon})[-3:])

def num(v):
    v = (v or "").strip()
    return float(v) if v not in ("", None) else None

print("\n=== 720e41c9 / 8d75f85c / ebc720ee: residential IDF / Bretagne ===")
for reg_name in ("ILE-DE-FRANCE", "BRETAGNE"):
    for yr in ("2022", "2023"):
        rows = [r for r in reg if r["libelle_region_administrative"] == reg_name
                and r["annee_consommation"] == yr and r["libelle_grand_secteur_activite"] == "Résidentiel"]
        if not rows:
            rows = [r for r in reg if r["libelle_region_administrative"] == reg_name
                    and r["annee_consommation"] == yr and "Résidentiel".lower() in r["libelle_grand_secteur_activite"].lower()]
        pts = sum(num(r["nombre_points_de_livraison"]) for r in rows)
        mwh = sum(num(r["consommation_annuelle_en_mwh"]) for r in rows)
        print(f" {reg_name} {yr}: rows={len(rows)} points={pts:.0f} MWh={mwh:.4f} per-point={mwh/pts if pts else None:.6f}")

print("\n=== monthly 2024 ===")
m24 = [r for r in mon if r["annee"] == "2024"]
print("rows 2024:", len(m24), "versions:", collections.Counter(r["version"] for r in m24))
for r in sorted(m24, key=lambda r: int(r["mois"])):
    b, c, k = num(r["consommation_brute_grdf"]), num(r["consommation_corrigee_grdf"]), num(r["correction_climatique_grdf"])
    print(f"  {r['mois_annee']} v={r['version']:20s} brut={b:9.0f} corr={c:9.0f} corr-brut={c-b:9.0f} correction={k:9.0f} diff={ (c-b)-k :8.1f}")

print("\n=== bacc0272 / d3f45957 / aa54d895 / e9cec25c ===")
jan = [r for r in m24 if r["mois"] == "1"][0]
print("jan raw GWh:", jan["consommation_brute_grdf"], "corrected:", jan["consommation_corrigee_grdf"],
      "adj pct:", round(100 * (num(jan["consommation_corrigee_grdf"]) - num(jan["consommation_brute_grdf"])) / num(jan["consommation_brute_grdf"]), 4))
big = max(m24, key=lambda r: abs(num(r["correction_climatique_grdf"])))
print("largest |correction|:", big["mois_annee"], big["correction_climatique_grdf"])
tb = sum(num(r["consommation_brute_grdf"]) for r in m24)
tc = sum(num(r["consommation_corrigee_grdf"]) for r in m24)
print("2024 totals: brut=%.0f GWh corr=%.0f GWh diff=%.0f GWh | corr/brut=%.4f%%" % (tb, tc, tc - tb, 100 * tc / tb))
print("  TWh brut=%.4f corr=%.4f" % (tb / 1000, tc / 1000))
print("\n=== 17a24aeb: P011 ratio Feb 2024 ===")
feb = [r for r in m24 if r["mois"] == "2"][0]
print(" feb p011 ratio:", feb["ratio_consommation_corrigee_consommation_brute_profil_p011_grdf"],
      "| car p011 ratio:", feb["ratio_correction_climatique_car_p011_grdf"])
print(" feb row:", {k: feb[k] for k in ("mois_annee", "consommation_brute_grdf", "consommation_corrigee_grdf", "correction_climatique_grdf")})

print("\n=== 29422909: July 2026 row ===")
j26 = [r for r in mon if r["mois_annee"].startswith("2026-07")]
for r in j26:
    b, c, k = num(r["consommation_brute_grdf"]), num(r["consommation_corrigee_grdf"]), num(r["correction_climatique_grdf"])
    print("  ", r["mois_annee"], r["version"], "brut", b, "corr", c, "corr-brut", c - b, "published correction", k, "diff", (c - b) - k)
print("available 2026 months:", sorted({r["mois_annee"] for r in mon if r["annee"] == "2026"}))
