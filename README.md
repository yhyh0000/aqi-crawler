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

## 📊 当前全国概览（更新时间：2026-12-30 07:23 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **125.8** |
| 优良率（AQI ≤ 100） | **31.9%** |
| 当前空气最优 | 🟢 **拉萨**（AQI 26） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 236） |
| 等级分布 | 🟢优 2 · 🟡良 21 · 🟠轻度 13 · 🔴中度 35 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 拉萨 | 西南 | **26** 🟢 | 13 | 10 | 26 | 12°C | 10% | 6.6 |
| 2 | 青岛 | 华东 | **32** 🟢 | 9 | 13 | 31.7 | -5°C | 85% | 0.5 |
| 3 | 台北 | 港澳台 | **53** 🟡 | 53 | 16 | 3.2 | 17°C | 93% | 1 |
| 4 | 沈阳 | 东北 | **57** 🟡 | 57 | 29 | 24.4 | -4°C | 58% | 4.6 |
| 5 | 福州 | 华东 | **57** 🟡 | 57 | 17 | 17.1 | 12°C | 93% | 2.5 |
| 6 | 潍坊 | 华东 | **59** 🟡 | 59 | 22 | 19.5 | 22.6°C | 25.1% | 2 |
| 7 | 昆明 | 西南 | **61** 🟡 | 61 | 17 | 26.9 | 10°C | 61% | 5.6 |
| 8 | 烟台 | 华东 | **61** 🟡 | 61 | 25 | 29.7 | 15.6°C | 55% | 4 |
| 9 | 香港 | 港澳台 | **64** 🟡 | 64 | 24 | 23.3 | 18.8°C | 72% | 11 |
| 10 | 长春 | 东北 | **65** 🟡 | 65 | 25 | 18.3 | -8°C | 52% | 6.6 |
| 11 | 哈尔滨 | 东北 | **68** 🟡 | 68 | 38 | 15.9 | -10°C | 66% | 4.6 |
| 12 | 太原 | 华北 | **68** 🟡 | 68 | 40 | 9 | -4°C | 49% | 0.5 |
| 13 | 兰州 | 西北 | **76** 🟡 | 76 | 50 | 21.2 | -15°C | 77% | 1.5 |
| 14 | 温州 | 华东 | **76** 🟡 | 76 | 43 | 13.5 | 17°C | 72% | 2.5 |
| 15 | 赣州 | 华东 | **76** 🟡 | 76 | 32 | 17.9 | 18.6°C | 89.3% | 1 |
| 16 | 泉州 | 华东 | **78** 🟡 | 78 | 23 | 10.2 | 15°C | 82% | 1.5 |
| 17 | 三亚 | 华南 | **80** 🟡 | 80 | 32 | 21.2 | 20°C | 82% | 0.5 |
| 18 | 厦门 | 华东 | **80** 🟡 | 80 | 36 | 1.7 | 15°C | 82% | 1.5 |
| 19 | 临沂 | 华东 | **89** 🟡 | 89 | 51 | 25.2 | 18.7°C | 39.9% | 1 |
| 20 | 海口 | 华南 | **91** 🟡 | 91 | 39 | 20.4 | 18°C | 93% | 0.5 |
| 21 | 石家庄 | 华北 | **95** 🟡 | 95 | 62 | 9.4 | -5°C | 79% | 0.5 |
| 22 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 23 | 大连 | 东北 | **97** 🟡 | 97 | 50 | 25.2 | 2°C | 64% | 1.5 |
| 24 | 延安 | 西北 | **104** 🟠 | 104 | 44 | 3.7 | 14.6°C | 30% | 4 |
| 25 | 南通 | 华东 | **109** 🟠 | 109 | 48 | 18.3 | 5°C | 80.5% | 2 |
| 26 | 徐州 | 华东 | **109** 🟠 | 109 | 52 | 18.3 | 11.1°C | 78.6% | 0.1 |
| 27 | 南昌 | 华东 | **112** 🟠 | 112 | 61 | 2.5 | 2°C | 100% | 3.6 |
| 28 | 北京 | 华北 | **114** 🟠 | 114 | 60 | 0.9 | -7°C | 79% | 1.5 |
| 29 | 桂林 | 华南 | **114** 🟠 | 114 | 46 | 21.2 | 10°C | 81% | 0.5 |
| 30 | 上海 | 华东 | **124** 🟠 | 124 | 53 | 14.3 | 8.5°C | 68% | 1.5 |
| 31 | 贵阳 | 西南 | **124** 🟠 | 124 | 57 | 33.8 | 7°C | 81% | 4.6 |
| 32 | 呼和浩特 | 华北 | **127** 🟠 | 127 | 58 | 0.9 | -13°C | 84% | 1.5 |
| 33 | 中山 | 华南 | **134** 🟠 | 134 | 61 | 2.1 | 16°C | 67% | 1.5 |
| 34 | 惠州 | 华南 | **137** 🟠 | 137 | 66 | 0.9 | 17.7°C | 81.5% | 3 |
| 35 | 东莞 | 华南 | **142** 🟠 | 142 | 69 | 1.7 | 16°C | 67% | 1.5 |
| 36 | 金华 | 华东 | **144** 🟠 | 144 | 63 | 13.9 | 13.6°C | 96.2% | 2 |
| 37 | 杭州 | 华东 | **151** 🔴 | 151 | 67 | 1.3 | 6°C | 90% | 0.2 |
| 38 | 绍兴 | 华东 | **151** 🔴 | 151 | 62 | 0.5 | 6°C | 90% | 0.2 |
| 39 | 广州 | 华南 | **152** 🔴 | 152 | 71 | 0.9 | 14°C | 76% | 0.5 |
| 40 | 宁波 | 华东 | **153** 🔴 | 153 | 73 | 0.9 | 7°C | 75% | 0.5 |
| 41 | 扬州 | 华东 | **154** 🔴 | 154 | 70 | 13.5 | 1°C | 93% | 0.5 |
| 42 | 苏州 | 华东 | **154** 🔴 | 154 | 70 | 6.1 | 5°C | 80.5% | 2 |
| 43 | 重庆 | 西南 | **154** 🔴 | 154 | 62 | 6.5 | 8°C | 75% | 1.5 |
| 44 | 唐山 | 华北 | **155** 🔴 | 155 | 79 | 0.9 | -5°C | 73% | 1.5 |
| 45 | 深圳 | 华南 | **155** 🔴 | 155 | 78 | 26 | 18.3°C | 87% | 3 |
| 46 | 襄阳 | 华中 | **155** 🔴 | 155 | 79 | 14.3 | 14.6°C | 100% | 2 |
| 47 | 保定 | 华北 | **156** 🔴 | 156 | 84 | 2.9 | -5°C | 79% | 0.5 |
| 48 | 济南 | 华东 | **156** 🔴 | 156 | 67 | 2.1 | 0°C | 43% | 7.7 |
| 49 | 佛山 | 华南 | **157** 🔴 | 157 | 75 | 0.9 | 14°C | 76% | 1.5 |
| 50 | 嘉兴 | 华东 | **157** 🔴 | 157 | 71 | 9 | 6°C | 90% | 0.2 |
| 51 | 无锡 | 华东 | **157** 🔴 | 157 | 69 | 10.6 | 12°C | 93% | 0.5 |
| 52 | 武汉 | 华中 | **157** 🔴 | 157 | 65 | 1.7 | 7°C | 65% | 1.5 |
| 53 | 澳门 | 港澳台 | **157** 🔴 | 157 | 85 | 2.5 | 16°C | 74.5% | 2 |
| 54 | 珠海 | 华南 | **157** 🔴 | 157 | 85 | 2.5 | 16°C | 74.5% | 2 |
| 55 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 56 | 喀什 | 西北 | **158** 🔴 | 158 | 70 | 16.7 | -8°C | 92% | 0.5 |
| 57 | 天津 | 华北 | **158** 🔴 | 158 | 76 | 8.2 | -5°C | 73% | 0.2 |
| 58 | 合肥 | 华东 | **159** 🔴 | 159 | 68 | 5.3 | 4°C | 75% | 1.5 |
| 59 | 常州 | 华东 | **159** 🔴 | 159 | 78 | 10.6 | 12°C | 93% | 0.5 |
| 60 | 西安 | 西北 | **159** 🔴 | 159 | 68 | 6.1 | 1°C | 55% | 0.5 |
| 61 | 南京 | 华东 | **163** 🔴 | 163 | 70 | 21.2 | 1°C | 93% | 0.5 |
| 62 | 岳阳 | 华中 | **163** 🔴 | 163 | 74 | 8.2 | 15.6°C | 89% | 1 |
| 63 | 长沙 | 华中 | **163** 🔴 | 163 | 78 | 9 | 8°C | 81% | 0.5 |
| 64 | 芜湖 | 华东 | **167** 🔴 | 167 | 80 | 13.9 | 1°C | 100% | 3.6 |
| 65 | 成都 | 西南 | **172** 🔴 | 172 | 83 | 5.7 | 7°C | 70% | 0.5 |
| 66 | 南宁 | 华南 | **174** 🔴 | 174 | 81 | 13.5 | 14°C | 62% | 1.5 |
| 67 | 郑州 | 华中 | **174** 🔴 | 174 | 84 | 22.8 | 2°C | 69% | 1.5 |
| 68 | 洛阳 | 华中 | **175** 🔴 | 175 | 94 | 22 | 16.6°C | 25.3% | 3 |
| 69 | 宜昌 | 华中 | **177** 🔴 | 177 | 76 | 2.1 | 15.2°C | 80.1% | 1 |
| 70 | 绵阳 | 西南 | **178** 🔴 | 178 | 87 | 11.4 | 20°C | 44.1% | 3 |
| 71 | 邯郸 | 华北 | **183** 🔴 | 183 | 93 | 17.9 | 20.3°C | 36.2% | 4 |
| 72 | 乌鲁木齐 | 西北 | **236** 🟣 | 236 | 167 | 1.3 | -22°C | 76% | 1.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
