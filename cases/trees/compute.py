"""Compute facts for the monthly energy table, the certificate snapshots and the two tree inventories."""
import csv
import json
import os

S = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
MONTHLY = S + r"\SRC_1ca120860499__historic-monthly.csv"
CERT = {
    2022: S + r"\SRC_7001d790487c__certificates-2022.csv",
    2023: S + r"\SRC_132890ec7ad3__certificates-2023.csv",
    2025: S + r"\SRC_cbb06cd08102__certificates-2025.csv",
}
DCC = S + r"\SRC_a9426f7d7b10__DCC.json"
DLR = S + r"\SRC_3670aa7c7878__DLR.json"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\trees\facts.json"

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
TALL = {"15 to 20m", "20 to 25m", "Over 25m"}
POOR = "Poor (Low Vitality/Extensive Defects)"


def num(x):
    x = (x or "").strip().replace(",", "")
    try:
        return float(x)
    except ValueError:
        return None


def blank(v):
    return v is None or (isinstance(v, str) and v.strip() == "")


def main():
    f = {}

    rows = list(csv.reader(open(MONTHLY, encoding="utf-8-sig")))
    header = rows[0]
    f["monthly_header"] = header
    years = header[1:]
    rec, order, totals_row = {}, [], None
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        label = r[0].strip()
        if label.lower().startswith("total"):
            totals_row = {years[i]: r[i + 1] for i in range(len(years))}
            continue
        rec[label] = {years[i]: r[i + 1] for i in range(len(years))}
        order.append(label)
    f["monthly_labels"] = order
    months = order

    monthly = {}
    for y in years:
        vals = [(m, num(rec[m][y])) for m in months]
        populated = [(m, v) for m, v in vals if v is not None]
        monthly[y] = {
            "populated": len(populated),
            "blank": [m for m, v in vals if v is None],
            "sum": sum(v for _, v in populated),
            "peak": max(populated, key=lambda p: p[1]) if populated else None,
        }
    f["monthly"] = monthly
    f["monthly_totals_row"] = totals_row

    def sub(y, months):
        return sum(num(rec[m][y]) or 0 for m in months)

    f["monthly_jan_apr"] = {"2010": sub("2010", months[:4]), "2011": sub("2011", months[:4])}
    a, b = f["monthly_jan_apr"]["2010"], f["monthly_jan_apr"]["2011"]
    f["monthly_jan_apr"]["pct_change"] = (b - a) / a * 100.0 if a else None
    f["monthly_all_years"] = {y: monthly[y]["sum"] for y in years}

    certs = {}
    for y, p in CERT.items():
        rws = list(csv.reader(open(p, encoding="utf-8-sig")))
        hdr = rws[0]
        certs[y] = [dict(zip(hdr, r)) for r in rws[1:] if r]
    f["cert_rows"] = {y: len(d) for y, d in certs.items()}
    AREA = "Total m" + chr(178)
    HEAT = "Heating kWh/m" + chr(178) + "/yr"
    ELEC = "Electricity kWh/m" + chr(178) + "/yr"
    f["cert_columns"] = list(certs[2025][0].keys()) if certs[2025] else []

    def byname(year, name):
        return [r for r in certs[year] if r["Building"].strip() == name]

    f["civic_ids"] = {y: [r["ID"] for r in byname(y, "Civic Offices")] for y in certs}
    f["civic_rows"] = {y: [(r["ID"], r[AREA], r[HEAT], r[ELEC]) for r in byname(y, "Civic Offices")] for y in certs}

    def proxy(r):
        try:
            return float(r[AREA]) * float(r[HEAT])
        except (TypeError, ValueError):
            return None

    top = sorted([r for r in certs[2025] if r[HEAT]], key=lambda r: -float(r[HEAT]))[:3]
    f["cert_2025_top_heating"] = [(r["Building"], r[HEAT], r[AREA], proxy(r)) for r in top]
    f["cert_2025_civic"] = [(r["Building"], r[HEAT], r[AREA], proxy(r)) for r in byname(2025, "Civic Offices")]
    f["cert_2025_coolock"] = [(r["Building"], r[HEAT], r[AREA], proxy(r)) for r in certs[2025] if "Coolock" in r["Building"]]
    idmap = {}
    for y, data in certs.items():
        for r in data:
            if r["Building"].strip() == "Civic Offices":
                for yy, dd in certs.items():
                    for r2 in dd:
                        if r2["ID"] == r["ID"]:
                            idmap.setdefault(r["ID"], {})[yy] = r2["Building"]
    f["civic_id_owners"] = idmap
    common = None
    for y in certs:
        names = {r["Building"].strip() for r in certs[y]}
        common = names if common is None else (common & names)
    f["common_cohort"] = sorted(common) if common else []

    # ---------- DLR ----------
    dlr = json.load(open(DLR, encoding="utf-8"))
    f["dlr_rows"] = len(dlr)
    f["dlr_607"] = [{k: r.get(k) for k in ("Tree_code", "Common_nam", "Tree_locn", "Site_name",
                                           "Act_height", "Height", "Act_spread", "Spread", "Trunk", "Age")}
                    for r in dlr if r.get("Tree_code") == 607][:3]
    mx = max(r["Act_height"] for r in dlr if isinstance(r["Act_height"], (int, float)))
    f["dlr_max_act_height"] = {
        "value": mx,
        "records": [(r["Tree_code"], r["Common_nam"], r["Act_height"], r["Height"], r["Site_name"])
                    for r in dlr if r["Act_height"] == mx]}
    excl = ["Stump", "Vacant tree pit", "Unknown - Dead"]
    f["dlr_excluded"] = {e: sum(1 for r in dlr if r["Common_nam"] == e) for e in excl}
    f["dlr_excluded_total"] = sum(f["dlr_excluded"].values())
    f["dlr_remaining_after_exclusion"] = len(dlr) - f["dlr_excluded_total"]
    f["dlr_zero_act_height"] = sum(1 for r in dlr if r["Act_height"] == 0)
    f["dlr_zero_not_stump"] = sum(1 for r in dlr if r["Act_height"] == 0 and r["Common_nam"] != "Stump")
    f["dlr_height_gt0"] = sum(1 for r in dlr if isinstance(r["Height"], (int, float)) and r["Height"] > 0)
    f["dlr_act_gt0"] = sum(1 for r in dlr if isinstance(r["Act_height"], (int, float)) and r["Act_height"] > 0)
    h4 = [r for r in dlr if r["Height"] == 4]
    acts = [r["Act_height"] for r in h4 if isinstance(r["Act_height"], (int, float))]
    f["dlr_height_code4"] = {"n": len(h4), "act_min": min(acts) if acts else None,
                             "act_max": max(acts) if acts else None}

    # ---------- DCC ----------
    dcc = json.load(open(DCC, encoding="utf-8"))
    f["dcc_rows"] = len(dcc)
    f["dcc_condition_counts"] = {}
    for r in dcc:
        k = str(r.get("Condition"))
        f["dcc_condition_counts"][k] = f["dcc_condition_counts"].get(k, 0) + 1
    poor = sum(1 for r in dcc if r.get("Condition") == POOR)
    with_cond = sum(1 for r in dcc if not blank(r.get("Condition")))
    f["dcc_poor"] = {"n": poor, "pct_all": poor / len(dcc) * 100.0,
                     "recorded_n": with_cond,
                     "pct_recorded": poor / with_cond * 100.0 if with_cond else None}
    f["dcc_age_counts"] = {}
    for r in dcc:
        k = str(r.get("Age"))
        f["dcc_age_counts"][k] = f["dcc_age_counts"].get(k, 0) + 1
    f["dcc_poor_no_tall_band"] = sum(1 for r in dcc if r.get("Condition") == POOR and r.get("Height") not in TALL)
    screen = [r for r in dcc if r.get("Condition") == POOR and r.get("Height") in TALL
              and r.get("Species") != "Suitable Planting Location"]
    f["dcc_screen"] = {"n": len(screen), "with_street": sum(1 for r in screen if not blank(r.get("Street")))}
    acer = [r for r in dcc if isinstance(r.get("Species"), str) and r["Species"].startswith("Acer ")]
    acer_poor = sum(1 for r in acer if r.get("Condition") == POOR)
    f["dcc_acer"] = {"n": len(acer), "poor": acer_poor, "pct": acer_poor / len(acer) * 100.0 if acer else None}
    f["dcc_dead"] = sum(1 for r in dcc if r.get("Condition") == "Dead" or r.get("Age") == "Dead")
    f["dcc_stump"] = sum(1 for r in dcc if r.get("Age") == "Stump" or r.get("Condition") == "Stump")
    f["dcc_height_counts"] = {}
    for r in dcc:
        k = str(r.get("Height"))
        f["dcc_height_counts"][k] = f["dcc_height_counts"].get(k, 0) + 1
    f["dcc_species_suitable"] = sum(1 for r in dcc if r.get("Species") == "Suitable Planting Location")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()


