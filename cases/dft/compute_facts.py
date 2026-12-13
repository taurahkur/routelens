"""Derive the answer facts for the DfT STATS19 question cluster."""
import datetime as dt
import json
import sqlite3

DB = r"C:\Users\TAURAHKUR\Tech4Good_work\dft\stats19.db"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\dft\facts.json"

MP = "1"          # Metropolitan Police
WM = "20"         # West Midlands
TV = "43"         # Thames Valley
HANTS = "44"      # Hampshire
BUS = "11"        # Bus or coach (17 or more passenger seats)


def main():
    con = sqlite3.connect(DB)
    c = con.cursor()

    def one(sql, args=()):
        c.execute(sql, args)
        return c.fetchone()[0]

    f = {}

    f["totals"] = {
        "collisions": one("SELECT COUNT(*) FROM collision"),
        "vehicles": one("SELECT COUNT(*) FROM vehicle"),
        "casualties": one("SELECT COUNT(*) FROM casualty"),
        "distinct_collision_ids_collision": one("SELECT COUNT(DISTINCT collision_index) FROM collision"),
        "distinct_collision_ids_vehicle": one("SELECT COUNT(DISTINCT collision_index) FROM vehicle"),
        "distinct_collision_ids_casualty": one("SELECT COUNT(DISTINCT collision_index) FROM casualty"),
    }

    # ---------- bus / coach, Metropolitan Police ----------
    bus_collisions_mp = one(
        "SELECT COUNT(DISTINCT collision_index) FROM vehicle WHERE vehicle_type=? AND collision_index IN "
        "(SELECT collision_index FROM collision WHERE police_force=?)", (BUS, MP))
    bus_vehicles_mp = one(
        "SELECT COUNT(*) FROM vehicle WHERE vehicle_type=? AND collision_index IN "
        "(SELECT collision_index FROM collision WHERE police_force=?)", (BUS, MP))
    f["bus_mp"] = {"collisions": bus_collisions_mp, "vehicle_records": bus_vehicles_mp}

    # casualties in any collision where at least one bus/coach appears
    in_bus_collision = {}
    for code, name in [("2", "passenger"), ("3", "pedestrian")]:
        in_bus_collision[name] = one(
            "SELECT COUNT(*) FROM casualty WHERE casualty_class=? AND collision_index IN "
            "(SELECT collision_index FROM vehicle WHERE vehicle_type=? AND collision_index IN "
            " (SELECT collision_index FROM collision WHERE police_force=?))", (code, BUS, MP))
    in_bus_collision["any"] = one(
        "SELECT COUNT(*) FROM casualty WHERE collision_index IN "
        "(SELECT collision_index FROM vehicle WHERE vehicle_type=? AND collision_index IN "
        " (SELECT collision_index FROM collision WHERE police_force=?))", (BUS, MP))
    f["casualties_in_bus_collision_mp"] = in_bus_collision

    # casualties whose own vehicle_reference points at a bus/coach record
    linked = {}
    for code, name in [("2", "passenger"), ("3", "pedestrian")]:
        linked[name] = one(
            "SELECT COUNT(*) FROM casualty ca WHERE ca.casualty_class=? AND EXISTS ("
            " SELECT 1 FROM vehicle v WHERE v.collision_index=ca.collision_index"
            " AND v.vehicle_reference=ca.vehicle_reference AND v.vehicle_type=?)"
            " AND ca.collision_index IN (SELECT collision_index FROM collision WHERE police_force=?)",
            (code, BUS, MP))
    linked["any"] = one(
        "SELECT COUNT(*) FROM casualty ca WHERE EXISTS ("
        " SELECT 1 FROM vehicle v WHERE v.collision_index=ca.collision_index"
        " AND v.vehicle_reference=ca.vehicle_reference AND v.vehicle_type=?)"
        " AND ca.collision_index IN (SELECT collision_index FROM collision WHERE police_force=?)",
        (BUS, MP))
    f["casualties_linked_to_bus_mp"] = linked

    # ---------- e-scooter ----------
    f["escooter_mp"] = {
        "vehicle_records": one(
            "SELECT COUNT(*) FROM vehicle WHERE escooter_flag='1' AND collision_index IN "
            "(SELECT collision_index FROM collision WHERE police_force=?)", (MP,)),
        "vehicle_collisions": one(
            "SELECT COUNT(DISTINCT collision_index) FROM vehicle WHERE escooter_flag='1' AND collision_index IN "
            "(SELECT collision_index FROM collision WHERE police_force=?)", (MP,)),
        "casualty_records": one(
            "SELECT COUNT(*) FROM casualty WHERE escooter_flag='1' AND collision_index IN "
            "(SELECT collision_index FROM collision WHERE police_force=?)", (MP,)),
        "casualty_collisions": one(
            "SELECT COUNT(DISTINCT collision_index) FROM casualty WHERE escooter_flag='1' AND collision_index IN "
            "(SELECT collision_index FROM collision WHERE police_force=?)", (MP,)),
    }
    f["casualty_type_23_gb"] = one("SELECT COUNT(*) FROM casualty WHERE casualty_type='23'")
    f["casualty_type_23_gb_collisions"] = one(
        "SELECT COUNT(DISTINCT collision_index) FROM casualty WHERE casualty_type='23'")

    # ---------- Thames Valley / Hampshire severity ----------
    for pf, name in [(TV, "thames_valley"), (HANTS, "hampshire")]:
        rec_serious = one("SELECT COUNT(*) FROM casualty WHERE casualty_severity='2' AND collision_index IN "
                          "(SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        adj = one("SELECT SUM(COALESCE(CAST(casualty_adjusted_severity_serious AS REAL),0)) FROM casualty "
                  "WHERE collision_index IN (SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        fatal = one("SELECT COUNT(*) FROM casualty WHERE casualty_severity='1' AND collision_index IN "
                    "(SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        n_all = one("SELECT COUNT(*) FROM casualty WHERE collision_index IN "
                    "(SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        n_ib = one("SELECT COUNT(*) FROM casualty WHERE casualty_injury_based='1' AND collision_index IN "
                   "(SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        zero_on_fatal = one(
            "SELECT COUNT(*) FROM casualty WHERE casualty_severity='1' AND "
            "COALESCE(CAST(casualty_adjusted_severity_serious AS REAL),0)=0 AND collision_index IN "
            "(SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        null_adj = one("SELECT COUNT(*) FROM casualty WHERE casualty_adjusted_severity_serious IS NULL "
                       "AND collision_index IN (SELECT collision_index FROM collision WHERE police_force=?)", (pf,))
        f[name] = {
            "recorded_serious": rec_serious,
            "adjusted_serious": round(adj, 6),
            "difference": round(adj - rec_serious, 6),
            "fatalities": fatal,
            "casualties_all": n_all,
            "injury_based": n_ib,
            "injury_based_pct": round(100.0 * n_ib / n_all, 4),
            "fatal_with_zero_adjustment": zero_on_fatal,
            "null_adjustment": null_adj,
            "adjusted_plus_fatal": round(adj + fatal, 6),
        }

    # ---------- West Midlands child casualties ----------
    wm_rows = one("SELECT COUNT(*) FROM casualty WHERE collision_index IN "
                  "(SELECT collision_index FROM collision WHERE police_force=?)", (WM,))
    under16 = one("SELECT COUNT(*) FROM casualty WHERE CAST(age_of_casualty AS INTEGER) BETWEEN 0 AND 15 "
                  "AND collision_index IN (SELECT collision_index FROM collision WHERE police_force=?)", (WM,))
    age_missing = one("SELECT COUNT(*) FROM casualty WHERE age_of_casualty='-1' AND collision_index IN "
                      "(SELECT collision_index FROM collision WHERE police_force=?)", (WM,))
    age_zero = one("SELECT COUNT(*) FROM casualty WHERE age_of_casualty='0' AND collision_index IN "
                   "(SELECT collision_index FROM collision WHERE police_force=?)", (WM,))
    known = wm_rows - age_missing
    f["wm_children"] = {
        "all_casualties": wm_rows, "under16": under16, "age_missing": age_missing,
        "age_zero": age_zero, "known_age": known,
        "pct_all": round(100.0 * under16 / wm_rows, 4),
        "pct_known": round(100.0 * under16 / known, 4),
    }

    # child weekday time windows: Mon-Fri, 08:00-08:59 or 15:00-15:59
    c.execute("SELECT ca.collision_index, co.date, co.time, ca.casualty_class FROM casualty ca "
              "JOIN collision co ON co.collision_index=ca.collision_index "
              "WHERE co.police_force=? AND CAST(ca.age_of_casualty AS INTEGER) BETWEEN 0 AND 15", (WM,))
    win_rows = []
    for ci, d, t, cls in c.fetchall():
        try:
            day, mon, yr = (int(x) for x in d.split("/"))
            hh, mm = (int(x) for x in t.split(":"))
            when = dt.date(yr, mon, day)
        except (ValueError, AttributeError):
            continue
        if when.weekday() >= 5:
            continue
        mins = hh * 60 + mm
        if 8 * 60 <= mins < 9 * 60 or 15 * 60 <= mins < 16 * 60:
            win_rows.append((ci, cls))
    peds = sum(1 for _, cls in win_rows if cls == "3")
    f["wm_child_window"] = {
        "casualties": len(win_rows),
        "collisions": len({ci for ci, _ in win_rows}),
        "pedestrians": peds,
        "pedestrian_pct": round(100.0 * peds / len(win_rows), 4) if win_rows else 0.0,
    }

    # ---------- calendar checks ----------
    def mp_day(date_str):
        return one("SELECT COUNT(*) FROM collision WHERE police_force=? AND date=?", (MP, date_str))

    f["mp_calendar"] = {
        "sunday_0000_0200": one(
            "SELECT COUNT(*) FROM collision WHERE police_force=? AND day_of_week='1' "
            "AND time >= '00:00' AND time < '02:00'", (MP,)),
        "date_03042025": mp_day("03/04/2025"),
        "date_04032025": mp_day("04/03/2025"),
        "date_30032025": mp_day("30/03/2025"),
        "date_30032025_interpreted": "30 March 2025 by day/month/year",
    }

    # day_of_week code vs calendar date across GB
    c.execute("SELECT collision_index, date, day_of_week FROM collision")
    disagree = []
    unparsable = 0
    for ci, d, dow in c.fetchall():
        try:
            day, mon, yr = (int(x) for x in d.split("/"))
            when = dt.date(yr, mon, day)
        except (ValueError, AttributeError):
            unparsable += 1
            continue
        expected = 1 if when.weekday() == 6 else when.weekday() + 2
        if str(expected) != str(dow).strip():
            disagree.append((ci, d, dow, expected))
    f["dow_check"] = {
        "checked": f["totals"]["collisions"] - unparsable,
        "unparsable_dates": unparsable,
        "disagreements": len(disagree),
        "examples": disagree[:8],
    }

    # ---------- revisions ----------
    f["revisions"] = {
        "change_rows": one("SELECT COUNT(*) FROM revisions"),
        "distinct_accident_ids": one("SELECT COUNT(DISTINCT accident_index) FROM revisions"),
        "variables": [r[0] for r in c.execute(
            "SELECT variable, COUNT(*) FROM revisions GROUP BY 1 ORDER BY 2 DESC").fetchall()],
        "target_199850A310813": [dict(zip(
            ["accident_index", "accident_year", "accident_ref_no", "police_force", "vehicle_reference",
             "casualty_reference", "variable", "previously_published_value", "replacement_value",
             "effective_date_of_change"], r)) for r in c.execute(
            "SELECT * FROM revisions WHERE accident_index=?", ("199850A310813",)).fetchall()],
    }

    json.dump(f, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(f, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
