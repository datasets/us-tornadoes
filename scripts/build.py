"""Build US tornadoes from the NOAA Storm Prediction Center severe weather database.

archive/1950-2025_actual_tornadoes.csv
    https://www.spc.noaa.gov/wcm/data/1950-2025_actual_tornadoes.csv
    (one row per tornado; a tornado crossing state lines is one row, sg = 1)
-> data/tornadoes.csv  one row per tornado
-> data/annual.csv     counts, strong and violent tornadoes, deaths and injuries per year

Field meanings: archive/SPC_severe_database_description.pdf.
Run: python3 scripts/build.py
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# SPC: all times converted to CST (3) except 9 = GMT and unknown; a few rows carry other codes (0, 6).
TZ = {"3": "CST", "9": "GMT"}


def coord(v):
    # SPC uses 0 where an end point was not recorded.
    return "" if float(v) == 0 else f"{float(v):.4f}".rstrip("0").rstrip(".")


def main():
    with open(ROOT / "archive" / "1950-2025_actual_tornadoes.csv", newline="") as f:
        raw = list(csv.DictReader(f))
    assert all(r["sg"] == "1" for r in raw), "expected whole-track rows only"
    raw.sort(key=lambda r: (r["date"], r["time"], r["st"], r["om"]))
    rows, years = [], defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])
    for i, r in enumerate(raw, 1):
        mag = int(r["mag"])
        scale = "EF" if r["date"] >= "2007-02-01" else "F"
        rating = "" if mag < 0 else str(mag)
        rows.append([i, r["om"], r["date"], r["time"], TZ.get(r["tz"], "unknown"), r["st"], scale, rating, r["fc"] == "1",
                     int(r["fat"]), int(r["inj"]), coord(r["slat"]), coord(r["slon"]), coord(r["elat"]), coord(r["elon"]),
                     f"{float(r['len']):g}", r["wid"], int(r["ns"])])
        y = years[int(r["yr"])]
        y[0] += 1
        y[1] += mag >= 3
        y[2] += mag >= 4
        y[3] += mag == 5
        y[4] += mag < 0
        y[5] += int(r["fat"])
        y[6] += int(r["inj"])
    assert len(rows) >= 73000, len(rows)
    with open(ROOT / "data" / "tornadoes.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "spc_number", "date", "time", "time_zone", "state", "scale", "rating", "rating_estimated", "deaths", "injuries",
                    "start_lat", "start_lon", "end_lat", "end_lon", "length_miles", "width_yards", "states_crossed"])
        w.writerows(rows)
    with open(ROOT / "data" / "annual.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "tornadoes", "strong_ef3_plus", "violent_ef4_plus", "ef5", "unrated", "deaths", "injuries"])
        for yr in sorted(years):
            w.writerow([yr] + years[yr])
    print(f"{len(rows)} tornadoes, {min(years)}-{max(years)}")


if __name__ == "__main__":
    main()
