# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-229%20Days-teal.svg)](data/)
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

## 📊 当前全国概览（更新时间：2026-12-31 20:06 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **108.2** |
| 优良率（AQI ≤ 100） | **50.0%** |
| 当前空气最优 | 🟢 **福州**（AQI 21） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 236） |
| 等级分布 | 🟢优 16 · 🟡良 20 · 🟠轻度 8 · 🔴中度 27 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 福州 | 华东 | **21** 🟢 | 21 | 19 | 17.1 | 16°C | 77% | 2.5 |
| 2 | 天津 | 华北 | **24** 🟢 | 21 | 10 | 23.6 | -8°C | 28% | 6.6 |
| 3 | 北京 | 华北 | **26** 🟢 | 9 | 10 | 25.6 | -9°C | 21% | 9.7 |
| 4 | 延安 | 西北 | **29** 🟢 | 21 | 20 | 29.3 | 14.6°C | 30% | 4 |
| 5 | 太原 | 华北 | **32** 🟢 | 25 | 32 | 23.2 | -8°C | 28% | 4.6 |
| 6 | 保定 | 华北 | **34** 🟢 | 13 | 34 | 26 | -3°C | 15% | 3.6 |
| 7 | 昆明 | 西南 | **35** 🟢 | 30 | 17 | 34.6 | 16°C | 25% | 5.6 |
| 8 | 拉萨 | 西南 | **37** 🟢 | 30 | 19 | 36.6 | 12°C | 10% | 6.6 |
| 9 | 三亚 | 华南 | **38** 🟢 | 38 | 16 | 28.5 | 25°C | 78% | 0.5 |
| 10 | 青岛 | 华东 | **38** 🟢 | 34 | 38 | 24 | -3°C | 63% | 5.6 |
| 11 | 大连 | 东北 | **39** 🟢 | 30 | 39 | 23.6 | -6°C | 38% | 5.6 |
| 12 | 哈尔滨 | 东北 | **42** 🟢 | 42 | 30 | 22.4 | -19°C | 77% | 4.6 |
| 13 | 海口 | 华南 | **42** 🟢 | 42 | 25 | 39.8 | 22°C | 88% | 3.6 |
| 14 | 石家庄 | 华北 | **42** 🟢 | 42 | 30 | 24.4 | -3°C | 15% | 3.6 |
| 15 | 烟台 | 华东 | **44** 🟢 | 25 | 44 | 28.5 | 15.6°C | 55% | 4 |
| 16 | 唐山 | 华北 | **50** 🟢 | 50 | 18 | 26 | -7°C | 26% | 5.6 |
| 17 | 潍坊 | 华东 | **52** 🟡 | 5 | 52 | 21.2 | 22.6°C | 25.1% | 2 |
| 18 | 临沂 | 华东 | **53** 🟡 | 53 | 40 | 18.3 | 18.7°C | 39.9% | 1 |
| 19 | 温州 | 华东 | **53** 🟡 | 53 | 23 | 22.8 | 17°C | 72% | 2.5 |
| 20 | 台北 | 港澳台 | **55** 🟡 | 55 | 30 | 20.8 | 21°C | 75% | 4.3 |
| 21 | 呼和浩特 | 华北 | **63** 🟡 | 63 | 11 | 25.2 | -25°C | 76% | 1.5 |
| 22 | 邯郸 | 华北 | **68** 🟡 | 68 | 68 | 24 | 20.3°C | 36.2% | 4 |
| 23 | 长春 | 东北 | **70** 🟡 | 70 | 51 | 19.5 | -16°C | 50% | 3.6 |
| 24 | 济南 | 华东 | **72** 🟡 | 17 | 72 | 21.6 | 0°C | 43% | 7.7 |
| 25 | 成都 | 西南 | **74** 🟡 | 74 | 58 | 25.2 | 7°C | 42% | 3.6 |
| 26 | 惠州 | 华南 | **80** 🟡 | 80 | 60 | 13.5 | 19.5°C | 95.7% | 1 |
| 27 | 厦门 | 华东 | **82** 🟡 | 82 | 49 | 25.2 | 18°C | 88% | 1.5 |
| 28 | 西安 | 西北 | **85** 🟡 | 85 | 48 | 24.4 | 1°C | 43% | 2.5 |
| 29 | 香港 | 港澳台 | **88** 🟡 | 88 | 43 | 5 | 22.7°C | 78% | 1.5 |
| 30 | 上海 | 华东 | **93** 🟡 | 93 | 36 | 30.1 | 7°C | 75% | 8.7 |
| 31 | 贵阳 | 西南 | **93** 🟡 | 93 | 33 | 19.1 | 6°C | 75% | 1.5 |
| 32 | 沈阳 | 东北 | **95** 🟡 | 46 | 95 | 19.5 | -11°C | 39% | 5.6 |
| 33 | 洛阳 | 华中 | **95** 🟡 | 95 | 56 | 28.9 | 10.5°C | 66% | 5.6 |
| 34 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 35 | 东莞 | 华南 | **97** 🟡 | 97 | 56 | 26 | 21°C | 82% | 1.5 |
| 36 | 绵阳 | 西南 | **97** 🟡 | 97 | 58 | 21.6 | 20°C | 44.1% | 3 |
| 37 | 兰州 | 西北 | **104** 🟠 | 104 | 58 | 26 | -10°C | 72% | 4.6 |
| 38 | 郑州 | 华中 | **104** 🟠 | 104 | 68 | 20.4 | 4°C | 41% | 3.6 |
| 39 | 赣州 | 华东 | **107** 🟠 | 107 | 46 | 21.6 | 18.6°C | 89.3% | 1 |
| 40 | 嘉兴 | 华东 | **127** 🟠 | 127 | 60 | 13.5 | 8.5°C | 65.5% | 7.2 |
| 41 | 喀什 | 西北 | **134** 🟠 | 134 | 54 | 24.8 | -7°C | 79% | 1.5 |
| 42 | 无锡 | 华东 | **144** 🟠 | 144 | 55 | 26.4 | 12°C | 93% | 0.5 |
| 43 | 苏州 | 华东 | **144** 🟠 | 144 | 60 | 27.3 | 7°C | 75% | 8.7 |
| 44 | 泉州 | 华东 | **147** 🟠 | 147 | 60 | 28.5 | 18°C | 88% | 1.5 |
| 45 | 广州 | 华南 | **151** 🔴 | 151 | 76 | 27.7 | 19°C | 65.5% | 6.6 |
| 46 | 南宁 | 华南 | **152** 🔴 | 152 | 67 | 28.9 | 17°C | 88% | 0.5 |
| 47 | 绍兴 | 华东 | **152** 🔴 | 152 | 73 | 27.3 | 8.5°C | 65.5% | 7.2 |
| 48 | 深圳 | 华南 | **153** 🔴 | 153 | 84 | 39.4 | 23.3°C | 95.7% | 3 |
| 49 | 宜昌 | 华中 | **154** 🔴 | 154 | 76 | 35.4 | 15.2°C | 80.1% | 1 |
| 50 | 徐州 | 华东 | **154** 🔴 | 154 | 64 | 18.7 | 11.1°C | 78.6% | 0.1 |
| 51 | 宁波 | 华东 | **155** 🔴 | 155 | 71 | 20.8 | 9°C | 61% | 7.7 |
| 52 | 襄阳 | 华中 | **155** 🔴 | 155 | 55 | 30.1 | 14.6°C | 100% | 2 |
| 53 | 常州 | 华东 | **156** 🔴 | 156 | 68 | 25.6 | 12°C | 93% | 0.5 |
| 54 | 桂林 | 华南 | **156** 🔴 | 156 | 58 | 20.4 | 11°C | 71% | 3.6 |
| 55 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 56 | 重庆 | 西南 | **158** 🔴 | 158 | 67 | 21.2 | 10°C | 71% | 1.5 |
| 57 | 长沙 | 华中 | **158** 🔴 | 158 | 78 | 41.9 | 10°C | 43% | 5.6 |
| 58 | 南通 | 华东 | **159** 🔴 | 159 | 25 | 28.1 | 7°C | 75% | 8.7 |
| 59 | 杭州 | 华东 | **160** 🔴 | 160 | 86 | 23.2 | 8.5°C | 65.5% | 7.2 |
| 60 | 南昌 | 华东 | **161** 🔴 | 161 | 83 | 37.8 | 2°C | 100% | 3.6 |
| 61 | 岳阳 | 华中 | **161** 🔴 | 161 | 81 | 38.2 | 15.6°C | 89% | 1 |
| 62 | 金华 | 华东 | **161** 🔴 | 161 | 77 | 6.5 | 13.6°C | 96.2% | 2 |
| 63 | 武汉 | 华中 | **162** 🔴 | 162 | 62 | 36.6 | 8°C | 39% | 3.6 |
| 64 | 中山 | 华南 | **166** 🔴 | 166 | 80 | 45.5 | 21°C | 82% | 1.5 |
| 65 | 澳门 | 港澳台 | **169** 🔴 | 169 | 75 | 53.9 | 21°C | 88% | 1.5 |
| 66 | 珠海 | 华南 | **169** 🔴 | 169 | 75 | 53.9 | 21°C | 88% | 1.5 |
| 67 | 扬州 | 华东 | **172** 🔴 | 172 | 78 | 17.9 | 6°C | 70% | 3.6 |
| 68 | 南京 | 华东 | **181** 🔴 | 181 | 87 | 17.5 | 6°C | 70% | 3.6 |
| 69 | 佛山 | 华南 | **190** 🔴 | 190 | 101 | 32.5 | 19°C | 68% | 5.6 |
| 70 | 芜湖 | 华东 | **193** 🔴 | 193 | 113 | 13.9 | 6°C | 70% | 3.6 |
| 71 | 合肥 | 华东 | **194** 🔴 | 194 | 101 | 23.6 | 6°C | 70% | 5.6 |
| 72 | 乌鲁木齐 | 西北 | **236** 🟣 | 236 | 126 | 3.3 | -18°C | 77% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
