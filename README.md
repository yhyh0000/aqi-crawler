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

## 📊 当前全国概览（更新时间：2026-12-29 17:22 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **111.0** |
| 优良率（AQI ≤ 100） | **45.8%** |
| 当前空气最优 | 🟢 **拉萨**（AQI 31） |
| 当前污染最重 | 🔴 **兰州**（AQI 186） |
| 等级分布 | 🟢优 5 · 🟡良 28 · 🟠轻度 21 · 🔴中度 18 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 拉萨 | 西南 | **31** 🟢 | 13 | 8 | 31.3 | 12°C | 10% | 6.6 |
| 2 | 台北 | 港澳台 | **34** 🟢 | 34 | 6 | 18.4 | 17.7°C | 89.2% | 5.5 |
| 3 | 昆明 | 西南 | **37** 🟢 | 30 | 24 | 36.6 | 19°C | 32% | 10.8 |
| 4 | 赣州 | 华东 | **37** 🟢 | 13 | 35 | 37.4 | 18.6°C | 89.3% | 1 |
| 5 | 三亚 | 华南 | **38** 🟢 | 25 | 6 | 37.8 | 27°C | 47% | 2.5 |
| 6 | 青岛 | 华东 | **57** 🟡 | 57 | 27 | 30.1 | 6°C | 22% | 1.5 |
| 7 | 哈尔滨 | 东北 | **61** 🟡 | 61 | 33 | 19.5 | -11°C | 56% | 1.5 |
| 8 | 惠州 | 华南 | **63** 🟡 | 63 | 30 | 37.8 | 18.5°C | 68.1% | 1 |
| 9 | 太原 | 华北 | **65** 🟡 | 65 | 41 | 24.4 | 4°C | 19% | 0.5 |
| 10 | 温州 | 华东 | **65** 🟡 | 65 | 39 | 29.7 | 17°C | 72% | 2.5 |
| 11 | 烟台 | 华东 | **65** 🟡 | 65 | 57 | 27.7 | 15.6°C | 55% | 4 |
| 12 | 长春 | 东北 | **65** 🟡 | 65 | 40 | 20.4 | -9°C | 52% | 1.5 |
| 13 | 泉州 | 华东 | **68** 🟡 | 68 | 31 | 25.2 | 17°C | 77% | 0.5 |
| 14 | 厦门 | 华东 | **70** 🟡 | 70 | 29 | 19.5 | 17°C | 77% | 0.5 |
| 15 | 延安 | 西北 | **72** 🟡 | 72 | 46 | 27.7 | 14.6°C | 30% | 4 |
| 16 | 潍坊 | 华东 | **72** 🟡 | 72 | 44 | 31.3 | 22.6°C | 25.1% | 2 |
| 17 | 唐山 | 华北 | **76** 🟡 | 76 | 45 | 24.8 | 5°C | 23% | 1 |
| 18 | 济南 | 华东 | **76** 🟡 | 76 | 42 | 25.6 | 0°C | 43% | 7.7 |
| 19 | 海口 | 华南 | **78** 🟡 | 78 | 43 | 70.1 | 21°C | 73% | 5.6 |
| 20 | 宁波 | 华东 | **80** 🟡 | 80 | 42 | 38.6 | 11°C | 37% | 1.5 |
| 21 | 福州 | 华东 | **80** 🟡 | 80 | 35 | 22 | 14°C | 71% | 4.6 |
| 22 | 北京 | 华北 | **85** 🟡 | 85 | 52 | 22.4 | 4°C | 23% | 3.6 |
| 23 | 大连 | 东北 | **85** 🟡 | 85 | 47 | 20.4 | 3°C | 29% | 0.5 |
| 24 | 桂林 | 华南 | **85** 🟡 | 85 | 54 | 39 | 18°C | 34% | 1.5 |
| 25 | 沈阳 | 东北 | **89** 🟡 | 89 | 46 | 18.7 | -4°C | 49% | 1.5 |
| 26 | 香港 | 港澳台 | **91** 🟡 | 91 | 52 | 6 | 18.8°C | 42% | 10 |
| 27 | 保定 | 华北 | **93** 🟡 | 93 | 60 | 18.3 | 7°C | 24% | 1.5 |
| 28 | 呼和浩特 | 华北 | **93** 🟡 | 93 | 64 | 22.8 | -7°C | 52% | 1.5 |
| 29 | 石家庄 | 华北 | **93** 🟡 | 93 | 60 | 26.4 | 7°C | 24% | 1.5 |
| 30 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 31 | 东莞 | 华南 | **97** 🟡 | 97 | 54 | 25.2 | 17.5°C | 51.5% | 5.1 |
| 32 | 嘉兴 | 华东 | **97** 🟡 | 97 | 49 | 27.3 | 10.5°C | 43% | 3 |
| 33 | 徐州 | 华东 | **99** 🟡 | 99 | 52 | 32.9 | 11.1°C | 78.6% | 0.1 |
| 34 | 天津 | 华北 | **102** 🟠 | 102 | 58 | 22.4 | 5°C | 23% | 0.5 |
| 35 | 西安 | 西北 | **102** 🟠 | 102 | 52 | 33.3 | 6°C | 28% | 4.6 |
| 36 | 金华 | 华东 | **104** 🟠 | 104 | 54 | 41.5 | 13.6°C | 96.2% | 2 |
| 37 | 南京 | 华东 | **112** 🟠 | 112 | 54 | 35 | 10°C | 37% | 3.6 |
| 38 | 杭州 | 华东 | **112** 🟠 | 112 | 57 | 39.4 | 10.5°C | 43% | 3 |
| 39 | 中山 | 华南 | **119** 🟠 | 119 | 56 | 24 | 17.5°C | 51.5% | 5.1 |
| 40 | 南昌 | 华东 | **119** 🟠 | 119 | 67 | 11.8 | 2°C | 100% | 3.6 |
| 41 | 广州 | 华南 | **122** 🟠 | 122 | 64 | 8.6 | 17°C | 42% | 0.5 |
| 42 | 合肥 | 华东 | **124** 🟠 | 124 | 60 | 28.5 | 11°C | 40% | 2.5 |
| 43 | 无锡 | 华东 | **132** 🟠 | 132 | 62 | 30.9 | 12°C | 93% | 0.5 |
| 44 | 贵阳 | 西南 | **132** 🟠 | 132 | 59 | 35 | 9°C | 57% | 1.5 |
| 45 | 洛阳 | 华中 | **139** 🟠 | 139 | 60 | 37.8 | 13.8°C | 22% | 4.6 |
| 46 | 襄阳 | 华中 | **139** 🟠 | 139 | 64 | 32.9 | 14.6°C | 100% | 2 |
| 47 | 常州 | 华东 | **142** 🟠 | 142 | 66 | 31.3 | 12°C | 93% | 0.5 |
| 48 | 深圳 | 华南 | **142** 🟠 | 142 | 74 | 82.5 | 20°C | 73% | 1 |
| 49 | 芜湖 | 华东 | **142** 🟠 | 142 | 57 | 32.9 | 10°C | 37% | 3.6 |
| 50 | 佛山 | 华南 | **144** 🟠 | 144 | 68 | 13.9 | 17°C | 42% | 0.5 |
| 51 | 岳阳 | 华中 | **144** 🟠 | 144 | 65 | 26.4 | 15.6°C | 89% | 1 |
| 52 | 南宁 | 华南 | **147** 🟠 | 147 | 55 | 43.1 | 17°C | 45% | 0.5 |
| 53 | 澳门 | 港澳台 | **149** 🟠 | 149 | 75 | 35.4 | 18°C | 65% | 5.1 |
| 54 | 珠海 | 华南 | **149** 🟠 | 149 | 75 | 35.4 | 18°C | 65% | 5.1 |
| 55 | 临沂 | 华东 | **151** 🔴 | 151 | 71 | 31.3 | 18.7°C | 39.9% | 1 |
| 56 | 扬州 | 华东 | **151** 🔴 | 151 | 75 | 36.2 | 10°C | 37% | 3.6 |
| 57 | 长沙 | 华中 | **151** 🔴 | 151 | 66 | 17.9 | 11°C | 62% | 1.5 |
| 58 | 武汉 | 华中 | **152** 🔴 | 152 | 55 | 19.5 | 11°C | 43% | 1.5 |
| 59 | 上海 | 华东 | **153** 🔴 | 153 | 65 | 29.7 | 10.5°C | 38% | 3 |
| 60 | 南通 | 华东 | **153** 🔴 | 153 | 65 | 41.9 | 10.5°C | 38% | 3 |
| 61 | 苏州 | 华东 | **154** 🔴 | 154 | 74 | 25.2 | 10.5°C | 38% | 3 |
| 62 | 绍兴 | 华东 | **155** 🔴 | 155 | 68 | 42.3 | 10.5°C | 43% | 3 |
| 63 | 乌鲁木齐 | 西北 | **156** 🔴 | 156 | 68 | 23.2 | -8°C | 52% | 1.5 |
| 64 | 邯郸 | 华北 | **156** 🔴 | 156 | 62 | 39 | 20.3°C | 36.2% | 4 |
| 65 | 郑州 | 华中 | **156** 🔴 | 156 | 74 | 20.8 | 8°C | 26% | 2.5 |
| 66 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 67 | 成都 | 西南 | **162** 🔴 | 162 | 74 | 40.3 | 13°C | 40% | 2.5 |
| 68 | 重庆 | 西南 | **164** 🔴 | 164 | 67 | 23.2 | 10°C | 61% | 0.5 |
| 69 | 宜昌 | 华中 | **168** 🔴 | 168 | 75 | 13 | 15.2°C | 80.1% | 1 |
| 70 | 喀什 | 西北 | **175** 🔴 | 175 | 88 | 27.7 | -5°C | 73% | 0.5 |
| 71 | 绵阳 | 西南 | **182** 🔴 | 182 | 101 | 22.4 | 20°C | 44.1% | 3 |
| 72 | 兰州 | 西北 | **186** 🔴 | 186 | 98 | 13.5 | -1°C | 50% | 1.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
