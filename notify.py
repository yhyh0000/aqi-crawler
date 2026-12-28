#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Optional multi-channel AQI alert notifier (zero third-party dependencies).
Supports Feishu, WeCom, DingTalk, Bark, and Telegram via environment variables.
"""
import json
import os
import urllib.parse
import urllib.request


def post_json(url, payload):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=12) as r:
        return r.status


def main():
    latest_path = os.path.join("docs", "api", "latest.json")
    if not os.path.exists(latest_path):
        print("[notify] docs/api/latest.json not found, skipping.")
        return

    feishu = os.environ.get("FEISHU_WEBHOOK", "").strip()
    wecom = os.environ.get("WECOM_WEBHOOK", "").strip()
    dingtalk = os.environ.get("DINGTALK_WEBHOOK", "").strip()
    bark = os.environ.get("BARK_URL", "").strip()
    tg_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    tg_chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

    if not any([feishu, wecom, dingtalk, bark, (tg_token and tg_chat)]):
        print("[notify] No notification webhook configured, skipping.")
        return

    watch_raw = os.environ.get("ALERT_CITIES", "").strip()
    watch_cities = [c.strip() for c in watch_raw.replace("，", ",").split(",") if c.strip()]
    threshold = int(os.environ.get("ALERT_THRESHOLD", "100") or "100")

    with open(latest_path, "r", encoding="utf-8") as f:
        latest = json.load(f)

    alerts = []
    for c in latest.get("cities", []):
        if watch_cities and c["city"] not in watch_cities:
            continue
        aqi = c.get("aqi")
        if isinstance(aqi, (int, float)) and aqi >= threshold:
            alerts.append(c)

    if not alerts:
        print(f"[notify] No monitored cities exceeded AQI >= {threshold}.")
        return

    alerts.sort(key=lambda x: x["aqi"], reverse=True)
    update_time = latest.get("update_time_bjt", "")
    title = f"⚠️ 空气质量预警（{len(alerts)} 城超过 AQI {threshold}）"
    lines = [f"更新时间：{update_time}（北京时间）"]
    for a in alerts[:15]:
        lines.append(
            f"- {a['icon']} {a['city']}：AQI {a['aqi']}（{a['level']}）| PM2.5: {a['pm25']} | 温度: {a['temp']}°C"
        )
    if len(alerts) > 15:
        lines.append(f"... 共 {len(alerts)} 个城市超标")
    lines.append("建议减少户外剧烈运动，室内开启空气净化器。")
    body = "\n".join(lines)

    if feishu:
        try:
            post_json(feishu, {"msg_type": "text", "content": {"text": f"{title}\n{body}"}})
            print("[notify] Sent Feishu alert.")
        except Exception as e:
            print(f"[notify] Feishu error: {e}")

    if wecom:
        try:
            post_json(wecom, {"msg_type": "text", "text": {"content": f"{title}\n{body}"}})
            print("[notify] Sent WeCom alert.")
        except Exception as e:
            print(f"[notify] WeCom error: {e}")

    if dingtalk:
        try:
            post_json(dingtalk, {"msgtype": "text", "text": {"content": f"{title}\n{body}"}})
            print("[notify] Sent DingTalk alert.")
        except Exception as e:
            print(f"[notify] DingTalk error: {e}")

    if bark:
        try:
            base = bark.rstrip("/")
            url = f"{base}/{urllib.parse.quote(title)}/{urllib.parse.quote(body)}"
            urllib.request.urlopen(url, timeout=12).read()
            print("[notify] Sent Bark alert.")
        except Exception as e:
            print(f"[notify] Bark error: {e}")

    if tg_token and tg_chat:
        try:
            url = f"https://api.telegram.org/bot{tg_token}/sendMessage"
            post_json(url, {"chat_id": tg_chat, "text": f"{title}\n{body}"})
            print("[notify] Sent Telegram alert.")
        except Exception as e:
            print(f"[notify] Telegram error: {e}")


if __name__ == "__main__":
    main()
