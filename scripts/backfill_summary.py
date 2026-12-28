#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Backfill monthly CSV archives and build docs/api/*.json + README.md from existing data/YYYY-MM-DD.json files.
Run once after upgrading the repository so all 200+ historical daily snapshots immediately power the dashboard & APIs.
"""
import csv
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from aqi_crawler import (
    CSV_FIELDS,
    aqi_meta,
    build_advice,
    build_summary_and_city_apis,
    clean_num,
    parse_aqi,
    render_readme,
)
from cities import CITIES, CITY_BY_CN


def backfill_all():
    os.chdir(ROOT)
    os.makedirs(os.path.join("data", "hourly"), exist_ok=True)

    daily_files = sorted(glob.glob(os.path.join("data", "????-??-??.json")))
    if not daily_files:
        print("No data/YYYY-MM-DD.json files found.")
        return

    # Group historical snapshots by YYYY-MM and backfill CSVs without duplicating existing rows
    by_month = {}
    latest_rows = []
    latest_time = ""

    for fp in daily_files:
        date_str = os.path.basename(fp).replace(".json", "")
        ym = date_str[:7]
        try:
            with open(fp, "r", encoding="utf-8") as f:
                obj = json.load(f)
        except Exception:
            continue
        upd = obj.get("update_time") or f"{date_str} 12:00"
        latest_time = upd
        snapshot_rows = []

        for item in obj.get("data", []):
            cn = item.get("city", "")
            info = CITY_BY_CN.get(cn)
            if not info:
                continue
            aqi_str, aqi_num = parse_aqi(item.get("aqi"))
            level, level_key, icon = aqi_meta(aqi_num)
            rec = {
                "city": cn,
                "en": info["en"],
                "region": info["region"],
                "aqi": aqi_str,
                "aqi_num": aqi_num,
                "level": level,
                "level_key": level_key,
                "icon": icon,
                "pm25": clean_num(item.get("pm25")),
                "pm10": clean_num(item.get("pm10")),
                "o3": clean_num(item.get("o3")),
                "no2": clean_num(item.get("no2")),
                "so2": clean_num(item.get("so2")),
                "co": clean_num(item.get("co")),
                "temp": clean_num(item.get("temp")),
                "humidity": clean_num(item.get("humidity")),
                "wind": clean_num(item.get("wind")),
                "dominant": item.get("dominant") or "-",
                "station_time": "",
                "advice": build_advice(aqi_num),
                "forecast": [],
            }
            snapshot_rows.append(rec)
            by_month.setdefault(ym, []).append((upd, rec))

        # Fill any missing cities from the expanded 72-city list as offline for latest snapshot
        if fp == daily_files[-1]:
            seen = {r["city"] for r in snapshot_rows}
            for c in CITIES:
                if c["cn"] not in seen:
                    snapshot_rows.append(
                        {
                            "city": c["cn"],
                            "en": c["en"],
                            "region": c["region"],
                            "aqi": "停更",
                            "aqi_num": 0,
                            "level": "停更",
                            "level_key": "offline",
                            "icon": "⚪",
                            "pm25": "-",
                            "pm10": "-",
                            "o3": "-",
                            "no2": "-",
                            "so2": "-",
                            "co": "-",
                            "temp": "-",
                            "humidity": "-",
                            "wind": "-",
                            "dominant": "-",
                            "station_time": "",
                            "advice": build_advice(0),
                            "forecast": [],
                        }
                    )
            snapshot_rows.sort(key=lambda x: (x["aqi_num"] == 0, x["aqi_num"], x["city"]))
            latest_rows = snapshot_rows

    # Write/append monthly CSVs
    total_written = 0
    for ym, entries in sorted(by_month.items()):
        csv_path = os.path.join("data", "hourly", f"{ym}.csv")
        existing = set()
        exists = os.path.exists(csv_path)
        if exists:
            with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    existing.add(((row.get("timestamp") or "")[:13], row.get("city") or ""))

        to_add = []
        for upd, r in entries:
            key = (upd[:13], r["city"])
            if key in existing:
                continue
            existing.add(key)
            to_add.append(
                {
                    "timestamp": upd,
                    "city": r["city"],
                    "en": r["en"],
                    "region": r["region"],
                    "aqi": r["aqi_num"] if r["aqi_num"] > 0 else "",
                    "level": r["level"],
                    "pm25": "" if r["pm25"] == "-" else r["pm25"],
                    "pm10": "" if r["pm10"] == "-" else r["pm10"],
                    "o3": "" if r["o3"] == "-" else r["o3"],
                    "no2": "" if r["no2"] == "-" else r["no2"],
                    "so2": "" if r["so2"] == "-" else r["so2"],
                    "co": "" if r["co"] == "-" else r["co"],
                    "temp": "" if r["temp"] == "-" else r["temp"],
                    "humidity": "" if r["humidity"] == "-" else r["humidity"],
                    "wind": "" if r["wind"] == "-" else r["wind"],
                    "dominant": "" if r["dominant"] == "-" else r["dominant"],
                }
            )
        if to_add:
            mode = "a" if exists else "w"
            enc = "utf-8" if exists else "utf-8-sig"
            with open(csv_path, mode, encoding=enc, newline="") as f:
                w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
                if not exists:
                    w.writeheader()
                w.writerows(to_add)
            total_written += len(to_add)

    latest_payload, summary_payload = build_summary_and_city_apis(latest_rows, latest_time)
    render_readme(latest_payload, summary_payload)
    print(
        f"Backfill complete: processed {len(daily_files)} daily snapshots, added {total_written} CSV rows, generated docs/api/*.json and README.md."
    )


if __name__ == "__main__":
    backfill_all()
