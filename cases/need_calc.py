"""NEED 2024 quantitative answers."""
import os, openpyxl

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
wb = openpyxl.load_workbook(os.path.join(SRC, "SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx"), data_only=True)
sc = openpyxl.load_workbook(os.path.join(SRC, "SRC_86a14458ffab__Consumption_headline_Scotland_2024.xlsx"), data_only=True)


def read(ws, year):
    hdr = next(r for r in range(1, 12) if ws.cell(row=r, column=1).value == "Year")
    titles = {c: ws.cell(row=hdr - 1, column=c).value for c in range(1, 40)
              if isinstance(ws.cell(row=hdr - 1, column=c).value, str)}
    out, cur, acc = {}, None, {}
    for c in range(1, 40):
        if c in titles:
            if cur:
                out[cur] = acc
            cur, acc = titles[c].strip(), {}
        if cur is None:
            continue
        label = ws.cell(row=hdr, column=c).value
        if label is None:
            continue
        for r in range(hdr + 1, ws.max_row + 1):
            if ws.cell(row=r, column=1).value == year:
                acc[str(label).strip()] = ws.cell(row=r, column=c).value
                break
    if cur:
        out[cur] = acc
    return out


g = read(wb["Table_5"], 2024)
e = read(wb["Table_6"], 2024)
fa = read(wb["Table_1"], 2024)
s = read(sc["Table_3"], 2024)

gn = g[[k for k in g if "Number" in k][0]]
gm = g[[k for k in g if "Mean" in k][0]]
gmd = g[[k for k in g if "Median" in k][0]]
en = e[[k for k in e if "Number" in k][0]]
fn = fa[[k for k in fa if "Number" in k][0]]
fm = fa[[k for k in fa if "Mean" in k][0]]
sn = s[[k for k in s if "Number" in k][0]]
sm = s[[k for k in s if "Mean" in k][0]]

mean_all, med_all = gm["All dwellings"], gmd["All dwellings"]
print("EW 2024 gas all dwellings: n=%d mean=%.6f median=%.6f" % (gn["All dwellings"], mean_all, med_all))
print("185c14fc  mean=%.1f median=%.1f  mean above median=%.4f%%" % (mean_all, med_all, 100 * (mean_all - med_all) / med_all))
det, pbf = gm["Detached"], gm["Purpose built flat"]
print("1d6a4082  detached=%.1f flat=%.1f diff=%.1f ratio=%.4f" % (det, pbf, det - pbf, det / pbf))
tw = gn["All dwellings"] * mean_all / 1e12
print("3127a6d0  %d x %.6f kWh = %.6e kWh = %.2f TWh" % (gn["All dwellings"], mean_all, gn["All dwellings"] * mean_all, tw))
base = 80 * det + 120 * pbf
save = base * 0.12
print("45ef6630  base=%.4f kWh save=%.4f kWh = %.2f MWh cost=%.2f GBP" % (base, save, save / 1000, save * 0.07))
print("9ee9edec  elec n=%d gas n=%d diff=%d" % (en["All dwellings"], gn["All dwellings"], en["All dwellings"] - gn["All dwellings"]))
scd = sm["Detached"]
print("b8a01e53  SC detached=%.1f EW detached=%.1f scots above EW=%.4f%%" % (scd, det, 100 * (scd - det) / det))
print("bc6e84f3  houses=%d flats=%d sum=%d total=%d" % (gn["All houses"], gn["All flats"],
      gn["All houses"] + gn["All flats"], gn["All dwellings"]))
n1, n2 = fn["50 or less"], fn["51 - 100"]
m1, m2 = fm["50 or less"], fm["51 - 100"]
comb = (n1 * m1 + n2 * m2) / (n1 + n2)
print("ff20fcab  n1=%d m1=%.6f  n2=%d m2=%.6f  combined n=%d mean=%.6f -> %.1f" % (n1, m1, n2, m2, n1 + n2, comb, comb))
print("  weighted-by-count check:", round(comb, 4))
print("\nSC all dwellings gas 2024: n=%d mean=%.6f" % (sn["All dwellings"], sm["All dwellings"]))
print("EW all dwellings count matches Table_1:", gn["All dwellings"] == fn["All dwellings"])
