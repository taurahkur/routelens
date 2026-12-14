"""Compute the remaining Montreal, certificate and GeoJSON facts."""
import csv
import json
import os
import subprocess

S = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
CUR = S + r"\SRC_0de361fa3c73__current.csv"
HIST = S + r"\SRC_6df6aac073d6__history.csv"
COVER = S + r"\SRC_802b7f615d88__coverage.csv"
DICT = S + r"\SRC_38ac8a9325e9__dictionary.pdf"
CAT = S + r"\SRC_1da2ffe130b7__catalogue.json"
G22 = S + r"\SRC_001ef98f058f__certificates-2022.geojson"
G25 = S + r"\SRC_ed3535b00aaa__certificates-2025.geojson"
CERTS = {2022: S + r"\SRC_7001d790487c__certificates-2022.csv",
         2023: S + r"\SRC_132890ec7ad3__certificates-2023.csv",
         2025: S + r"\SRC_cbb06cd08102__certificates-2025.csv"}
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\mtl\facts.json"
PDFTOTEXT = r"C:\Users\TAURAHKUR\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdftotext.exe"


def main():
    f = {}

    with open(CUR, encoding="utf-8", errors="replace", newline="") as fh:
        rd = csv.reader(fh)
        hdr = next(rd)
        idx = {h: i for i, h in enumerate(hdr)}
        inv, pairs = {}, {}
        blank_dhp = le0_dhp = total = 0
        for row in rd:
            total += 1
            t = (row[idx["INV_TYPE"]] or "").strip()
            inv[t] = inv.get(t, 0) + 1
            key = (t, (row[idx["EMP_NO"]] or "").strip())
            pairs[key] = pairs.get(key, 0) + 1
            d = (row[idx["DHP"]] or "").strip()
            if d == "":
                blank_dhp += 1
            else:
                try:
                    if float(d.replace(",", ".")) <= 0:
                        le0_dhp += 1
                except ValueError:
                    pass
    f["current"] = {"rows": total, "inv_type": inv, "blank_dhp": blank_dhp, "dhp_le_0": le0_dhp,
                    "distinct_pairs": len(pairs),
                    "dup_pairs": sum(1 for v in pairs.values() if v > 1),
                    "dup_rows": sum(v for v in pairs.values() if v > 1)}

    with open(HIST, encoding="utf-8", errors="replace", newline="") as fh:
        rd = csv.reader(fh)
        hdr = next(rd)
        idx = {h: i for i, h in enumerate(hdr)}
        n, seen, le0 = 0, set(), 0
        for row in rd:
            n += 1
            seen.add(((row[idx["RAD_TYPE"]] or "").strip(), (row[idx["RAD_EMP_NO"]] or "").strip()))
            d = (row[idx["RAD_DHP"]] or "").strip()
            if d:
                try:
                    if float(d.replace(",", ".")) <= 0:
                        le0 += 1
                except ValueError:
                    pass
    f["history"] = {"rows": n, "distinct_type_emp": len(seen), "dhp_le_0": le0}

    cov = list(csv.DictReader(open(COVER, encoding="utf-8-sig")))
    f["coverage_rows"] = len(cov)
    f["coverage_columns"] = list(cov[0].keys()) if cov else []
    f["coverage_sample"] = [dict(r) for r in cov[:3]]
    f["coverage_outremont"] = [dict(r) for r in cov if "Outremont" in str(r)]
    f["coverage_ile_bizard"] = [dict(r) for r in cov if "Bizard" in str(r) or "Genevi" in str(r)]

    try:
        txt = subprocess.run([PDFTOTEXT, "-layout", DICT, "-"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace").stdout
        f["dictionary_text"] = txt[:5000]
    except Exception as exc:
        f["dictionary_text"] = "ERROR " + repr(exc)

    cj = json.load(open(CAT, encoding="utf-8"))
    res = cj.get("result", {})
    f["catalogue_metas"] = res.get("metas", {})
    f["catalogue_has_records"] = res.get("has_records")
    f["catalogue_feature_count"] = res.get("features")

    certs = {}
    for y, p in CERTS.items():
        rws = list(csv.reader(open(p, encoding="utf-8-sig")))
        h = rws[0]
        certs[y] = [dict(zip(h, r)) for r in rws[1:] if r]
    f["cert_counts"] = {y: len(d) for y, d in certs.items()}
    f["cert_distinct_buildings"] = {y: len({r["Building"].strip() for r in d}) for y, d in certs.items()}
    common = None
    for y in certs:
        names = {r["Building"].strip() for r in certs[y]}
        common = names if common is None else (common & names)
    f["cert_common"] = len(common) if common else 0

    for tag, p in (("2022", G22), ("2025", G25)):
        d = json.load(open(p, encoding="utf-8"))
        feats = d.get("features", [])
        f["geojson_" + tag] = {
            "features": len(feats),
            "with_geometry": sum(1 for x in feats if x.get("geometry")),
            "with_coordinates": sum(1 for x in feats
                                    if x.get("geometry") and x["geometry"].get("coordinates") not in (None, [])),
            "props": sorted(feats[0]["properties"].keys()) if feats else []}

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str)[:7000])


if __name__ == "__main__":
    main()
