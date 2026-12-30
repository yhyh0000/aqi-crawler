# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-228%20Days-teal.svg)](data/)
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

## 📊 当前全国概览（更新时间：2026-12-30 13:57 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **125.5** |
| 优良率（AQI ≤ 100） | **33.3%** |
| 当前空气最优 | 🟢 **台北**（AQI 15） |
| 当前污染最重 | 🔴 **桂林**（AQI 190） |
| 等级分布 | 🟢优 5 · 🟡良 19 · 🟠轻度 14 · 🔴中度 34 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 台北 | 港澳台 | **15** 🟢 | 61 | 20 | 15.2 | 22°C | 79.3% | 2 |
| 2 | 拉萨 | 西南 | **33** 🟢 | 13 | 11 | 32.9 | 12°C | 10% | 6.6 |
| 3 | 昆明 | 西南 | **38** 🟢 | 38 | 31 | 37 | 19°C | 24% | 9.7 |
| 4 | 南通 | 华东 | **42** 🟢 | 42 | 33 | 27.3 | 11°C | 76% | 2.5 |
| 5 | 青岛 | 华东 | **42** 🟢 | 42 | 20 | 33.3 | 8°C | 61% | 4.6 |
| 6 | 三亚 | 华南 | **53** 🟡 | 53 | 11 | 41.5 | 28°C | 51% | 2.5 |
| 7 | 大连 | 东北 | **55** 🟡 | 55 | 26 | 31.3 | 7°C | 48% | 3.6 |
| 8 | 烟台 | 华东 | **55** 🟡 | 55 | 20 | 30.1 | 15.6°C | 55% | 4 |
| 9 | 兰州 | 西北 | **57** 🟡 | 57 | 40 | 32.5 | -6°C | 45% | 1.5 |
| 10 | 福州 | 华东 | **57** 🟡 | 57 | 21 | 20.8 | 15°C | 87% | 2.5 |
| 11 | 泉州 | 华东 | **59** 🟡 | 59 | 25 | 29.3 | 18°C | 77% | 1.5 |
| 12 | 哈尔滨 | 东北 | **68** 🟡 | 68 | 42 | 19.5 | -4°C | 53% | 3.6 |
| 13 | 上海 | 华东 | **70** 🟡 | 70 | 37 | 20.4 | 11.5°C | 76% | 2.5 |
| 14 | 无锡 | 华东 | **72** 🟡 | 72 | 43 | 28.1 | 12°C | 93% | 0.5 |
| 15 | 香港 | 港澳台 | **72** 🟡 | 72 | 34 | 16.2 | 20°C | 68% | 6 |
| 16 | 延安 | 西北 | **80** 🟡 | 80 | 60 | 32.1 | 14.6°C | 30% | 4 |
| 17 | 潍坊 | 华东 | **82** 🟡 | 82 | 42 | 32.5 | 22.6°C | 25.1% | 2 |
| 18 | 苏州 | 华东 | **85** 🟡 | 85 | 50 | 16.7 | 11°C | 76% | 2.5 |
| 19 | 海口 | 华南 | **89** 🟡 | 89 | 52 | 54.5 | 25°C | 69% | 1.5 |
| 20 | 嘉兴 | 华东 | **91** 🟡 | 91 | 46 | 22 | 10°C | 71% | 0.5 |
| 21 | 厦门 | 华东 | **93** 🟡 | 93 | 47 | 15.9 | 18°C | 77% | 1.5 |
| 22 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 23 | 赣州 | 华东 | **97** 🟡 | 97 | 52 | 15.5 | 18.6°C | 89.3% | 1 |
| 24 | 石家庄 | 华北 | **99** 🟡 | 99 | 71 | 11.4 | 4°C | 35% | 0.5 |
| 25 | 温州 | 华东 | **102** 🟠 | 102 | 55 | 14.3 | 17°C | 72% | 2.5 |
| 26 | 常州 | 华东 | **104** 🟠 | 104 | 55 | 9.4 | 12°C | 93% | 0.5 |
| 27 | 惠州 | 华南 | **104** 🟠 | 104 | 52 | 24.8 | 20.7°C | 81.4% | 2 |
| 28 | 太原 | 华北 | **117** 🟠 | 117 | 63 | 7.4 | 1°C | 37% | 0.5 |
| 29 | 临沂 | 华东 | **119** 🟠 | 119 | 62 | 22.4 | 18.7°C | 39.9% | 1 |
| 30 | 徐州 | 华东 | **127** 🟠 | 127 | 54 | 18.7 | 11.1°C | 78.6% | 0.1 |
| 31 | 扬州 | 华东 | **127** 🟠 | 127 | 63 | 9.4 | 8°C | 70% | 1.5 |
| 32 | 北京 | 华北 | **132** 🟠 | 132 | 71 | 9.4 | 2°C | 34% | 0.5 |
| 33 | 长春 | 东北 | **134** 🟠 | 134 | 60 | 26 | 0°C | 50% | 5.6 |
| 34 | 沈阳 | 东北 | **137** 🟠 | 137 | 68 | 24.4 | 3°C | 55% | 5.6 |
| 35 | 深圳 | 华南 | **137** 🟠 | 137 | 68 | 33.8 | 22.9°C | 89.3% | 3 |
| 36 | 南昌 | 华东 | **142** 🟠 | 142 | 61 | 8.2 | 2°C | 100% | 3.6 |
| 37 | 贵阳 | 西南 | **147** 🟠 | 147 | 59 | 30.1 | 11°C | 71% | 7.7 |
| 38 | 金华 | 华东 | **147** 🟠 | 147 | 73 | 7.4 | 13.6°C | 96.2% | 2 |
| 39 | 保定 | 华北 | **154** 🔴 | 154 | 84 | 9 | 4°C | 35% | 0.5 |
| 40 | 呼和浩特 | 华北 | **154** 🔴 | 154 | 80 | 13 | -8°C | 72% | 2.5 |
| 41 | 宁波 | 华东 | **154** 🔴 | 154 | 77 | 4.5 | 12°C | 66% | 2.5 |
| 42 | 重庆 | 西南 | **154** 🔴 | 154 | 66 | 10.2 | 10°C | 71% | 3.6 |
| 43 | 广州 | 华南 | **157** 🔴 | 157 | 81 | 5.3 | 18°C | 59% | 0.5 |
| 44 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 45 | 东莞 | 华南 | **158** 🔴 | 158 | 87 | 10.2 | 19°C | 68% | 2.5 |
| 46 | 合肥 | 华东 | **158** 🔴 | 158 | 69 | 12.2 | 8°C | 61% | 1.5 |
| 47 | 武汉 | 华中 | **158** 🔴 | 158 | 61 | 13 | 10°C | 57% | 1.5 |
| 48 | 杭州 | 华东 | **159** 🔴 | 159 | 80 | 9.8 | 10°C | 71% | 0.5 |
| 49 | 济南 | 华东 | **159** 🔴 | 159 | 67 | 28.5 | 0°C | 43% | 7.7 |
| 50 | 长沙 | 华中 | **159** 🔴 | 159 | 82 | 10.2 | 10°C | 43% | 1.5 |
| 51 | 绍兴 | 华东 | **160** 🔴 | 160 | 76 | 6.5 | 10°C | 71% | 0.5 |
| 52 | 南京 | 华东 | **162** 🔴 | 162 | 70 | 16.3 | 8°C | 70% | 1.5 |
| 53 | 南宁 | 华南 | **163** 🔴 | 163 | 70 | 26.9 | 18°C | 59% | 0.5 |
| 54 | 襄阳 | 华中 | **164** 🔴 | 164 | 81 | 18.7 | 14.6°C | 100% | 2 |
| 55 | 澳门 | 港澳台 | **165** 🔴 | 165 | 98 | 17.1 | 19°C | 82% | 2.5 |
| 56 | 珠海 | 华南 | **165** 🔴 | 165 | 98 | 17.1 | 19°C | 82% | 2.5 |
| 57 | 喀什 | 西北 | **166** 🔴 | 166 | 76 | 22.8 | -8°C | 85% | 0.5 |
| 58 | 岳阳 | 华中 | **167** 🔴 | 167 | 73 | 13.9 | 15.6°C | 89% | 1 |
| 59 | 中山 | 华南 | **168** 🔴 | 168 | 94 | 7 | 19°C | 68% | 2.5 |
| 60 | 绵阳 | 西南 | **169** 🔴 | 169 | 80 | 24 | 20°C | 44.1% | 3 |
| 61 | 芜湖 | 华东 | **171** 🔴 | 171 | 82 | 17.1 | 8°C | 70% | 1.5 |
| 62 | 唐山 | 华北 | **172** 🔴 | 172 | 85 | 19.5 | 5°C | 52% | 2.5 |
| 63 | 邯郸 | 华北 | **172** 🔴 | 172 | 80 | 21.6 | 20.3°C | 36.2% | 4 |
| 64 | 佛山 | 华南 | **174** 🔴 | 174 | 98 | 3.7 | 18°C | 59% | 0.5 |
| 65 | 宜昌 | 华中 | **174** 🔴 | 174 | 77 | 10.6 | 15.2°C | 80.1% | 1 |
| 66 | 西安 | 西北 | **175** 🔴 | 175 | 85 | 15.1 | 4°C | 48% | 2.5 |
| 67 | 天津 | 华北 | **177** 🔴 | 177 | 97 | 17.5 | 5°C | 52% | 2.5 |
| 68 | 郑州 | 华中 | **179** 🔴 | 179 | 95 | 18.7 | 5°C | 65% | 0.5 |
| 69 | 乌鲁木齐 | 西北 | **182** 🔴 | 182 | 101 | 5.7 | -18°C | 84% | 0.5 |
| 70 | 洛阳 | 华中 | **183** 🔴 | 183 | 104 | 25.6 | 9.1°C | 41.5% | 6.5 |
| 71 | 成都 | 西南 | **185** 🔴 | 185 | 94 | 8.2 | 8°C | 65% | 1.5 |
| 72 | 桂林 | 华南 | **190** 🔴 | 190 | 102 | 17.1 | 13°C | 58% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
