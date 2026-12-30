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

## 📊 当前全国概览（更新时间：2026-12-31 07:53 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **129.5** |
| 优良率（AQI ≤ 100） | **29.2%** |
| 当前空气最优 | 🟢 **沈阳**（AQI 20） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 338） |
| 等级分布 | 🟢优 8 · 🟡良 13 · 🟠轻度 13 · 🔴中度 37 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 沈阳 | 东北 | **20** 🟢 | 13 | 11 | 19.5 | -8°C | 40% | 2.5 |
| 2 | 昆明 | 西南 | **25** 🟢 | 13 | 17 | 24.8 | 9°C | 46% | 6.6 |
| 3 | 北京 | 华北 | **27** 🟢 | 17 | 14 | 26.9 | -2°C | 20% | 12.8 |
| 4 | 天津 | 华北 | **27** 🟢 | 21 | 22 | 27.3 | 1°C | 29% | 11.8 |
| 5 | 大连 | 东北 | **30** 🟢 | 30 | 24 | 22 | -4°C | 38% | 5.6 |
| 6 | 长春 | 东北 | **40** 🟢 | 38 | 40 | 19.9 | -13°C | 51% | 3.6 |
| 7 | 台北 | 港澳台 | **42** 🟢 | 42 | 19 | 4 | 15°C | 93% | 1.2 |
| 8 | 拉萨 | 西南 | **46** 🟢 | 46 | 23 | 16.7 | 12°C | 10% | 6.6 |
| 9 | 呼和浩特 | 华北 | **53** 🟡 | 53 | 20 | 24.4 | -16°C | 50% | 7.7 |
| 10 | 西安 | 西北 | **53** 🟡 | 53 | 34 | 21.6 | 1°C | 43% | 3.6 |
| 11 | 三亚 | 华南 | **57** 🟡 | 57 | 13 | 11.4 | 18°C | 88% | 0.5 |
| 12 | 香港 | 港澳台 | **57** 🟡 | 57 | 23 | 17.1 | 20°C | 82% | 8 |
| 13 | 贵阳 | 西南 | **65** 🟡 | 65 | 25 | 16.7 | 6°C | 75% | 4.6 |
| 14 | 兰州 | 西北 | **68** 🟡 | 68 | 67 | 19.9 | -18°C | 84% | 0.5 |
| 15 | 唐山 | 华北 | **70** 🟡 | 70 | 37 | 26.4 | 1°C | 43% | 4.6 |
| 16 | 延安 | 西北 | **70** 🟡 | 70 | 33 | 25.2 | 14.6°C | 30% | 4 |
| 17 | 惠州 | 华南 | **78** 🟡 | 78 | 34 | 4.1 | 20.1°C | 96.9% | 1 |
| 18 | 海口 | 华南 | **89** 🟡 | 89 | 35 | 9.8 | 16°C | 100% | 1.5 |
| 19 | 太原 | 华北 | **95** 🟡 | 95 | 63 | 13.5 | -2°C | 50% | 5.6 |
| 20 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 21 | 厦门 | 华东 | **97** 🟡 | 97 | 48 | 0.9 | 16°C | 93% | 0.5 |
| 22 | 福州 | 华东 | **104** 🟠 | 104 | 45 | 1.7 | 14°C | 93% | 1.5 |
| 23 | 温州 | 华东 | **107** 🟠 | 107 | 51 | 1.7 | 17°C | 72% | 2.5 |
| 24 | 洛阳 | 华中 | **109** 🟠 | 109 | 68 | 22.4 | 16.6°C | 46% | 1.5 |
| 25 | 赣州 | 华东 | **109** 🟠 | 109 | 40 | 13.9 | 18.6°C | 89.3% | 1 |
| 26 | 泉州 | 华东 | **112** 🟠 | 112 | 34 | 7.4 | 16°C | 93% | 0.5 |
| 27 | 澳门 | 港澳台 | **117** 🟠 | 117 | 65 | 10.2 | 20°C | 93% | 1.5 |
| 28 | 珠海 | 华南 | **117** 🟠 | 117 | 65 | 10.2 | 20°C | 93% | 1.5 |
| 29 | 深圳 | 华南 | **124** 🟠 | 124 | 57 | 32.9 | 20.3°C | 96.9% | 2 |
| 30 | 青岛 | 华东 | **124** 🟠 | 124 | 53 | 27.7 | 3°C | 80% | 3.6 |
| 31 | 杭州 | 华东 | **132** 🟠 | 132 | 56 | 0.9 | 8°C | 81% | 0.5 |
| 32 | 襄阳 | 华中 | **132** 🟠 | 132 | 58 | 24 | 14.6°C | 100% | 2 |
| 33 | 南宁 | 华南 | **137** 🟠 | 137 | 52 | 19.1 | 13°C | 100% | 0.5 |
| 34 | 东莞 | 华南 | **149** 🟠 | 149 | 67 | 1.7 | 19°C | 88% | 2 |
| 35 | 喀什 | 西北 | **152** 🔴 | 152 | 61 | 22.4 | -8°C | 85% | 0.5 |
| 36 | 重庆 | 西南 | **152** 🔴 | 152 | 63 | 6.1 | 7°C | 100% | 1.5 |
| 37 | 南昌 | 华东 | **154** 🔴 | 154 | 66 | 7.8 | 2°C | 100% | 3.6 |
| 38 | 烟台 | 华东 | **155** 🔴 | 155 | 64 | 27.3 | 15.6°C | 55% | 4 |
| 39 | 宁波 | 华东 | **157** 🔴 | 157 | 74 | 1.7 | 10°C | 81% | 1.5 |
| 40 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 41 | 广州 | 华南 | **158** 🔴 | 158 | 86 | 0.5 | 17°C | 90.5% | 1 |
| 42 | 潍坊 | 华东 | **158** 🔴 | 158 | 74 | 9.4 | 22.6°C | 25.1% | 2 |
| 43 | 上海 | 华东 | **159** 🔴 | 159 | 69 | 3.3 | 9°C | 81% | 2.5 |
| 44 | 绍兴 | 华东 | **159** 🔴 | 159 | 72 | 0.5 | 8°C | 81% | 0.5 |
| 45 | 桂林 | 华南 | **160** 🔴 | 160 | 50 | 13.5 | 11°C | 100% | 0.5 |
| 46 | 石家庄 | 华北 | **160** 🔴 | 160 | 79 | 11 | 1°C | 51% | 1.5 |
| 47 | 保定 | 华北 | **162** 🔴 | 162 | 82 | 2.5 | 1°C | 51% | 1.5 |
| 48 | 中山 | 华南 | **163** 🔴 | 163 | 65 | 0.5 | 19°C | 88% | 1.5 |
| 49 | 哈尔滨 | 东北 | **164** 🔴 | 164 | 70 | 10.6 | -16°C | 71% | 5.6 |
| 50 | 金华 | 华东 | **164** 🔴 | 164 | 82 | 0.9 | 13.6°C | 96.2% | 2 |
| 51 | 常州 | 华东 | **167** 🔴 | 167 | 87 | 0.9 | 12°C | 93% | 0.5 |
| 52 | 扬州 | 华东 | **167** 🔴 | 167 | 80 | 4.1 | 6°C | 87% | 1.5 |
| 53 | 武汉 | 华中 | **167** 🔴 | 167 | 70 | 15.9 | 7°C | 75% | 1.5 |
| 54 | 临沂 | 华东 | **168** 🔴 | 168 | 84 | 2.5 | 18.7°C | 39.9% | 1 |
| 55 | 佛山 | 华南 | **169** 🔴 | 169 | 86 | 0.5 | 17°C | 93% | 0.5 |
| 56 | 徐州 | 华东 | **169** 🔴 | 169 | 78 | 7.4 | 11.1°C | 78.6% | 0.1 |
| 57 | 长沙 | 华中 | **169** 🔴 | 169 | 79 | 10.2 | 10°C | 57% | 5.6 |
| 58 | 嘉兴 | 华东 | **170** 🔴 | 170 | 86 | 0.5 | 8°C | 81% | 0.5 |
| 59 | 芜湖 | 华东 | **173** 🔴 | 173 | 95 | 1.7 | 6°C | 87% | 1.5 |
| 60 | 无锡 | 华东 | **174** 🔴 | 174 | 85 | 1.3 | 12°C | 93% | 0.5 |
| 61 | 苏州 | 华东 | **174** 🔴 | 174 | 94 | 1.3 | 9°C | 81% | 2.5 |
| 62 | 南京 | 华东 | **175** 🔴 | 175 | 82 | 7 | 6°C | 87% | 1.5 |
| 63 | 南通 | 华东 | **175** 🔴 | 175 | 89 | 0.5 | 9°C | 81% | 2.5 |
| 64 | 岳阳 | 华中 | **175** 🔴 | 175 | 86 | 7.4 | 15.6°C | 89% | 1 |
| 65 | 邯郸 | 华北 | **175** 🔴 | 175 | 93 | 18.7 | 20.3°C | 36.2% | 4 |
| 66 | 绵阳 | 西南 | **178** 🔴 | 178 | 90 | 9.4 | 20°C | 44.1% | 3 |
| 67 | 成都 | 西南 | **180** 🔴 | 180 | 92 | 4.5 | 6°C | 81% | 0.5 |
| 68 | 济南 | 华东 | **183** 🔴 | 183 | 90 | 9.4 | 0°C | 43% | 7.7 |
| 69 | 合肥 | 华东 | **188** 🔴 | 188 | 96 | 1.7 | 5°C | 86% | 4.6 |
| 70 | 宜昌 | 华中 | **188** 🔴 | 188 | 90 | 3.3 | 15.2°C | 80.1% | 1 |
| 71 | 郑州 | 华中 | **189** 🔴 | 189 | 99 | 4.5 | 3°C | 69% | 2.5 |
| 72 | 乌鲁木齐 | 西北 | **338** 🟤 | 338 | 190 | 1.7 | -21°C | 83% | 0.2 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
