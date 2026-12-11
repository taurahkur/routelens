"""NEED 2024: locate tables by title and pull the 2024 rows."""
import os, openpyxl, math

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
BOOKS = {"EW": "SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx",
         "SC": "SRC_86a14458ffab__Consumption_headline_Scotland_2024.xlsx"}


def find_sheet(wb, needle):
    for ws in wb.worksheets:
        if ws.title.lower().startswith("table"):
            for r in range(1, 8):
                v = ws.cell(row=r, column=1).value
                if isinstance(v, str) and needle.lower() in v.lower():
                    return ws
    return None


def blocks(ws, year_row=7, hdr_row=8):
    """return {block_title: {label: value}} for the year, using header row 8? -> use given rows"""
    return None


def read(ws, year):
    # find the header row containing 'Year'
    hdr = None
    for r in range(1, 12):
        vals = [ws.cell(row=r, column=c).value for c in range(1, 40)]
        if vals and vals[0] == "Year":
            hdr = r
            break
    titles = {}
    for c in range(1, 40):
        v = ws.cell(row=hdr - 1, column=c).value
        if isinstance(v, str) and v.strip():
            titles[c] = v.strip()
    out, cur, acc = {}, None, {}
    for c in range(1, 40):
        if c in titles:
            if cur:
                out[cur] = acc
            cur, acc = titles[c], {}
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


for tag, f in BOOKS.items():
    wb = openpyxl.load_workbook(os.path.join(SRC, f), data_only=True)
    print("=" * 30, tag)
    for needle in ("by property type", "by floor area"):
        ws = find_sheet(wb, needle)
        if ws is None:
            print("  no sheet for", needle)
            continue
        print(f"  sheet {ws.title} :: {needle}")
        b = read(ws, 2024)
        for t, d in b.items():
            if "2024" in t or "Table" in t:
                pass
            print("   ", t)
            for k, v in d.items():
                print(f"        {k:24s} {v}")
