"""Profile each supplied source file so insufficiency answers can cite real structure."""
import csv
import json
import os
import sqlite3
import struct
import sys

ROOT = r"C:\Users\TAURAHKUR\Tech4Good_data"
WORK = r"C:\Users\TAURAHKUR\Tech4Good_work"

WANT = """SRC_9d189c949620 SRC_2b362a842800 SRC_465d7f4ecc93 SRC_cac67f78bb13 SRC_4d4d5999b8ba
SRC_e962e3fc4df4 SRC_89ab1f7a4441 SRC_63cc71defad6 SRC_fe6123dfaea6 SRC_022c9f4ad7d0
SRC_37c01579003b SRC_cf3491f58108 SRC_f0fbee606ae6 SRC_6341327af7f5 SRC_d6fbb6c886a0
SRC_36c9e32d5795 SRC_157f7bbe36d1 SRC_43a81f2c544c SRC_ba4d4f7707e8 SRC_f7c1c25978c4
SRC_739c09237a6c SRC_eef2ede17e57 SRC_ab27302fdbf5 SRC_736da2a3bcf3 SRC_78ae4e9d8616
SRC_cd7894632d0a SRC_6bc0da1d4d44 SRC_8a48d73d425b SRC_a9426f7d7b10 SRC_965feae5515b
SRC_3670aa7c7878 SRC_2c9766a7c172 SRC_9478c20ac637 SRC_0de361fa3c73 SRC_38ac8a9325e9
SRC_1ca120860499 SRC_b12998e7aab5 SRC_9610497c9efb SRC_6df6aac073d6 SRC_ab3be2a176cc
SRC_802b7f615d88 SRC_1da2ffe130b7 SRC_7001d790487c SRC_132890ec7ad3 SRC_cbb06cd08102
SRC_f717c60ec3d8 SRC_5195dc68e716 SRC_300616157ffd SRC_74b554b1291a SRC_fe5a1ab1b0b3
SRC_6afa987dea8c SRC_001ef98f058f SRC_ed3535b00aaa SRC_18ad7d6486a3 SRC_ed743ed98277
SRC_85d53be174a0 SRC_e461db035eba SRC_179f38e05b94 SRC_a499bf6a5ce6 SRC_4777e72e4288
SRC_98d8b66003b6 SRC_d06cdc5bef2e SRC_5c706a161653 SRC_26d049dc8687 SRC_dd4d119167a0
SRC_9d999a4195e2 SRC_d7a61e0acc5f SRC_acc30d17ad8d SRC_6afa987dea8c""".split()


def manifest():
    with open(os.path.join(WORK, "SourceManifest.csv"), encoding="utf-8") as f:
        return {r["Source_ID"]: r["File"] for r in csv.DictReader(f)}


def profile_csv(path, max_rows=None):
    with open(path, encoding="utf-8", errors="replace", newline="") as f:
        head = f.readline().strip()
        delim = ";" if head.count(";") > head.count(",") else ","
        cols = next(csv.reader([head], delimiter=delim))
        n = 0
        first = None
        for row in csv.reader(f, delimiter=delim):
            if first is None:
                first = row
            n += 1
            if max_rows and n >= max_rows:
                break
    return {"cols": cols, "ncols": len(cols), "rows_sampled": n, "first": first, "delim": delim}


def profile_xlsx(path):
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    out = {}
    for name in wb.sheetnames[:12]:
        rows = []
        for i, r in enumerate(wb[name].iter_rows(values_only=True)):
            rows.append([str(c) for c in r if c is not None])
            if i >= 3:
                break
        out[name] = rows
    return out


def profile_sqlite(path):
    con = sqlite3.connect(path)
    cur = con.cursor()
    cur.execute("SELECT name, type FROM sqlite_master WHERE type IN ('table','view') ORDER BY name")
    items = cur.fetchall()
    out = {}
    for name, kind in items[:40]:
        try:
            cur.execute(f'SELECT COUNT(*) FROM "{name}"')
            n = cur.fetchone()[0]
        except sqlite3.Error:
            n = "?"
        cur.execute(f'PRAGMA table_info("{name}")')
        cols = [r[1] for r in cur.fetchall()]
        out[name] = {"rows": n, "cols": cols}
    con.close()
    return out


def profile_json(path):
    head = open(path, encoding="utf-8", errors="replace").read(4000)
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception:
        return {"raw_head": head[:400]}
    info = {"type": type(data).__name__}
    if isinstance(data, dict):
        info["keys"] = list(data)[:25]
        for k in ("features", "records", "data", "items"):
            if k in data and isinstance(data[k], list):
                info["list_len"] = len(data[k])
                if data[k] and isinstance(data[k][0], dict):
                    info["item_keys"] = list(data[k][0].keys())[:25]
        if isinstance(data.get("fields"), list):
            info["fields"] = data["fields"][:25]
    elif isinstance(data, list):
        info["len"] = len(data)
        if data and isinstance(data[0], dict):
            info["item_keys"] = list(data[0].keys())[:25]
            info["first"] = data[0]
    return info


def profile_tif(path):
    import rasterio
    with rasterio.open(path) as ds:
        return {"crs": str(ds.crs), "size": [ds.width, ds.height], "count": ds.count,
                "dtype": str(ds.dtypes[0]), "bounds": [round(v, 2) for v in ds.bounds],
                "res": [round(v, 6) for v in ds.res], "nodata": ds.nodata}


def profile_laz(path):
    with open(path, "rb") as f:
        head = f.read(375)
    if head[:4] != b"LASF":
        return {"error": "not LAS"}
    ver_major, ver_minor = head[24], head[25]
    offset_to_points = struct.unpack("<I", head[96:100])[0]
    n_vlr = struct.unpack("<I", head[100:104])[0]
    fmt = head[104]
    rec_len = struct.unpack("<H", head[105:107])[0]
    legacy = struct.unpack("<I", head[107:111])[0]
    return {"version": f"{ver_major}.{ver_minor}", "point_format": fmt, "record_len": rec_len,
            "legacy_point_count": legacy, "vlr_count": n_vlr, "offset_to_points": offset_to_points}


def profile_jpg(path):
    with open(path, "rb") as f:
        data = f.read()
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        seg = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return {"width": w, "height": h, "bytes": len(data)}
        i += 2 + seg
    return {"bytes": len(data)}


def main():
    mf = manifest()
    out_path = os.path.join(WORK, "profile.txt")
    with open(out_path, "w", encoding="utf-8") as out:
        for sid in WANT:
            rel = mf.get(sid)
            if not rel:
                out.write(f"== {sid} MISSING FROM MANIFEST\n")
                continue
            path = os.path.join(ROOT, rel.replace("/", os.sep))
            ext = os.path.splitext(path)[1].lower()
            out.write(f"\n== {sid} {os.path.basename(path)} ({os.path.getsize(path)/1e6:.2f} MB)\n")
            try:
                if ext in (".csv", ".txt"):
                    if ext == ".txt" and os.path.getsize(path) < 200_000:
                        out.write(open(path, encoding="utf-8", errors="replace").read()[:1200] + "\n")
                    else:
                        out.write(json.dumps(profile_csv(path, max_rows=3), ensure_ascii=False)[:1500] + "\n")
                elif ext == ".md":
                    out.write(open(path, encoding="utf-8", errors="replace").read()[:1800] + "\n")
                elif ext == ".xlsx":
                    out.write(json.dumps(profile_xlsx(path), ensure_ascii=False)[:1800] + "\n")
                elif ext == ".sqlite":
                    out.write(json.dumps(profile_sqlite(path), ensure_ascii=False)[:2500] + "\n")
                elif ext in (".json", ".geojson"):
                    out.write(json.dumps(profile_json(path), ensure_ascii=False)[:1800] + "\n")
                elif ext == ".tif":
                    out.write(json.dumps(profile_tif(path), ensure_ascii=False) + "\n")
                elif ext == ".laz":
                    out.write(json.dumps(profile_laz(path), ensure_ascii=False) + "\n")
                elif ext in (".jpg", ".jpeg"):
                    out.write(json.dumps(profile_jpg(path), ensure_ascii=False) + "\n")
                elif ext == ".xml":
                    out.write(open(path, encoding="utf-8", errors="replace").read(1200) + "\n")
                elif ext == ".pdf":
                    out.write("(pdf)\n")
                else:
                    out.write("(unhandled)\n")
            except Exception as exc:
                out.write(f"  ERROR {exc}\n")
    print("wrote", out_path)


if __name__ == "__main__":
    main()
