# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-226%20Days-teal.svg)](data/)
[![MCP Ready](https://img.shields.io/badge/MCP-Ready-0284c7.svg)](#-ai-agent--mcp-server免-api-key)

> **免 Token 中国 72 城实时空气质量 JSON API · 逐小时开源数据集 · 可嵌入 SVG 实时徽章 · 未来预报大屏 · 零依赖 MCP Server**
>
> Free, token-less China 72-city AQI JSON API, hourly open CSV dataset, embeddable live SVG badges, interactive dashboard with forecasts, and a zero-dependency MCP Server powered by GitHub Actions.

- 🌐 **在线交互式大屏（支持暗色模式 / 收藏置顶 / 多城对比 / 未来预报）**：[`https://yhyh0000.github.io/aqi-crawler/`](https://yhyh0000.github.io/aqi-crawler/)
- 📡 **最新实时 JSON API（免 Token）**：[`https://yhyh0000.github.io/aqi-crawler/api/latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json)
- 📈 **近 30 天趋势汇总 API**：[`https://yhyh0000.github.io/aqi-crawler/api/summary.json`](https://yhyh0000.github.io/aqi-crawler/api/summary.json)
- 📂 **逐小时月度 CSV 数据集 & 数据字典**：[`data/hourly/`](data/hourly/) · [DATA_DICTIONARY.md](DATA_DICTIONARY.md) · [Releases 月度归档](https://github.com/yhyh0000/aqi-crawler/releases)
- 🤖 **AI / LLM 友好接口**：[`llms.txt`](https://yhyh0000.github.io/aqi-crawler/llms.txt) · [`openapi.json`](https://yhyh0000.github.io/aqi-crawler/openapi.json) · [`mcp_server.py`](mcp_server.py)

---

## 🏷️ 可嵌入博客 / GitHub 主页的实时 SVG 徽章

任意城市都有自动每 2 小时更新的 SVG 卡片（把拼音换成 72 城中的任意城市即可）：

<p>
  <img src="https://yhyh0000.github.io/aqi-crawler/badges/beijing.svg" alt="北京实时AQI" />
  <img src="https://yhyh0000.github.io/aqi-crawler/badges/shanghai.svg" alt="上海实时AQI" />
  <img src="https://yhyh0000.github.io/aqi-crawler/badges/shenzhen.svg" alt="深圳实时AQI" />
</p>

```markdown
<!-- 嵌入你的 GitHub Profile README 或个人博客 -->
![北京实时AQI](https://yhyh0000.github.io/aqi-crawler/badges/beijing.svg)

<!-- 或者使用 Shields.io 紧凑徽章 -->
![北京AQI](https://img.shields.io/endpoint?url=https://yhyh0000.github.io/aqi-crawler/api/badges/beijing.json)
```

---

## 📊 当前全国概览（更新时间：2026-12-28 13:55 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 39 |
| 全国平均 AQI | **95.4** |
| 优良率（AQI ≤ 100） | **66.7%** |
| 当前空气最优 | 🟢 **拉萨**（AQI 32） |
| 当前污染最重 | 🔴 **兰州**（AQI 182） |
| 等级分布 | 🟢优 2 · 🟡良 24 · 🟠轻度 7 · 🔴中度 6 · 🟣重度+ 0 · ⚪停更 33 |

---

## 🚀 免费公共 JSON API（免注册、免 Token）

```bash
# 获取全国 72 城最新实时数据（含生活健康建议）
curl -s https://yhyh0000.github.io/aqi-crawler/api/latest.json

# 获取单城市实时 + 未来 3~5 天预报 + 近 30 天趋势（如 beijing / shanghai / guangzhou）
curl -s https://yhyh0000.github.io/aqi-crawler/api/cities/beijing.json
```

```python
import pandas as pd

# 一行代码用 Pandas 读取逐小时开源 CSV 数据集（科研/数据分析直接可用）
df = pd.read_csv("https://cdn.jsdelivr.net/gh/yhyh0000/aqi-crawler@main/data/hourly/2026-12.csv")
print(df.head())
```

---

## 🤖 AI Agent / MCP Server（免 API Key）

本仓库内置零第三方依赖的 [mcp_server.py](mcp_server.py)，可让 **Claude Desktop / Cursor / Antigravity** 直接查询中国 72 城实时空气质量、未来预报、30 天趋势及多城对比，**无需申请任何 Key**：

```json
{
  "mcpServers": {
    "china-aqi": {
      "command": "python",
      "args": ["/path/to/aqi-crawler/mcp_server.py"]
    }
  }
}
```

---

## 🔔 污染超标自动预警（可选）

Fork 本仓库后，在 **Settings → Secrets and variables → Actions** 配置 `WAQI_TOKEN`、关注城市 `ALERT_CITIES`、阈值 `ALERT_THRESHOLD` 及任意 Webhook（`FEISHU_WEBHOOK` / `WECOM_WEBHOOK` / `DINGTALK_WEBHOOK` / `BARK_URL` / `TELEGRAM_BOT_TOKEN`），超标即自动推送提醒。

---

## 实时榜单

> 数据来源：[WAQI](https://waqi.info/) · 每 2 小时自动采集更新 · 按空气质量从优到差排序

| # | 城市 | 区域 | AQI | PM2.5 | PM10 | O₃ | 温度 | 湿度 | 风力 |
|---:|------|------|-----|------:|-----:|---:|-----:|-----:|-----:|
| 1 | 拉萨 | 西南 | **32** 🟢 | 25 | 32 | 24.8 | 12°C | 10% | 6.6 |
| 2 | 台北 | 港澳台 | **34** 🟢 | 34 | 18 | 25.6 | 20.5°C | 54% | 5.9 |
| 3 | 北京 | 华北 | **55** 🟡 | 55 | 37 | 25.2 | 5°C | 21% | 2.5 |
| 4 | 太原 | 华北 | **55** 🟡 | 55 | 50 | 16.3 | 3°C | 19% | 1.5 |
| 5 | 厦门 | 华东 | **59** 🟡 | 59 | 31 | 30.1 | 15°C | 44% | 0.5 |
| 6 | 大连 | 东北 | **59** 🟡 | 59 | 34 | 25.6 | 1°C | 29% | 3.6 |
| 7 | 昆明 | 西南 | **59** 🟡 | 59 | 32 | 28.1 | 15°C | 51% | 8.7 |
| 8 | 天津 | 华北 | **63** 🟡 | 57 | 63 | 21.2 | -3°C | 33% | 9.7 |
| 9 | 香港 | 港澳台 | **63** 🟡 | 63 | 28 | 13.7 | 15.5°C | 33% | 9 |
| 10 | 宁波 | 华东 | **65** 🟡 | 65 | 33 | 23.6 | 10°C | 23% | 0.5 |
| 11 | 海口 | 华南 | **68** 🟡 | 68 | 41 | 50 | 22°C | 46% | 2.5 |
| 12 | 杭州 | 华东 | **70** 🟡 | 70 | 35 | 24 | 9°C | 31% | 1.5 |
| 13 | 石家庄 | 华北 | **74** 🟡 | 74 | 55 | 19.1 | 6°C | 20% | 1.5 |
| 14 | 福州 | 华东 | **76** 🟡 | 76 | 30 | 28.9 | 13°C | 58% | 2.5 |
| 15 | 郑州 | 华中 | **76** 🟡 | 76 | 42 | 24 | 10°C | 13% | 2.5 |
| 16 | 深圳 | 华南 | **82** 🟡 | 82 | 54 | 37.4 | 17°C | 97.8% | 4 |
| 17 | 南京 | 华东 | **91** 🟡 | 91 | 52 | 23.6 | 9°C | 34% | 5.6 |
| 18 | 澳门 | 港澳台 | **91** 🟡 | 91 | 43 | 31.7 | 16°C | 51% | 5.6 |
| 19 | 贵阳 | 西南 | **91** 🟡 | 91 | 51 | 26 | 7°C | 61% | 3.6 |
| 20 | 青岛 | 华东 | **91** 🟡 | 91 | 54 | 27.3 | 6°C | 24% | 1.5 |
| 21 | 南昌 | 华东 | **93** 🟡 | 93 | 41 | 28.9 | 2°C | 100% | 3.6 |
| 22 | 合肥 | 华东 | **93** 🟡 | 93 | 54 | 21.6 | 11°C | 27% | 0.5 |
| 23 | 济南 | 华东 | **93** 🟡 | 93 | 64 | 18.3 | 0°C | 43% | 7.7 |
| 24 | 苏州 | 华东 | **93** 🟡 | 93 | 52 | 27.3 | 10°C | 27% | 1.5 |
| 25 | 上海 | 华东 | **95** 🟡 | 95 | 45 | 28.5 | 10.5°C | 28% | 2 |
| 26 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 27 | 长沙 | 华中 | **102** 🟠 | 102 | 53 | 32.9 | 12°C | 30% | 2.5 |
| 28 | 重庆 | 西南 | **107** 🟠 | 107 | 49 | 16.7 | 8°C | 70% | 2.5 |
| 29 | 长春 | 东北 | **107** 🟠 | 107 | 51 | 20.8 | -8°C | 48% | 2.5 |
| 30 | 武汉 | 华中 | **109** 🟠 | 109 | 52 | 18.7 | 11°C | 37% | 1.5 |
| 31 | 呼和浩特 | 华北 | **114** 🟠 | 114 | 71 | 20.4 | -10°C | 66% | 2.5 |
| 32 | 南宁 | 华南 | **119** 🟠 | 119 | 50 | 39.4 | 17°C | 29% | 1.5 |
| 33 | 沈阳 | 东北 | **127** 🟠 | 127 | 60 | 16.7 | -5°C | 53% | 3.6 |
| 34 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 35 | 成都 | 西南 | **159** 🔴 | 159 | 59 | 23.6 | 10°C | 49% | 0.5 |
| 36 | 西安 | 西北 | **160** 🔴 | 160 | 65 | 13.9 | 4°C | 44% | 1.5 |
| 37 | 哈尔滨 | 东北 | **181** 🔴 | 181 | 102 | 14.7 | -13°C | 60% | 0.5 |
| 38 | 乌鲁木齐 | 西北 | **182** 🔴 | 182 | 92 | 8.6 | -22°C | 76% | 1.5 |
| 39 | 兰州 | 西北 | **182** 🔴 | 182 | 94 | 9 | -4°C | 32% | 0.5 |
| 40 | 三亚 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 41 | 东莞 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 42 | 中山 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 43 | 临沂 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 44 | 佛山 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 45 | 保定 | 华北 | **停更** ⚪ | - | - | - | - | - | - |
| 46 | 南通 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 47 | 唐山 | 华北 | **停更** ⚪ | - | - | - | - | - | - |
| 48 | 喀什 | 西北 | **停更** ⚪ | - | - | - | - | - | - |
| 49 | 嘉兴 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 50 | 宜昌 | 华中 | **停更** ⚪ | - | - | - | - | - | - |
| 51 | 岳阳 | 华中 | **停更** ⚪ | - | - | - | - | - | - |
| 52 | 常州 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 53 | 广州 | 华南 | **停更** ⚪ | 63 | - | - | 17°C | 82% | 3 |
| 54 | 延安 | 西北 | **停更** ⚪ | - | - | - | - | - | - |
| 55 | 徐州 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 56 | 惠州 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 57 | 扬州 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 58 | 无锡 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 59 | 桂林 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 60 | 泉州 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 61 | 洛阳 | 华中 | **停更** ⚪ | - | - | - | - | - | - |
| 62 | 温州 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 63 | 潍坊 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 64 | 烟台 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 65 | 珠海 | 华南 | **停更** ⚪ | - | - | - | - | - | - |
| 66 | 绍兴 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 67 | 绵阳 | 西南 | **停更** ⚪ | - | - | - | - | - | - |
| 68 | 芜湖 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 69 | 襄阳 | 华中 | **停更** ⚪ | - | - | - | - | - | - |
| 70 | 赣州 | 华东 | **停更** ⚪ | - | - | - | - | - | - |
| 71 | 邯郸 | 华北 | **停更** ⚪ | - | - | - | - | - | - |
| 72 | 金华 | 华东 | **停更** ⚪ | - | - | - | - | - | - |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
