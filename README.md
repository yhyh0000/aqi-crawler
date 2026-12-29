# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-227%20Days-teal.svg)](data/)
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

## 📊 当前全国概览（更新时间：2026-12-29 09:43 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **120.0** |
| 优良率（AQI ≤ 100） | **37.5%** |
| 当前空气最优 | 🟢 **拉萨**（AQI 39） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 288） |
| 等级分布 | 🟢优 1 · 🟡良 26 · 🟠轻度 24 · 🔴中度 20 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 拉萨 | 西南 | **39** 🟢 | 25 | 39 | 10.6 | 12°C | 10% | 6.6 |
| 2 | 三亚 | 华南 | **53** 🟡 | 53 | 24 | 26.9 | 22°C | 64% | 0.5 |
| 3 | 台北 | 港澳台 | **53** 🟡 | 53 | 10 | 2.4 | 16°C | 93% | 1.7 |
| 4 | 太原 | 华北 | **53** 🟡 | 53 | 38 | 13 | -6°C | 49% | 1.5 |
| 5 | 香港 | 港澳台 | **53** 🟡 | 53 | 22 | 5.7 | 15.5°C | 48% | 5 |
| 6 | 北京 | 华北 | **68** 🟡 | 68 | 44 | 17.1 | -1°C | 46% | 2.5 |
| 7 | 昆明 | 西南 | **68** 🟡 | 68 | 20 | 19.5 | 11°C | 62% | 6.6 |
| 8 | 惠州 | 华南 | **70** 🟡 | 70 | 30 | 15.5 | 15.7°C | 63.1% | 1 |
| 9 | 赣州 | 华东 | **70** 🟡 | 70 | 46 | 5.3 | 18.6°C | 89.3% | 1 |
| 10 | 泉州 | 华东 | **74** 🟡 | 74 | 30 | 19.9 | 13°C | 82% | 1.5 |
| 11 | 海口 | 华南 | **74** 🟡 | 74 | 38 | 30.5 | 20°C | 77% | 4.6 |
| 12 | 厦门 | 华东 | **78** 🟡 | 78 | 31 | 19.1 | 13°C | 82% | 1.5 |
| 13 | 哈尔滨 | 东北 | **78** 🟡 | 78 | 34 | 12.6 | -16°C | 71% | 3.6 |
| 14 | 广州 | 华南 | **80** 🟡 | 80 | 41 | 2.5 | 12°C | 58% | 0.5 |
| 15 | 大连 | 东北 | **82** 🟡 | 82 | 51 | 6.5 | 2°C | 64% | 1.5 |
| 16 | 福州 | 华东 | **87** 🟡 | 87 | 26 | 17.9 | 11°C | 87% | 2.5 |
| 17 | 延安 | 西北 | **89** 🟡 | 89 | 38 | 4.1 | 14.6°C | 30% | 4 |
| 18 | 澳门 | 港澳台 | **91** 🟡 | 91 | 47 | 11.4 | 15°C | 58% | 5.1 |
| 19 | 珠海 | 华南 | **91** 🟡 | 91 | 47 | 11.4 | 15°C | 58% | 5.1 |
| 20 | 绍兴 | 华东 | **91** 🟡 | 91 | 46 | 8.6 | 5°C | 70% | 1.5 |
| 21 | 石家庄 | 华北 | **93** 🟡 | 93 | 69 | 2.9 | -1°C | 59% | 1.5 |
| 22 | 杭州 | 华东 | **95** 🟡 | 95 | 45 | 6.1 | 5°C | 70% | 1.5 |
| 23 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 24 | 长春 | 东北 | **95** 🟡 | 95 | 31 | 13.9 | -12°C | 60% | 2.5 |
| 25 | 深圳 | 华南 | **97** 🟡 | 97 | 53 | 32.1 | 17.6°C | 60.6% | 4.6 |
| 26 | 贵阳 | 西南 | **97** 🟡 | 97 | 60 | 18.7 | 5°C | 86% | 1.5 |
| 27 | 中山 | 华南 | **99** 🟡 | 99 | 52 | 4.1 | 14°C | 41% | 4.6 |
| 28 | 天津 | 华北 | **102** 🟠 | 102 | 68 | 5.3 | -1°C | 59% | 0.5 |
| 29 | 长沙 | 华中 | **104** 🟠 | 104 | 48 | 9.8 | 8°C | 61% | 0.5 |
| 30 | 南昌 | 华东 | **107** 🟠 | 107 | 51 | 16.3 | 2°C | 100% | 3.6 |
| 31 | 温州 | 华东 | **107** 🟠 | 107 | 61 | 9 | 17°C | 72% | 2.5 |
| 32 | 东莞 | 华南 | **109** 🟠 | 109 | 55 | 3.7 | 13°C | 45% | 3 |
| 33 | 南京 | 华东 | **112** 🟠 | 112 | 56 | 3.7 | 2°C | 93% | 0.5 |
| 34 | 宁波 | 华东 | **114** 🟠 | 114 | 57 | 2.9 | 4°C | 64% | 1.5 |
| 35 | 沈阳 | 东北 | **114** 🟠 | 114 | 52 | 5.3 | -12°C | 78% | 0.5 |
| 36 | 唐山 | 华北 | **117** 🟠 | 117 | 65 | 6.5 | -1°C | 59% | 0.5 |
| 37 | 嘉兴 | 华东 | **117** 🟠 | 117 | 60 | 3.7 | 5°C | 70% | 1.5 |
| 38 | 金华 | 华东 | **122** 🟠 | 122 | 59 | 3.7 | 13.6°C | 96.2% | 2 |
| 39 | 呼和浩特 | 华北 | **124** 🟠 | 124 | 68 | 1.7 | -21°C | 83% | 0.5 |
| 40 | 保定 | 华北 | **127** 🟠 | 127 | 96 | 8.2 | -1°C | 59% | 1.5 |
| 41 | 济南 | 华东 | **127** 🟠 | 127 | 72 | 0.5 | 0°C | 43% | 7.7 |
| 42 | 上海 | 华东 | **132** 🟠 | 132 | 64 | 8.2 | 9°C | 53% | 0.2 |
| 43 | 青岛 | 华东 | **132** 🟠 | 132 | 59 | 7 | -2°C | 68% | 0.5 |
| 44 | 南宁 | 华南 | **134** 🟠 | 134 | 41 | 11.8 | 9°C | 81% | 0.5 |
| 45 | 邯郸 | 华北 | **134** 🟠 | 134 | 71 | 4.1 | 20.3°C | 36.2% | 4 |
| 46 | 佛山 | 华南 | **137** 🟠 | 137 | 63 | 2.5 | 12°C | 58% | 0.5 |
| 47 | 烟台 | 华东 | **137** 🟠 | 137 | 59 | 6.1 | 15.6°C | 55% | 4 |
| 48 | 武汉 | 华中 | **139** 🟠 | 139 | 55 | 13 | 8°C | 57% | 2.5 |
| 49 | 桂林 | 华南 | **144** 🟠 | 144 | 59 | 4.1 | 7°C | 93% | 0.5 |
| 50 | 岳阳 | 华中 | **147** 🟠 | 147 | 62 | 9.8 | 15.6°C | 89% | 1 |
| 51 | 苏州 | 华东 | **147** 🟠 | 147 | 72 | 4.9 | 9°C | 53% | 0.2 |
| 52 | 常州 | 华东 | **152** 🔴 | 152 | 68 | 1.7 | 12°C | 93% | 0.5 |
| 53 | 无锡 | 华东 | **152** 🔴 | 152 | 72 | 4.5 | 12°C | 93% | 0.5 |
| 54 | 郑州 | 华中 | **152** 🔴 | 152 | 59 | 3.7 | 1°C | 59% | 0.5 |
| 55 | 洛阳 | 华中 | **155** 🔴 | 155 | 71 | 12.2 | 16.6°C | 16% | 2 |
| 56 | 合肥 | 华东 | **156** 🔴 | 156 | 79 | 0.5 | 3°C | 74% | 1.5 |
| 57 | 临沂 | 华东 | **157** 🔴 | 157 | 81 | 7.4 | 18.7°C | 39.9% | 1 |
| 58 | 芜湖 | 华东 | **157** 🔴 | 157 | 74 | 3.7 | 2°C | 93% | 0.5 |
| 59 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 60 | 潍坊 | 华东 | **159** 🔴 | 159 | 91 | 0.9 | 22.6°C | 25.1% | 2 |
| 61 | 南通 | 华东 | **161** 🔴 | 161 | 96 | 1.7 | 9°C | 53% | 0.2 |
| 62 | 重庆 | 西南 | **162** 🔴 | 162 | 68 | 2.9 | 7°C | 87% | 0.5 |
| 63 | 扬州 | 华东 | **163** 🔴 | 163 | 96 | 2.5 | 2°C | 93% | 0.5 |
| 64 | 兰州 | 西北 | **164** 🔴 | 164 | 81 | 0.9 | -15°C | 77% | 0.5 |
| 65 | 成都 | 西南 | **165** 🔴 | 165 | 76 | 0.9 | 4°C | 93% | 0.5 |
| 66 | 宜昌 | 华中 | **167** 🔴 | 167 | 71 | 2.1 | 15.2°C | 80.1% | 1 |
| 67 | 襄阳 | 华中 | **168** 🔴 | 168 | 85 | 3.7 | 14.6°C | 100% | 2 |
| 68 | 喀什 | 西北 | **169** 🔴 | 169 | 80 | 14.3 | -9°C | 92% | 1.5 |
| 69 | 徐州 | 华东 | **174** 🔴 | 174 | 94 | 4.9 | 11.1°C | 78.6% | 0.1 |
| 70 | 绵阳 | 西南 | **177** 🔴 | 177 | 94 | 9.8 | 20°C | 44.1% | 3 |
| 71 | 西安 | 西北 | **185** 🔴 | 185 | 99 | 2.1 | -2°C | 74% | 1.5 |
| 72 | 乌鲁木齐 | 西北 | **288** 🟣 | 288 | 162 | 1.7 | -19°C | 77% | 1.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
