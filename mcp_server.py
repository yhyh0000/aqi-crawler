#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-dependency MCP Server for China 72-City Air Quality Open Data (JSON-RPC 2.0 over stdio).
No API Key required — reads directly from the free public GitHub Pages JSON endpoints.

Tools exposed:
  - get_city_aqi(city): Live AQI, pollutants, weather, health advice & 3-5 day forecast
  - get_national_overview(): China 72-city averages, regional stats & cleanest/most polluted cities
  - get_city_trend(city): 30-day daily & recent hourly AQI history for a city
  - compare_cities(cities): Side-by-side AQI/PM2.5/weather comparison for 2-6 cities
"""
import json
import os
import sys
import urllib.request

from cities import CITIES, CITY_BY_CN, CITY_BY_EN

API_BASE = os.environ.get(
    "CHINA_AQI_API_BASE", "https://yhyh0000.github.io/aqi-crawler/api"
).rstrip("/")


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "China-AQI-MCP/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8", errors="ignore"))


def resolve_city(name: str):
    key = (name or "").strip().lower()
    if key in CITY_BY_EN:
        return CITY_BY_EN[key]
    if (name or "").strip() in CITY_BY_CN:
        return CITY_BY_CN[(name or "").strip()]
    for c in CITIES:
        if key and (key in c["en"] or (name or "").strip() in c["cn"]):
            return c
    return None


TOOLS = [
    {
        "name": "get_city_aqi",
        "description": "Query real-time AQI, PM2.5, PM10, O3, weather, health advice, and 3-5 day forecast for one of 72 Chinese cities (Chinese name or pinyin, e.g. '北京' or 'beijing').",
        "inputSchema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "Chinese city name or pinyin, e.g. '北京', '上海', 'guangzhou'."}
            },
            "required": ["city"],
        },
    },
    {
        "name": "get_national_overview",
        "description": "Get China 72-city real-time air quality overview: national average AQI, good/moderate rate, regional averages, cleanest and most polluted cities.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "get_city_trend",
        "description": "Get 30-day daily AQI trend and recent hourly readings for a Chinese city.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "Chinese city name or pinyin."}
            },
            "required": ["city"],
        },
    },
    {
        "name": "compare_cities",
        "description": "Compare real-time AQI, PM2.5, temperature, and advice across 2 to 6 Chinese cities side by side.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "cities": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of 2-6 city names or pinyin, e.g. ['北京', '上海', '深圳'].",
                }
            },
            "required": ["cities"],
        },
    },
]


def handle_tool_call(name: str, args: dict):
    if name == "get_national_overview":
        data = fetch_json(f"{API_BASE}/latest.json")
        return {
            "update_time_bjt": data.get("update_time_bjt"),
            "stats": data.get("stats"),
            "top5_cleanest": [c for c in data.get("cities", []) if isinstance(c.get("aqi"), (int, float))][:5],
            "top5_polluted": [c for c in data.get("cities", []) if isinstance(c.get("aqi"), (int, float))][-5:][::-1],
        }

    if name == "get_city_aqi":
        info = resolve_city(args.get("city", ""))
        if not info:
            return {"error": f"City not found: {args.get('city')}. Supported: 72 major Chinese cities."}
        data = fetch_json(f"{API_BASE}/cities/{info['en']}.json")
        return {
            "city": data.get("city"),
            "region": data.get("region"),
            "update_time_bjt": data.get("update_time_bjt"),
            "latest": data.get("latest"),
            "forecast_daily": data.get("forecast_daily", []),
            "badge_svg_url": data.get("badge_svg_url"),
        }

    if name == "get_city_trend":
        info = resolve_city(args.get("city", ""))
        if not info:
            return {"error": f"City not found: {args.get('city')}"}
        data = fetch_json(f"{API_BASE}/cities/{info['en']}.json")
        return {
            "city": data.get("city"),
            "update_time_bjt": data.get("update_time_bjt"),
            "daily_30d": data.get("daily_30d", []),
            "hourly_recent": data.get("hourly_recent", [])[-24:],
        }

    if name == "compare_cities":
        names = args.get("cities") or []
        latest = fetch_json(f"{API_BASE}/latest.json")
        by_en = {c["en"]: c for c in latest.get("cities", [])}
        out = []
        for n in names[:6]:
            info = resolve_city(n)
            if info and info["en"] in by_en:
                out.append(by_en[info["en"]])
            else:
                out.append({"query": n, "error": "not_found"})
        return {"update_time_bjt": latest.get("update_time_bjt"), "comparison": out}

    raise ValueError(f"Unknown tool: {name}")


def send(obj):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main():
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except Exception:
            continue
        req_id = msg.get("id")
        method = msg.get("method", "")
        params = msg.get("params") or {}

        if method == "initialize":
            send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "china-aqi-open-data", "version": "1.0.0"},
                    },
                }
            )
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            try:
                res = handle_tool_call(params.get("name", ""), params.get("arguments") or {})
                send(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2)}]},
                    }
                )
            except Exception as exc:
                send(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"isError": True, "content": [{"type": "text", "text": str(exc)}]},
                    }
                )
        elif req_id is not None:
            send({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}})


if __name__ == "__main__":
    main()
