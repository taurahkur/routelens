"""Compute the Urban Building Energy Stock v3 CSV facts.

CSV line 1 is the header, so data record n sits on CSV line n+1. All arithmetic
is done at full precision and only rounded at the end, HALF_UP.
"""
import csv
import json
import os
import statistics
from decimal import Decimal, ROUND_HALF_UP

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources\SRC_e962e3fc4df4__urban_building_stock_datasets_21022024.csv"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\ubest\facts.json"


def r2(x):
    return float(Decimal(repr(float(x))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def fnum(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def main():
    facts = {}
    rows = []
    with open(SRC, encoding="utf-8", errors="replace", newline="") as f:
        rd = csv.reader(f)
        header = next(rd)
        idx = {h: i for i, h in enumerate(header)}
        for i, row in enumerate(rd, start=2):
            row = (row + [""] * len(header))[:len(header)]
            rows.append((i, row))
    facts["header"] = header
    facts["ncols"] = len(header)
    facts["data_rows"] = len(rows)

    def col(row, name):
        return row[idx[name]]

    def num(row, name):
        return fnum(col(row, name))

    areas = [col(r, "Total_Building_Area") for _, r in rows]
    facts["Total_Building_Area_distinct"] = len(set(areas))
    facts["Total_Building_Area_distinct_numeric"] = len({fnum(a) for a in areas if fnum(a) is not None})

    weather = {}
    for _, r in rows:
        w = col(r, "Weather_File")
        weather[w] = weather.get(w, 0) + 1
    facts["weather_counts"] = weather

    rating_disagree = 0
    examples = []
    for ln, r in rows:
        s = col(r, "Simple_Building_Energy_Rating").strip()
        b = col(r, "Building_Energy_Rating").strip()
        if not s or not b:
            continue
        if s[0].upper() != b[0].upper():
            rating_disagree += 1
            if len(examples) < 4:
                examples.append([ln, s, b])
    facts["rating_disagree"] = rating_disagree
    facts["rating_disagree_examples"] = examples

    hv = [(ln, num(r, "HVAC_Efficiency")) for ln, r in rows]
    hv = [(ln, v) for ln, v in hv if v is not None]
    facts["hvac_min"] = min(v for _, v in hv)
    facts["hvac_max"] = max(v for _, v in hv)
    facts["hvac_below_045"] = sum(1 for _, v in hv if v < 0.45)
    facts["hvac_above_4"] = sum(1 for _, v in hv if v > 4)
    facts["hvac_rows"] = len(hv)

    eui = [(ln, num(r, "Energy_Use_Intensity")) for ln, r in rows]
    eui = [(ln, v) for ln, v in eui if v is not None]
    facts["eui_rows"] = len(eui)
    facts["eui_mean_all"] = statistics.fmean(v for _, v in eui)
    by_w = {}
    for ln, r in rows:
        v = num(r, "Energy_Use_Intensity")
        if v is None:
            continue
        by_w.setdefault(col(r, "Weather_File"), []).append(v)
    facts["eui_weather_means"] = {k: statistics.fmean(v) for k, v in by_w.items()}
    facts["eui_weather_counts"] = {k: len(v) for k, v in by_w.items()}
    facts["equal_weight_of_group_means"] = statistics.fmean(list(facts["eui_weather_means"].values()))

    hist = [num(r, "Energy_Use_Intensity") for _, r in rows
            if col(r, "Weather_File") == "Historical" and num(r, "Energy_Use_Intensity") is not None]
    facts["historical_eui_mean"] = statistics.fmean(hist) if hist else None
    ren = {}
    for _, r in rows:
        if col(r, "Weather_File") != "Historical":
            continue
        v = num(r, "Energy_Use_Intensity")
        if v is None:
            continue
        ren.setdefault(col(r, "Renewable_Energy_Usage"), []).append(v)
    facts["historical_by_renewable"] = {k: {"n": len(v), "mean": statistics.fmean(v)} for k, v in ren.items()}

    def shortlisted(r):
        return (col(r, "Weather_File").strip() == "Historical"
                and col(r, "Building_Type").strip() == "Terraced"
                and col(r, "Renewable_Energy_Usage").strip() == "Yes"
                and (num(r, "HVAC_Efficiency") or -1) >= 3.5
                and (num(r, "Wall_Insulation_U-Value") or 1e9) <= 0.35)

    sl = []
    for ln, r in rows:
        if not shortlisted(r):
            continue
        sl.append({"line": ln, "eui": num(r, "Energy_Use_Intensity"),
                   "hvac": num(r, "HVAC_Efficiency"),
                   "wall": num(r, "Wall_Insulation_U-Value")})
    facts["shortlist_count"] = len(sl)
    fx = sorted(sl, key=lambda d: (d["eui"], d["line"]))
    facts["shortlist_lowest"] = fx[0] if fx else None
    facts["shortlist_36th_full_precision"] = fx[35] if len(fx) >= 36 else None
    rnd = sorted(sl, key=lambda d: (round(d["eui"], 2), d["line"]))
    facts["shortlist_36th_rounded_2dp"] = rnd[35] if len(rnd) >= 36 else None
    if len(fx) >= 36 and len(rnd) >= 36:
        facts["same_36th"] = fx[35]["line"] == rnd[35]["line"]
    facts["shortlist_hvac_gt4_excluded"] = sum(1 for d in sl if d["hvac"] > 4)
    facts["shortlist_after_hvac_le4"] = sum(1 for d in sl if d["hvac"] <= 4)

    def rec(line_number):
        for ln, r in rows:
            if ln == line_number:
                return r
        return None

    out = {}
    keep = ("Simple_Building_Energy_Rating", "Weather_File", "Building_Type",
            "Renewable_Energy_Usage", "HVAC_Efficiency", "Domestic_Hot_Water_Usage",
            "Lighting_Density", "Equipment_Density", "Window_to_Wall_Ratio",
            "Total_Building_Area", "Total_Heating_Energy", "Water_Systems_Energy",
            "Interior_Lighting_Energy", "Interior_Equipment_Energy", "Heating_Energy",
            "Photovoltaic_Power", "Total_Electricity_Energy",
            "Electricity_Primary_Conversion_Factor", "Heating_Primary_Conversion_Factor",
            "Energy_Use_Intensity", "Wall_Insulation_U-Value")
    for ln in (2, 3, 4):
        r = rec(ln)
        d = {"csv_line": ln}
        for name in keep:
            d[name] = col(r, name)
        out[ln] = d
    facts["records"] = out

    r2d = out[2]
    n2 = lambda k: float(r2d[k])
    calc = ((n2("Total_Heating_Energy") / n2("HVAC_Efficiency") * n2("Heating_Primary_Conversion_Factor"))
            + n2("Total_Electricity_Energy") * n2("Electricity_Primary_Conversion_Factor")) / n2("Total_Building_Area")
    facts["line2_formula"] = {
        "calculated": calc, "calculated_r2": r2(calc),
        "reported": n2("Energy_Use_Intensity"), "reported_r2": r2(n2("Energy_Use_Intensity")),
        "difference": calc - n2("Energy_Use_Intensity"),
        "match_to_2dp": r2(calc) == r2(n2("Energy_Use_Intensity")),
    }

    hpw = n2("Heating_Energy") + n2("Water_Systems_Energy")
    facts["line2_heating_plus_water"] = {
        "sum": hpw, "sum_r2": r2(hpw),
        "total_heating_energy": n2("Total_Heating_Energy"),
        "gap": n2("Total_Heating_Energy") - hpw,
    }

    r3 = out[3]
    n3 = lambda k: float(r3[k])
    comp = n3("Interior_Lighting_Energy") + n3("Interior_Equipment_Energy") - n3("Photovoltaic_Power")
    facts["line3_electricity"] = {
        "lighting_plus_equipment_minus_pv": comp, "comp_r2": r2(comp),
        "reported_total_electricity": n3("Total_Electricity_Energy"),
        "gap": n3("Total_Electricity_Energy") - comp,
        "gap_r2": r2(n3("Total_Electricity_Energy") - comp),
    }

    dens = float(out[2]["Lighting_Density"])
    power_w = dens * 160.5
    facts["hypothetical_lighting"] = {
        "density_W_m2": dens, "area_m2": 160.5,
        "installed_power_W": power_w, "installed_power_kW": power_w / 1000.0,
        "hours": 2670, "annual_energy_kWh": power_w / 1000.0 * 2670,
    }

    rate = float(out[2]["Domestic_Hot_Water_Usage"])
    lday = rate * 160.5
    lyear = lday * 365
    useful = lyear * 4.186 * 35.0
    facts["hypothetical_dhw"] = {
        "rate_L_m2_day": rate, "area_m2": 160.5,
        "litres_per_day": lday, "litres_per_year": lyear,
        "useful_kWh": useful / 3600.0,
        "input_kWh_at_0.8": useful / 3600.0 / 0.8,
    }

    w3, w4 = float(out[3]["Window_to_Wall_Ratio"]), float(out[4]["Window_to_Wall_Ratio"])
    facts["hypothetical_wwr"] = {
        "wwr_line3_pct": w3, "wwr_line4_pct": w4, "wall_m2": 41.2,
        "glazed_line3": 41.2 * w3 / 100.0, "glazed_line4": 41.2 * w4 / 100.0,
        "increase": 41.2 * (w4 - w3) / 100.0,
    }

    e3, e4 = float(out[3]["Energy_Use_Intensity"]), float(out[4]["Energy_Use_Intensity"])
    facts["line3_vs_line4"] = {
        "eui_line3": e3, "eui_line4": e4,
        "pct_change_4_to_3": (e3 - e4) / e4 * 100.0,
        "type3": out[3]["Building_Type"], "type4": out[4]["Building_Type"],
        "area3": out[3]["Total_Building_Area"], "area4": out[4]["Total_Building_Area"],
        "hvac3": out[3]["HVAC_Efficiency"], "hvac4": out[4]["HVAC_Efficiency"],
        "renew3": out[3]["Renewable_Energy_Usage"], "renew4": out[4]["Renewable_Energy_Usage"],
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(facts, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(facts, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
