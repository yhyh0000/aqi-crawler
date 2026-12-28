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

## 📊 当前全国概览（更新时间：2026-12-28 15:42 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **89.1** |
| 优良率（AQI ≤ 100） | **75.0%** |
| 当前空气最优 | 🟢 **台北**（AQI 30） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 194） |
| 等级分布 | 🟢优 5 · 🟡良 49 · 🟠轻度 9 · 🔴中度 9 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 台北 | 港澳台 | **30** 🟢 | 30 | 16 | 27.2 | 22°C | 51% | 4.8 |
| 2 | 拉萨 | 西南 | **33** 🟢 | 13 | 14 | 33.3 | 12°C | 10% | 6.6 |
| 3 | 北京 | 华北 | **42** 🟢 | 42 | 27 | 29.3 | 5°C | 20% | 1.5 |
| 4 | 宁波 | 华东 | **46** 🟢 | 46 | 22 | 31.7 | 12°C | 18% | 2.5 |
| 5 | 赣州 | 华东 | **46** 🟢 | 46 | 33 | 30.1 | 18.6°C | 89.3% | 1 |
| 6 | 保定 | 华北 | **51** 🟡 | 50 | 51 | 25.2 | 7°C | 17% | 1.5 |
| 7 | 三亚 | 华南 | **53** 🟡 | 53 | 21 | 45.5 | 24°C | 41% | 2.5 |
| 8 | 广州 | 华南 | **53** 🟡 | 53 | 34 | 30.9 | 17°C | 21% | 0.5 |
| 9 | 延安 | 西北 | **53** 🟡 | 53 | 32 | 33.3 | 14.6°C | 30% | 4 |
| 10 | 杭州 | 华东 | **53** 🟡 | 53 | 23 | 33.3 | 12°C | 22% | 1 |
| 11 | 邯郸 | 华北 | **53** 🟡 | 53 | 35 | 30.9 | 20.3°C | 36.2% | 4 |
| 12 | 大连 | 东北 | **55** 🟡 | 55 | 31 | 27.3 | 1°C | 34% | 2.5 |
| 13 | 昆明 | 西南 | **57** 🟡 | 57 | 16 | 35.8 | 18°C | 39% | 8.7 |
| 14 | 沈阳 | 东北 | **57** 🟡 | 57 | 49 | 21.2 | -4°C | 49% | 2.5 |
| 15 | 烟台 | 华东 | **57** 🟡 | 57 | 42 | 26.9 | 15.6°C | 55% | 4 |
| 16 | 金华 | 华东 | **61** 🟡 | 61 | 31 | 33.3 | 13.6°C | 96.2% | 2 |
| 17 | 天津 | 华北 | **63** 🟡 | 57 | 63 | 21.2 | -3°C | 33% | 9.7 |
| 18 | 无锡 | 华东 | **63** 🟡 | 63 | 35 | 38.6 | 12°C | 93% | 0.5 |
| 19 | 海口 | 华南 | **63** 🟡 | 63 | 36 | 58.4 | 21°C | 52% | 3.6 |
| 20 | 长春 | 东北 | **63** 🟡 | 63 | 33 | 22.4 | -8°C | 48% | 3.6 |
| 21 | 潍坊 | 华东 | **65** 🟡 | 65 | 44 | 26 | 22.6°C | 25.1% | 2 |
| 22 | 香港 | 港澳台 | **65** 🟡 | 65 | 29 | 11.9 | 15.5°C | 38% | 8 |
| 23 | 东莞 | 华南 | **68** 🟡 | 68 | 42 | 31.7 | 16.5°C | 29% | 3 |
| 24 | 佛山 | 华南 | **68** 🟡 | 68 | 31 | 29.3 | 17°C | 21% | 0.5 |
| 25 | 郑州 | 华中 | **68** 🟡 | 68 | 37 | 28.5 | 10°C | 13% | 2.5 |
| 26 | 扬州 | 华东 | **70** 🟡 | 70 | 38 | 33.8 | 11°C | 29% | 2.5 |
| 27 | 泉州 | 华东 | **70** 🟡 | 70 | 36 | 43.5 | 16°C | 48% | 1.5 |
| 28 | 嘉兴 | 华东 | **72** 🟡 | 72 | 40 | 30.5 | 12°C | 22% | 1 |
| 29 | 厦门 | 华东 | **74** 🟡 | 74 | 43 | 24 | 16°C | 48% | 1.5 |
| 30 | 惠州 | 华南 | **74** 🟡 | 74 | 37 | 26.9 | 16.7°C | 51.3% | 2 |
| 31 | 福州 | 华东 | **74** 🟡 | 74 | 35 | 30.9 | 14°C | 58% | 5.6 |
| 32 | 太原 | 华北 | **76** 🟡 | 76 | 48 | 23.2 | 3°C | 18% | 2.5 |
| 33 | 绍兴 | 华东 | **76** 🟡 | 76 | 38 | 31.7 | 12°C | 22% | 1 |
| 34 | 唐山 | 华北 | **80** 🟡 | 80 | 42 | 23.6 | 5°C | 25% | 3.6 |
| 35 | 岳阳 | 华中 | **82** 🟡 | 82 | 30 | 42.3 | 15.6°C | 89% | 1 |
| 36 | 石家庄 | 华北 | **82** 🟡 | 82 | 50 | 24 | 7°C | 17% | 1.5 |
| 37 | 南京 | 华东 | **85** 🟡 | 85 | 52 | 24.4 | 11°C | 29% | 2.5 |
| 38 | 深圳 | 华南 | **85** 🟡 | 85 | 57 | 38.2 | 17.6°C | 98% | 3.6 |
| 39 | 长沙 | 华中 | **85** 🟡 | 85 | 44 | 37.8 | 14°C | 30% | 1.5 |
| 40 | 中山 | 华南 | **87** 🟡 | 87 | 55 | 28.5 | 16°C | 29% | 3.6 |
| 41 | 常州 | 华东 | **87** 🟡 | 87 | 52 | 31.3 | 12°C | 93% | 0.5 |
| 42 | 济南 | 华东 | **87** 🟡 | 87 | 61 | 22.4 | 0°C | 43% | 7.7 |
| 43 | 澳门 | 港澳台 | **91** 🟡 | 91 | 37 | 36.6 | 16°C | 51% | 5.1 |
| 44 | 珠海 | 华南 | **91** 🟡 | 91 | 37 | 36.6 | 16°C | 51% | 5.1 |
| 45 | 苏州 | 华东 | **91** 🟡 | 91 | 52 | 32.5 | 11°C | 25% | 2.5 |
| 46 | 上海 | 华东 | **93** 🟡 | 93 | 42 | 29.7 | 11°C | 25% | 2.5 |
| 47 | 南昌 | 华东 | **93** 🟡 | 93 | 44 | 33.8 | 2°C | 100% | 3.6 |
| 48 | 合肥 | 华东 | **93** 🟡 | 93 | 52 | 23.2 | 12°C | 30% | 1.5 |
| 49 | 洛阳 | 华中 | **93** 🟡 | 93 | 43 | 32.9 | 9.1°C | 29% | 0.5 |
| 50 | 贵阳 | 西南 | **95** 🟡 | 95 | 52 | 27.3 | 8°C | 61% | 2.5 |
| 51 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 52 | 芜湖 | 华东 | **97** 🟡 | 97 | 53 | 32.9 | 12°C | 27% | 1.5 |
| 53 | 桂林 | 华南 | **99** 🟡 | 99 | 51 | 21.6 | 11°C | 43% | 0.5 |
| 54 | 青岛 | 华东 | **99** 🟡 | 99 | 57 | 30.1 | 6°C | 26% | 3.6 |
| 55 | 武汉 | 华中 | **109** 🟠 | 109 | 47 | 24 | 12°C | 35% | 1.5 |
| 56 | 南宁 | 华南 | **112** 🟠 | 112 | 48 | 50.6 | 19°C | 25% | 1.5 |
| 57 | 南通 | 华东 | **112** 🟠 | 112 | 66 | 24.4 | 11°C | 25% | 2.5 |
| 58 | 温州 | 华东 | **114** 🟠 | 114 | 70 | 32.5 | 17°C | 72% | 2.5 |
| 59 | 襄阳 | 华中 | **117** 🟠 | 117 | 54 | 32.1 | 14.6°C | 100% | 2 |
| 60 | 重庆 | 西南 | **119** 🟠 | 119 | 50 | 15.1 | 8°C | 70% | 2.5 |
| 61 | 呼和浩特 | 华北 | **124** 🟠 | 124 | 69 | 23.6 | -8°C | 62% | 1.5 |
| 62 | 哈尔滨 | 东北 | **124** 🟠 | 124 | 46 | 21.2 | -12°C | 66% | 1.5 |
| 63 | 徐州 | 华东 | **147** 🟠 | 147 | 68 | 19.9 | 11.1°C | 78.6% | 0.1 |
| 64 | 宜昌 | 华中 | **151** 🔴 | 151 | 57 | 22.8 | 15.2°C | 80.1% | 1 |
| 65 | 绵阳 | 西南 | **152** 🔴 | 152 | 64 | 30.9 | 20°C | 44.1% | 3 |
| 66 | 临沂 | 华东 | **155** 🔴 | 155 | 81 | 27.3 | 18.7°C | 39.9% | 1 |
| 67 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 68 | 成都 | 西南 | **158** 🔴 | 158 | 65 | 28.5 | 10°C | 49% | 0.5 |
| 69 | 喀什 | 西北 | **160** 🔴 | 160 | 72 | 21.6 | -6°C | 79% | 1.5 |
| 70 | 西安 | 西北 | **166** 🔴 | 166 | 85 | 18.7 | 6°C | 38% | 1.5 |
| 71 | 兰州 | 西北 | **179** 🔴 | 179 | 79 | 24.8 | -2°C | 33% | 0.5 |
| 72 | 乌鲁木齐 | 西北 | **194** 🔴 | 194 | 109 | 12.2 | -21°C | 76% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
