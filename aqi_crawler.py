#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
China Air Quality Open Data & Live API Crawler
- Fetches 72 Chinese cities concurrently from WAQI API (zero third-party dependencies)
- Appends hourly time-series into monthly CSVs (data/hourly/YYYY-MM.csv) without overwriting
- Keeps backward-compatible daily snapshot (data/YYYY-MM-DD.json)
- Publishes token-free static JSON APIs under docs/api/ for GitHub Pages & jsDelivr
- Renders a rich bilingual README.md with live leaderboard & developer docs
"""
import argparse
import concurrent.futures
import csv
import datetime
import glob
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


def fetch_city(city_info, token, retries=2):
    cn = city_info["cn"]
    en = city_info["en"]
    region = city_info["region"]
    url = f"https://api.waqi.info/feed/{en}/?token={token}"
    ctx = ssl._create_unverified_context()

    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "China-AQI-OpenData/2.0"})
            with urllib.request.urlopen(req, timeout=12, context=ctx) as resp_obj:
                resp = json.loads(resp_obj.read().decode("utf-8", errors="ignore"))
            if resp.get("status") == "ok":
                d = resp.get("data", {})
                iaqi = d.get("iaqi", {}) or {}
                aqi_str, aqi_num = parse_aqi(d.get("aqi"))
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
                    "dominant": d.get("dominentpol") or "-",
                    "station_time": (d.get("time") or {}).get("s") or "",
                }
        except Exception:
            if attempt < retries:
                time.sleep(0.8 * (attempt + 1))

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


def build_summary_and_city_apis(latest_results, update_time_str):
    """Aggregate recent 30 days daily averages & per-city histories from data/*.json + data/hourly/*.csv."""
    os.makedirs(os.path.join("docs", "api", "cities"), exist_ok=True)

    # 1. Collect daily snapshots from data/YYYY-MM-DD.json
    daily_files = sorted(glob.glob(os.path.join("data", "????-??-??.json")))
    daily_dates = []
    national_trend = []
    city_daily = defaultdict(list)  # en -> [{"date": ..., "aqi": ...}]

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
            daily_dates.append(date_str)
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

    # 2. Collect recent hourly points from data/hourly/*.csv (last 2 months)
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

    # 3. Compute latest stats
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
        "schema_version": "2.0",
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
            {k: v for k, v in r.items() if k != "aqi_num"}
            for r in latest_results
        ],
    }

    with open(os.path.join("docs", "api", "latest.json"), "w", encoding="utf-8") as f:
        json.dump(latest_payload, f, ensure_ascii=False, indent=2)

    # 4. Compute 30-day city rankings & summary.json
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

    # 5. Write per-city JSON APIs
    latest_by_en = {r["en"]: r for r in latest_results}
    for c in CITIES:
        en = c["en"]
        cur = latest_by_en.get(en)
        city_payload = {
            "city": c["cn"],
            "en": en,
            "region": c["region"],
            "update_time_bjt": update_time_str,
            "latest": {k: v for k, v in cur.items() if k != "aqi_num"} if cur else None,
            "daily_30d": city_daily.get(en, [])[-30:],
            "hourly_recent": city_hourly.get(en, [])[-84:],
        }
        with open(os.path.join("docs", "api", "cities", f"{en}.json"), "w", encoding="utf-8") as f:
            json.dump(city_payload, f, ensure_ascii=False, indent=2)

    return latest_payload, summary_payload


def render_readme(latest_payload, summary_payload):
    bjt = latest_payload["update_time_bjt"]
    st = latest_payload["stats"]
    dist = st["distribution"]
    cities = latest_payload["cities"]
    total_days = summary_payload.get("total_archive_days", 0)
    raw_base = f"https://raw.githubusercontent.com/{REPO_SLUG}/main"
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

    readme = f"""# 🌏 China Air Quality Open Data & Live API

[![Auto Crawl](https://github.com/{REPO_SLUG}/actions/workflows/aqi.yml/badge.svg)](https://github.com/{REPO_SLUG}/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-{st['total_cities']}-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-{total_days}%20Days-teal.svg)](data/)

> **免 Token 免费中国城市空气质量实时 JSON API · 逐小时开源时序数据集 · 交互式监控大屏 · 污染超标预警**
>
> Free, token-less China AQI JSON API, hourly open CSV dataset (72 cities), interactive dashboard, and multi-channel pollution alerts powered by GitHub Actions.

- 🌐 **在线交互式大屏（GitHub Pages）**：[`{PAGES_BASE}/`]({PAGES_BASE}/)
- 📡 **最新实时 JSON API（免 Token / 全球 CDN）**：[`docs/api/latest.json`]({cdn_base}/docs/api/latest.json)
- 📈 **近 30 天趋势汇总 API**：[`docs/api/summary.json`]({cdn_base}/docs/api/summary.json)
- 📂 **逐小时月度 CSV 开源数据集**：[`data/hourly/`](data/hourly/)（UTF-8 BOM，Excel / Pandas 直接读取）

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

任何前端、小程序、数据分析脚本都可以直接拉取静态 JSON，无需申请 WAQI Token：

```bash
# 获取全国 72 城最新实时数据（jsDelivr CDN）
curl -s {cdn_base}/docs/api/latest.json

# 获取单城市近 30 天日均 + 近 7 天逐小时曲线（如北京 beijing / 上海 shanghai / 深圳 shenzhen）
curl -s {cdn_base}/docs/api/cities/beijing.json
```

```python
import requests

data = requests.get("{raw_base}/docs/api/latest.json", timeout=10).json()
print("更新时间:", data["update_time_bjt"], "全国平均 AQI:", data["stats"]["avg_aqi"])
```

---

## 🔔 污染超标自动预警（可选）

Fork 本仓库后，在 **Settings → Secrets and variables → Actions** 中配置以下 Secrets，即可在关注城市超标时自动推送提醒：

| Secret 名称 | 说明 | 示例 |
|---|---|---|
| `WAQI_TOKEN` | 必填，WAQI 免费 API Token（[申请地址](https://aqicn.org/data-platform/token/)） | `your_token` |
| `ALERT_CITIES` | 可选，关注城市（逗号分隔） | `北京,上海,广州,深圳,杭州` |
| `ALERT_THRESHOLD` | 可选，触发推送的 AQI 阈值（默认 `100`） | `100` |
| `FEISHU_WEBHOOK` | 可选，飞书群机器人 Webhook | `https://open.feishu.cn/open-apis/bot/v2/hook/...` |
| `WECOM_WEBHOOK` | 可选，企业微信群机器人 Webhook | `https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=...` |
| `DINGTALK_WEBHOOK` | 可选，钉钉群机器人 Webhook | `https://oapi.dingtalk.com/robot/send?access_token=...` |
| `BARK_URL` | 可选，iOS Bark 推送前缀 | `https://api.day.app/your_key` |
| `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID` | 可选，Telegram 机器人推送 | - |

---

## 实时榜单

> 数据来源：[WAQI](https://waqi.info/) · 每 2 小时自动采集更新 · 按空气质量从优到差排序

{table}

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更

## 📄 License

本项目代码与自动归档脚本采用 [MIT License](LICENSE) 开源；原始监测数据版权归 [WAQI](https://waqi.info/) 及各国环境监测机构所有。
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


def run_live(token):
    bjt_dt = datetime.datetime.now(BJT)
    bjt_str = bjt_dt.strftime("%Y-%m-%d %H:%M")

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(fetch_city, c, token) for c in CITIES]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda x: (x["aqi_num"] == 0, x["aqi_num"], x["city"]))

    # 1. Backward-compatible daily snapshot: data/YYYY-MM-DD.json
    os.makedirs("data", exist_ok=True)
    today_bjt = bjt_dt.strftime("%Y-%m-%d")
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

    # 2. Append to monthly hourly CSV
    csv_path, added = append_hourly_csv(results, bjt_dt)

    # 3. Build docs/api/*.json and README.md
    latest_payload, summary_payload = build_summary_and_city_apis(results, bjt_str)
    render_readme(latest_payload, summary_payload)

    online = latest_payload["stats"]["online_cities"]
    avg = latest_payload["stats"]["avg_aqi"]
    print(f"Done. {online}/{len(results)} cities online, avg AQI={avg}, appended {added} rows to {csv_path}.")


def main():
    parser = argparse.ArgumentParser(description="China 72-city AQI Open Data Crawler")
    parser.add_argument("--dry-build-from-latest", action="store_true", help="Rebuild APIs & README from latest local data/*.json without calling WAQI")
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
