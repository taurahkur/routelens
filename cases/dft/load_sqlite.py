"""Load the 2025 STATS19 snapshot into a local SQLite database for querying."""
import csv
import os
import sqlite3

D = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
DB = r"C:\Users\TAURAHKUR\Tech4Good_work\dft\stats19.db"

FILES = {
    "collision": "SRC_e2c1af58e0f2__dft-road-casualty-statistics-collision-2025.csv",
    "vehicle": "SRC_a1c476447c98__dft-road-casualty-statistics-vehicle-2025.csv",
    "casualty": "SRC_65a39d9d2386__dft-road-casualty-statistics-casualty-2025.csv",
    "revisions": "SRC_19af4c6b9290__dft-road-casualty-statistics-historical-revisions-data.csv",
}


def load():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    cur = con.cursor()
    for table, fname in FILES.items():
        path = os.path.join(D, fname)
        with open(path, encoding="utf-8-sig", newline="") as fh:
            rd = csv.reader(fh)
            header = next(rd)
            cols = []
            for h in header:
                c = h.strip().replace(" ", "_").replace("-", "_").lower()
                if not c or c[0].isdigit():
                    c = "c_" + c
                cols.append(c)
            # everything as TEXT so identifiers keep leading zeros and codes stay verbatim
            cur.execute(f"DROP TABLE IF EXISTS {table}")
            cur.execute(f"CREATE TABLE {table} ({', '.join(chr(34) + c + chr(34) + ' TEXT' for c in cols)})")
            placeholders = ",".join("?" * len(cols))
            batch, n = [], 0
            for row in rd:
                if len(row) != len(cols):
                    row = (row + [""] * len(cols))[:len(cols)]
                batch.append(row)
                n += 1
                if len(batch) >= 20000:
                    cur.executemany(f"INSERT INTO {table} VALUES ({placeholders})", batch)
                    batch = []
            if batch:
                cur.executemany(f"INSERT INTO {table} VALUES ({placeholders})", batch)
        print(f"{table}: {n} rows, {len(cols)} cols")
    con.commit()

    for sql in [
        "CREATE INDEX idx_col_idx ON collision(collision_index)",
        "CREATE INDEX idx_col_pf ON collision(police_force)",
        "CREATE INDEX idx_veh_idx ON vehicle(collision_index)",
        "CREATE INDEX idx_cas_idx ON casualty(collision_index)",
        "CREATE INDEX idx_cas_vr ON casualty(collision_index, vehicle_reference)",
    ]:
        cur.execute(sql)
    con.commit()
    print("indexes built")
    con.close()


if __name__ == "__main__":
    load()
