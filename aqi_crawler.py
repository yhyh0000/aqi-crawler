#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
China Air Quality Open Data, Live API & SVG Badges Crawler
- Fetches 72 Chinese cities concurrently from WAQI API with automatic fallback stations
- Extracts 3-5 day pollutant forecast (PM2.5 / PM10 / O3) and computes life/health advice
- Appends hourly time-series into monthly CSVs (data/hourly/YYYY-MM.csv) without overwriting
- Keeps backward-compatible daily snapshot (data/YYYY-MM-DD.json)
- Publishes token-free static JSON APIs (docs/api/) + embeddable SVG badges (docs/badges/)
- Renders a rich bilingual README.md with live badges, MCP quickstart & leaderboard
"""
import argparse
import concurrent.futures
import csv
import datetime
import glob
import html
import json
import os
import ssl
import time
import urllib.request
from collections import defaultdict

from cities import CITIES, CITY_BY_CN

BJT = datetime.timezone(datetime.timedelta(hours=8))
REPO_SLUG = os.environ.get("GITHUB_REPOSITORY", "yhyh0000/aqi-crawler")
PAGES_BASE = os.environ.get(
    "AQI_PAGES_BASE",
    f"https://{REPO_SLUG.split('/')[0]}.github.io/{REPO_SLUG.split('/')[1]}",
)

CSV_FIELDS = [
    "timestamp",
    "city",
    "en",
    "region",
    "aqi",
    "level",
    "pm25",
    "pm10",
    "o3",
    "no2",
    "so2",
    "co",
    "temp",
    "humidity",
    "wind",
    "dominant",
]

LEVEL_COLORS = {
    "good": ("#10b981", "10b981"),
    "moderate": ("#d97706", "d97706"),
    "usg": ("#ea580c", "ea580c"),
    "unhealthy": ("#dc2626", "dc2626"),
    "very_unhealthy": ("#7e22ce", "7e22ce"),
    "hazardous": ("#7f1d1d", "7f1d1d"),
    "offline": ("#94a3b8", "94a3b8"),
}


def parse_aqi(val):
    if val is None:
        return ("停更", 0)
    if isinstance(val, (int, float)):
        iv = int(round(val))
        return (iv, iv) if iv > 0 else ("停更", 0)
    s = str(val).strip()
    if s in ("", "-", "N/A", "null", "停更"):
        return ("停更", 0)
    try:
        iv = int(round(float(s)))
        return (iv, iv) if iv > 0 else ("停更", 0)
    except Exception:
        return ("停更", 0)


def aqi_meta(num):
    if num <= 0:
        return ("停更", "offline", "⚪")
    if num <= 50:
        return ("优", "good", "🟢")
    if num <= 100:
        return ("良", "moderate", "🟡")
    if num <= 150:
        return ("轻度污染", "usg", "🟠")
    if num <= 200:
        return ("中度污染", "unhealthy", "🔴")
    if num <= 300:
        return ("重度污染", "very_unhealthy", "🟣")
    return ("严重污染", "hazardous", "🟤")


def build_advice(aqi_num):
    if aqi_num <= 0:
        return {
            "summary": "站点暂未回报数据，请参考邻近城市",
            "outdoor": "待更新",
            "window": "待更新",
            "mask": "按需",
            "purifier": "按需",
        }
    if aqi_num <= 50:
        return {
            "summary": "空气清新，非常适宜各类户外活动与开窗通风",
            "outdoor": "非常适宜",
            "window": "建议开窗",
            "mask": "无需佩戴",
            "purifier": "无需开启",
        }
    if aqi_num <= 100:
        return {
            "summary": "空气质量良好，大多数人群可正常户外运动",
            "outdoor": "适宜运动",
            "window": "可适当通风",
            "mask": "一般无需",
            "purifier": "敏感人群可选",
        }
    if aqi_num <= 150:
        return {
            "summary": "轻度污染，儿童、老人及呼吸敏感人群应减少长时间户外剧烈运动",
            "outdoor": "减少剧烈运动",
            "window": "短时通风",
            "mask": "敏感人群佩戴",
            "purifier": "建议开启",
        }
    if aqi_num <= 200:
        return {
            "summary": "中度污染，外出建议佩戴防护口罩，尽量转为室内活动",
            "outdoor": "不建议户外",
            "window": "尽量关闭",
            "mask": "建议佩戴 KN95",
            "purifier": "建议中高档",
        }
    return {
        "summary": "重度及以上污染，避免户外停留，紧闭门窗并持续开启空气净化器",
        "outdoor": "避免外出",
        "window": "紧闭门窗",
        "mask": "必须佩戴 KN95",
        "purifier": "强力持续开启",
    }


def clean_num(val):
    if val is None or val == "" or val == "-":
        return "-"
    if isinstance(val, (int, float)):
        return round(val, 1) if isinstance(val, float) else val
    try:
        f = float(val)
        return int(f) if f.is_integer() else round(f, 1)
    except Exception:
        return "-"


def parse_forecast(data_obj, today_str):
    """Extract upcoming 5 days of daily PM2.5 / PM10 / O3 forecasts from WAQI response."""
    daily = (data_obj.get("forecast") or {}).get("daily") or {}
    by_day = {}
    for pol in ("pm25", "pm10", "o3"):
        for item in daily.get(pol) or []:
            day = item.get("day")
            if not day or day < today_str:
                continue
            slot = by_day.setdefault(day, {"day": day})
            slot[pol] = {
                "avg": clean_num(item.get("avg")),
                "min": clean_num(item.get("min")),
                "max": clean_num(item.get("max")),
            }
    days = [by_day[k] for k in sorted(by_day.keys())[:5]]
    return days


def query_waqi_feed(feed_id, token, ctx, retries=2):
    url = f"https://api.waqi.info/feed/{feed_id}/?token={token}"
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "China-AQI-OpenData/2.1"})
            with urllib.request.urlopen(req, timeout=12, context=ctx) as resp_obj:
                resp = json.loads(resp_obj.read().decode("utf-8", errors="ignore"))
            if resp.get("status") == "ok":
                return resp.get("data") or {}
        except Exception:
            if attempt < retries:
                time.sleep(0.7 * (attempt + 1))
    return None


def fetch_city(city_info, token, today_str):
    cn = city_info["cn"]
    en = city_info["en"]
    region = city_info["region"]
    feeds = [en] + list(city_info.get("fallbacks") or [])
    ctx = ssl._create_unverified_context()

    best_data = None
    best_aqi = ("停更", 0)
    used_feed = en

    for feed_id in feeds:
        d = query_waqi_feed(feed_id, token, ctx)
        if not d:
            continue
        aqi_str, aqi_num = parse_aqi(d.get("aqi"))
        if best_data is None:
            best_data = d
            best_aqi = (aqi_str, aqi_num)
            used_feed = feed_id
        if aqi_num > 0:
            best_data = d
            best_aqi = (aqi_str, aqi_num)
            used_feed = feed_id
            break

    if best_data:
        iaqi = best_data.get("iaqi", {}) or {}
        aqi_str, aqi_num = best_aqi
        level, level_key, icon = aqi_meta(aqi_num)
        return {
            "city": cn,
            "en": en,
            "region": region,
            "aqi": aqi_str,
            "aqi_num": aqi_num,
            "level": level,
            "level_key": level_key,
            "icon": icon,
            "pm25": clean_num(iaqi.get("pm25", {}).get("v")),
            "pm10": clean_num(iaqi.get("pm10", {}).get("v")),
            "o3": clean_num(iaqi.get("o3", {}).get("v")),
            "no2": clean_num(iaqi.get("no2", {}).get("v")),
            "so2": clean_num(iaqi.get("so2", {}).get("v")),
            "co": clean_num(iaqi.get("co", {}).get("v")),
            "temp": clean_num(iaqi.get("t", {}).get("v")),
            "humidity": clean_num(iaqi.get("h", {}).get("v")),
            "wind": clean_num(iaqi.get("w", {}).get("v")),
            "dominant": best_data.get("dominentpol") or "-",
            "station_time": (best_data.get("time") or {}).get("s") or "",
            "feed_source": used_feed,
            "advice": build_advice(aqi_num),
            "forecast": parse_forecast(best_data, today_str),
        }

    return {
        "city": cn,
        "en": en,
        "region": region,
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
        "feed_source": en,
        "advice": build_advice(0),
        "forecast": [],
    }


def append_hourly_csv(results, bjt_dt):
    os.makedirs(os.path.join("data", "hourly"), exist_ok=True)
    ym = bjt_dt.strftime("%Y-%m")
    csv_path = os.path.join("data", "hourly", f"{ym}.csv")
    ts_str = bjt_dt.strftime("%Y-%m-%d %H:%M")
    ts_hour = bjt_dt.strftime("%Y-%m-%d %H")

    existing_keys = set()
    file_exists = os.path.exists(csv_path)
    if file_exists:
        with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                t = (row.get("timestamp") or "")[:13]
                c = row.get("city") or ""
                if t and c:
                    existing_keys.add((t, c))

    new_rows = []
    for r in results:
        key = (ts_hour, r["city"])
        if key in existing_keys:
            continue
        new_rows.append(
            {
                "timestamp": ts_str,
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

    mode = "a" if file_exists else "w"
    enc = "utf-8" if file_exists else "utf-8-sig"
    with open(csv_path, mode, encoding=enc, newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerows(new_rows)
    return csv_path, len(new_rows)


def render_city_svg_badge(r, update_time_str):
    """Generate a clean, embeddable 280x88 SVG air-quality card for READMEs & blogs."""
    hex_color, _ = LEVEL_COLORS.get(r["level_key"], ("#94a3b8", "94a3b8"))
    city_esc = html.escape(r["city"])
    region_esc = html.escape(r["region"])
    level_esc = html.escape(r["level"])
    aqi_esc = html.escape(str(r["aqi"]))
    pm25_esc = html.escape(str(r["pm25"]))
    temp_esc = html.escape(f"{r['temp']}°C" if r["temp"] != "-" else "-")
    hum_esc = html.escape(f"{r['humidity']}%" if r["humidity"] != "-" else "-")
    ts_short = html.escape(update_time_str[5:16] if len(update_time_str) >= 16 else update_time_str)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="286" height="88" viewBox="0 0 286 88" role="img" aria-label="{city_esc} AQI {aqi_esc} {level_esc}">
  <title>{city_esc} 实时空气质量 AQI {aqi_esc} ({level_esc})</title>
  <rect x="0.5" y="0.5" width="285" height="87" rx="10" fill="#ffffff" stroke="#e2e8f0"/>
  <rect x="0.5" y="0.5" width="6" height="87" rx="3" fill="{hex_color}"/>
  <text x="18" y="27" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,Microsoft YaHei,sans-serif" font-size="15" font-weight="700" fill="#0f172a">{city_esc}</text>
  <text x="84" y="26" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,Microsoft YaHei,sans-serif" font-size="11" fill="#64748b">{region_esc} · {ts_short}</text>
  <rect x="196" y="12" width="76" height="22" rx="11" fill="{hex_color}"/>
  <text x="234" y="27" text-anchor="middle" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,Microsoft YaHei,sans-serif" font-size="11" font-weight="600" fill="#ffffff">{level_esc}</text>
  <text x="18" y="66" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif" font-size="28" font-weight="800" fill="{hex_color}">{aqi_esc}</text>
  <text x="78" y="54" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,sans-serif" font-size="11" fill="#64748b">PM2.5: <tspan font-weight="600" fill="#0f172a">{pm25_esc}</tspan></text>
  <text x="158" y="54" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,sans-serif" font-size="11" fill="#64748b">温度: <tspan font-weight="600" fill="#0f172a">{temp_esc}</tspan></text>
  <text x="78" y="72" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,sans-serif" font-size="11" fill="#64748b">湿度: <tspan font-weight="600" fill="#0f172a">{hum_esc}</tspan></text>
  <text x="158" y="72" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif" font-size="10" fill="#94a3b8">China AQI Open Data</text>
</svg>
"""


def write_badges(latest_results, update_time_str):
    os.makedirs(os.path.join("docs", "badges"), exist_ok=True)
    os.makedirs(os.path.join("docs", "api", "badges"), exist_ok=True)
    for r in latest_results:
        en = r["en"]
        # 1. Embeddable SVG card
        svg = render_city_svg_badge(r, update_time_str)
        with open(os.path.join("docs", "badges", f"{en}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        # 2. Shields.io dynamic endpoint JSON
        _, shield_color = LEVEL_COLORS.get(r["level_key"], ("#94a3b8", "94a3b8"))
        temp_part = f" · {r['temp']}°C" if r["temp"] != "-" else ""
        shield = {
            "schemaVersion": 1,
            "label": f"{r['city']} AQI",
            "message": f"{r['aqi']} · {r['level']}{temp_part}",
            "color": shield_color,
        }
        with open(os.path.join("docs", "api", "badges", f"{en}.json"), "w", encoding="utf-8") as f:
            json.dump(shield, f, ensure_ascii=False)


def build_summary_and_city_apis(latest_results, update_time_str):
    """Aggregate recent 30 days daily averages & per-city histories from data/*.json + data/hourly/*.csv."""
    os.makedirs(os.path.join("docs", "api", "cities"), exist_ok=True)

    daily_files = sorted(glob.glob(os.path.join("data", "????-??-??.json")))
    national_trend = []
    city_daily = defaultdict(list)

    for fp in daily_files[-30:]:
        date_str = os.path.basename(fp).replace(".json", "")
        try:
            with open(fp, "r", encoding="utf-8") as f:
                obj = json.load(f)
        except Exception:
            continue
        rows = obj.get("data", [])
        valid_aqis = []
        good_cnt = 0
        polluted_cnt = 0
        for item in rows:
            cn = item.get("city", "")
            _, num = parse_aqi(item.get("aqi"))
            if num <= 0:
                continue
            valid_aqis.append(num)
            if num <= 100:
                good_cnt += 1
            else:
                polluted_cnt += 1
            info = CITY_BY_CN.get(cn)
            if info:
                city_daily[info["en"]].append(
                    {
                        "date": date_str,
                        "aqi": num,
                        "pm25": clean_num(item.get("pm25")),
                        "temp": clean_num(item.get("temp")),
                    }
                )
        if valid_aqis:
            national_trend.append(
                {
                    "date": date_str,
                    "avg_aqi": round(sum(valid_aqis) / len(valid_aqis), 1),
                    "min_aqi": min(valid_aqis),
                    "max_aqi": max(valid_aqis),
                    "good_rate": round(good_cnt * 100.0 / len(valid_aqis), 1),
                    "polluted_count": polluted_cnt,
                    "city_count": len(valid_aqis),
                }
            )

    hourly_files = sorted(glob.glob(os.path.join("data", "hourly", "????-??.csv")))[-2:]
    city_hourly = defaultdict(list)
    for fp in hourly_files:
        try:
            with open(fp, "r", encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    en = row.get("en") or ""
                    _, num = parse_aqi(row.get("aqi"))
                    if en and num > 0:
                        city_hourly[en].append(
                            {
                                "t": row.get("timestamp", ""),
                                "aqi": num,
                                "pm25": clean_num(row.get("pm25")),
                                "temp": clean_num(row.get("temp")),
                            }
                        )
        except Exception:
            continue

    valid = [r for r in latest_results if r["aqi_num"] > 0]
    dist = {"good": 0, "moderate": 0, "usg": 0, "unhealthy": 0, "very_unhealthy": 0, "hazardous": 0, "offline": 0}
    region_buckets = defaultdict(list)
    for r in latest_results:
        dist[r["level_key"]] = dist.get(r["level_key"], 0) + 1
        if r["aqi_num"] > 0:
            region_buckets[r["region"]].append(r["aqi_num"])

    region_stats = []
    for reg, vals in region_buckets.items():
        region_stats.append(
            {
                "region": reg,
                "avg_aqi": round(sum(vals) / len(vals), 1),
                "city_count": len(vals),
                "min_aqi": min(vals),
                "max_aqi": max(vals),
            }
        )
    region_stats.sort(key=lambda x: x["avg_aqi"])

    latest_payload = {
        "schema_version": "2.1",
        "repo": REPO_SLUG,
        "source": "WAQI (https://waqi.info/)",
        "update_time_bjt": update_time_str,
        "stats": {
            "total_cities": len(latest_results),
            "online_cities": len(valid),
            "avg_aqi": round(sum(r["aqi_num"] for r in valid) / len(valid), 1) if valid else 0,
            "good_or_moderate_rate": round(
                sum(1 for r in valid if r["aqi_num"] <= 100) * 100.0 / len(valid), 1
            )
            if valid
            else 0,
            "best_city": {"city": valid[0]["city"], "aqi": valid[0]["aqi_num"]} if valid else None,
            "worst_city": {"city": valid[-1]["city"], "aqi": valid[-1]["aqi_num"]} if valid else None,
            "distribution": dist,
            "regions": region_stats,
        },
        "cities": [
            {k: v for k, v in r.items() if k not in ("aqi_num", "forecast")}
            for r in latest_results
        ],
    }

    with open(os.path.join("docs", "api", "latest.json"), "w", encoding="utf-8") as f:
        json.dump(latest_payload, f, ensure_ascii=False, indent=2)

    city_30d_rank = []
    for c in CITIES:
        pts = city_daily.get(c["en"], [])
        if pts:
            avg = round(sum(p["aqi"] for p in pts) / len(pts), 1)
            city_30d_rank.append(
                {
                    "city": c["cn"],
                    "en": c["en"],
                    "region": c["region"],
                    "avg_aqi": avg,
                    "days": len(pts),
                }
            )
    city_30d_rank.sort(key=lambda x: x["avg_aqi"])

    summary_payload = {
        "update_time_bjt": update_time_str,
        "total_archive_days": len(daily_files),
        "national_trend_30d": national_trend,
        "cleanest_top10_30d": city_30d_rank[:10],
        "most_polluted_top10_30d": list(reversed(city_30d_rank[-10:])) if len(city_30d_rank) >= 10 else list(reversed(city_30d_rank)),
        "available_monthly_csvs": [
            os.path.basename(p) for p in sorted(glob.glob(os.path.join("data", "hourly", "????-??.csv")))
        ],
    }
    with open(os.path.join("docs", "api", "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary_payload, f, ensure_ascii=False, indent=2)

    latest_by_en = {r["en"]: r for r in latest_results}
    for c in CITIES:
        en = c["en"]
        cur = latest_by_en.get(en)
        city_payload = {
            "city": c["cn"],
            "en": en,
            "region": c["region"],
            "update_time_bjt": update_time_str,
            "latest": {k: v for k, v in cur.items() if k not in ("aqi_num", "forecast")} if cur else None,
            "forecast_daily": (cur.get("forecast") or []) if cur else [],
            "daily_30d": city_daily.get(en, [])[-30:],
            "hourly_recent": city_hourly.get(en, [])[-84:],
            "badge_svg_url": f"{PAGES_BASE}/badges/{en}.svg",
        }
        with open(os.path.join("docs", "api", "cities", f"{en}.json"), "w", encoding="utf-8") as f:
            json.dump(city_payload, f, ensure_ascii=False, indent=2)

    # 6. Write 72 SVG badges & Shields endpoint JSONs
    write_badges(latest_results, update_time_str)

    return latest_payload, summary_payload


def render_readme(latest_payload, summary_payload):
    bjt = latest_payload["update_time_bjt"]
    st = latest_payload["stats"]
    dist = st["distribution"]
    cities = latest_payload["cities"]
    total_days = summary_payload.get("total_archive_days", 0)
    cdn_base = f"https://cdn.jsdelivr.net/gh/{REPO_SLUG}@main"

    best = st.get("best_city") or {"city": "-", "aqi": "-"}
    worst = st.get("worst_city") or {"city": "-", "aqi": "-"}

    rows = []
    for idx, r in enumerate(cities, 1):
        t = f"{r['temp']}°C" if r["temp"] != "-" else "-"
        h = f"{r['humidity']}%" if r["humidity"] != "-" else "-"
        w = str(r["wind"]) if r["wind"] != "-" else "-"
        rows.append(
            f"| {idx} | {r['city']} | {r['region']} | **{r['aqi']}** {r['icon']} | {r['pm25']} | {r['pm10']} | {r['o3']} | {t} | {h} | {w} |"
        )
    table = (
        "| # | 城市 | 区域 | AQI | PM2.5 | PM10 | O₃ | 温度 | 湿度 | 风力 |\n"
        "|---:|------|------|-----|------:|-----:|---:|-----:|-----:|-----:|\n"
        + "\n".join(rows)
    )

    readme = f"""# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/{REPO_SLUG}/actions/workflows/aqi.yml/badge.svg)](https://github.com/{REPO_SLUG}/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-{st['total_cities']}-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-{total_days}%20Days-teal.svg)](data/)
[![MCP Ready](https://img.shields.io/badge/MCP-Ready-0284c7.svg)](#-ai-agent--mcp-server免-api-key)

> **免 Token 中国 72 城实时空气质量 JSON API · 逐小时开源数据集 · 可嵌入 SVG 实时徽章 · 未来预报大屏 · 零依赖 MCP Server**
>
> Free, token-less China 72-city AQI JSON API, hourly open CSV dataset, embeddable live SVG badges, interactive dashboard with forecasts, and a zero-dependency MCP Server powered by GitHub Actions.

- 🌐 **在线交互式大屏（支持暗色模式 / 收藏置顶 / 多城对比 / 未来预报）**：[`{PAGES_BASE}/`]({PAGES_BASE}/)
- 📡 **最新实时 JSON API（免 Token）**：[`{PAGES_BASE}/api/latest.json`]({PAGES_BASE}/api/latest.json)
- 📈 **近 30 天趋势汇总 API**：[`{PAGES_BASE}/api/summary.json`]({PAGES_BASE}/api/summary.json)
- 📂 **逐小时月度 CSV 数据集 & 数据字典**：[`data/hourly/`](data/hourly/) · [DATA_DICTIONARY.md](DATA_DICTIONARY.md) · [Releases 月度归档](https://github.com/{REPO_SLUG}/releases)
- 🤖 **AI / LLM 友好接口**：[`llms.txt`]({PAGES_BASE}/llms.txt) · [`openapi.json`]({PAGES_BASE}/openapi.json) · [`mcp_server.py`](mcp_server.py)

---

## 🏷️ 可嵌入博客 / GitHub 主页的实时 SVG 徽章

任意城市都有自动每 2 小时更新的 SVG 卡片（把拼音换成 72 城中的任意城市即可）：

<p>
  <img src="{PAGES_BASE}/badges/beijing.svg" alt="北京实时AQI" />
  <img src="{PAGES_BASE}/badges/shanghai.svg" alt="上海实时AQI" />
  <img src="{PAGES_BASE}/badges/shenzhen.svg" alt="深圳实时AQI" />
</p>

```markdown
<!-- 嵌入你的 GitHub Profile README 或个人博客 -->
![北京实时AQI]({PAGES_BASE}/badges/beijing.svg)

<!-- 或者使用 Shields.io 紧凑徽章 -->
![北京AQI](https://img.shields.io/endpoint?url={PAGES_BASE}/api/badges/beijing.json)
```

---

## 📊 当前全国概览（更新时间：{bjt} 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **{st['total_cities']}** / {st['online_cities']} |
| 全国平均 AQI | **{st['avg_aqi']}** |
| 优良率（AQI ≤ 100） | **{st['good_or_moderate_rate']}%** |
| 当前空气最优 | 🟢 **{best['city']}**（AQI {best['aqi']}） |
| 当前污染最重 | 🔴 **{worst['city']}**（AQI {worst['aqi']}） |
| 等级分布 | 🟢优 {dist.get('good',0)} · 🟡良 {dist.get('moderate',0)} · 🟠轻度 {dist.get('usg',0)} · 🔴中度 {dist.get('unhealthy',0)} · 🟣重度+ {dist.get('very_unhealthy',0)+dist.get('hazardous',0)} · ⚪停更 {dist.get('offline',0)} |

---

## 🚀 免费公共 JSON API（免注册、免 Token）

```bash
# 获取全国 72 城最新实时数据（含生活健康建议）
curl -s {PAGES_BASE}/api/latest.json

# 获取单城市实时 + 未来 3~5 天预报 + 近 30 天趋势（如 beijing / shanghai / guangzhou）
curl -s {PAGES_BASE}/api/cities/beijing.json
```

```python
import pandas as pd

# 一行代码用 Pandas 读取逐小时开源 CSV 数据集（科研/数据分析直接可用）
df = pd.read_csv("{cdn_base}/data/hourly/2026-12.csv")
print(df.head())
```

---

## 🤖 AI Agent / MCP Server（免 API Key）

本仓库内置零第三方依赖的 [mcp_server.py](mcp_server.py)，可让 **Claude Desktop / Cursor / Antigravity** 直接查询中国 72 城实时空气质量、未来预报、30 天趋势及多城对比，**无需申请任何 Key**：

```json
{{
  "mcpServers": {{
    "china-aqi": {{
      "command": "python",
      "args": ["/path/to/aqi-crawler/mcp_server.py"]
    }}
  }}
}}
```

---

## 🔔 污染超标自动预警（可选）

Fork 本仓库后，在 **Settings → Secrets and variables → Actions** 配置 `WAQI_TOKEN`、关注城市 `ALERT_CITIES`、阈值 `ALERT_THRESHOLD` 及任意 Webhook（`FEISHU_WEBHOOK` / `WECOM_WEBHOOK` / `DINGTALK_WEBHOOK` / `BARK_URL` / `TELEGRAM_BOT_TOKEN`），超标即自动推送提醒。

---

## 实时榜单

> 数据来源：[WAQI](https://waqi.info/) · 每 2 小时自动采集更新 · 按空气质量从优到差排序

{table}

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


def run_live(token):
    bjt_dt = datetime.datetime.now(BJT)
    bjt_str = bjt_dt.strftime("%Y-%m-%d %H:%M")
    today_bjt = bjt_dt.strftime("%Y-%m-%d")

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(fetch_city, c, token, today_bjt) for c in CITIES]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda x: (x["aqi_num"] == 0, x["aqi_num"], x["city"]))

    os.makedirs("data", exist_ok=True)
    compat_save = {
        "update_time": bjt_str,
        "data": [
            {
                "city": r["city"],
                "en": r["en"],
                "region": r["region"],
                "aqi": r["aqi"],
                "pm25": r["pm25"],
                "pm10": r["pm10"],
                "o3": r["o3"],
                "no2": r["no2"],
                "so2": r["so2"],
                "co": r["co"],
                "temp": r["temp"],
                "humidity": r["humidity"],
                "wind": r["wind"],
            }
            for r in results
        ],
    }
    with open(os.path.join("data", f"{today_bjt}.json"), "w", encoding="utf-8") as f:
        json.dump(compat_save, f, ensure_ascii=False, indent=2)

    csv_path, added = append_hourly_csv(results, bjt_dt)
    latest_payload, summary_payload = build_summary_and_city_apis(results, bjt_str)
    render_readme(latest_payload, summary_payload)

    online = latest_payload["stats"]["online_cities"]
    avg = latest_payload["stats"]["avg_aqi"]
    print(f"Done. {online}/{len(results)} cities online, avg AQI={avg}, appended {added} rows to {csv_path}.")


def main():
    parser = argparse.ArgumentParser(description="China 72-city AQI Open Data Crawler")
    parser.add_argument("--dry-build-from-latest", action="store_true", help="Rebuild APIs, badges & README from latest local data/*.json")
    args = parser.parse_args()

    if args.dry_build_from_latest:
        from scripts.backfill_summary import backfill_all
        backfill_all()
        return

    token = os.environ.get("WAQI_TOKEN", "").strip()
    if not token:
        raise SystemExit("Missing WAQI_TOKEN environment variable.")
    run_live(token)


if __name__ == "__main__":
    main()
