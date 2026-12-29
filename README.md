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

## 📊 当前全国概览（更新时间：2026-12-30 01:50 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **131.8** |
| 优良率（AQI ≤ 100） | **23.6%** |
| 当前空气最优 | 🟢 **台北**（AQI 30） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 201） |
| 等级分布 | 🟢优 4 · 🟡良 13 · 🟠轻度 19 · 🔴中度 35 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 台北 | 港澳台 | **30** 🟢 | 13 | 2 | 29.6 | 17°C | 93% | 4.6 |
| 2 | 青岛 | 华东 | **36** 🟢 | 17 | 11 | 35.8 | -3°C | 79% | 1.5 |
| 3 | 沈阳 | 东北 | **42** 🟢 | 42 | 21 | 21.2 | -8°C | 57% | 3.6 |
| 4 | 拉萨 | 西南 | **46** 🟢 | 46 | 20 | 32.5 | 12°C | 10% | 6.6 |
| 5 | 福州 | 华东 | **55** 🟡 | 55 | 14 | 24.8 | 12°C | 100% | 2.5 |
| 6 | 昆明 | 西南 | **59** 🟡 | 59 | 26 | 27.7 | 12°C | 50% | 6.6 |
| 7 | 温州 | 华东 | **61** 🟡 | 61 | 36 | 19.9 | 17°C | 72% | 2.5 |
| 8 | 厦门 | 华东 | **68** 🟡 | 68 | 28 | 19.5 | 15°C | 82% | 2.5 |
| 9 | 香港 | 港澳台 | **73** 🟡 | 73 | 29 | 13.7 | 17.2°C | 69.5% | 4.5 |
| 10 | 泉州 | 华东 | **76** 🟡 | 76 | 20 | 23.6 | 15°C | 82% | 2.5 |
| 11 | 赣州 | 华东 | **78** 🟡 | 78 | 40 | 22 | 18.6°C | 89.3% | 1 |
| 12 | 三亚 | 华南 | **80** 🟡 | 80 | 25 | 27.3 | 22°C | 78% | 0.5 |
| 13 | 海口 | 华南 | **80** 🟡 | 80 | 30 | 39.8 | 19°C | 88% | 0.5 |
| 14 | 太原 | 华北 | **82** 🟡 | 82 | 53 | 6.1 | -6°C | 53% | 0.5 |
| 15 | 大连 | 东北 | **91** 🟡 | 91 | 46 | 27.3 | -4°C | 73% | 1.5 |
| 16 | 长春 | 东北 | **93** 🟡 | 93 | 34 | 17.5 | -10°C | 61% | 5.6 |
| 17 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 18 | 临沂 | 华东 | **102** 🟠 | 102 | 57 | 22.8 | 18.7°C | 39.9% | 1 |
| 19 | 贵阳 | 西南 | **109** 🟠 | 109 | 52 | 33.3 | 8°C | 61% | 4.6 |
| 20 | 唐山 | 华北 | **112** 🟠 | 112 | 60 | 2.5 | -5.5°C | 67% | 0.5 |
| 21 | 烟台 | 华东 | **112** 🟠 | 112 | 54 | 26.4 | 15.6°C | 55% | 4 |
| 22 | 南昌 | 华东 | **119** 🟠 | 119 | 69 | 0.5 | 2°C | 100% | 3.6 |
| 23 | 潍坊 | 华东 | **119** 🟠 | 119 | 57 | 12.2 | 22.6°C | 25.1% | 2 |
| 24 | 惠州 | 华南 | **127** 🟠 | 127 | 64 | 0.9 | 17°C | 74.3% | 1 |
| 25 | 桂林 | 华南 | **127** 🟠 | 127 | 53 | 21.2 | 10°C | 81% | 0.5 |
| 26 | 天津 | 华北 | **129** 🟠 | 129 | 66 | 10.6 | -5.5°C | 67% | 0.5 |
| 27 | 东莞 | 华南 | **132** 🟠 | 132 | 72 | 2.5 | 16°C | 67% | 0.5 |
| 28 | 中山 | 华南 | **137** 🟠 | 137 | 62 | 0.9 | 16°C | 67% | 0.5 |
| 29 | 北京 | 华北 | **137** 🟠 | 137 | 66 | 1.7 | -6.5°C | 62% | 0.5 |
| 30 | 徐州 | 华东 | **137** 🟠 | 137 | 57 | 17.9 | 11.1°C | 78.6% | 0.1 |
| 31 | 杭州 | 华东 | **137** 🟠 | 137 | 58 | 3.3 | 5°C | 93% | 1 |
| 32 | 石家庄 | 华北 | **137** 🟠 | 137 | 73 | 2.5 | -6°C | 73% | 0.5 |
| 33 | 绍兴 | 华东 | **137** 🟠 | 137 | 61 | 5.7 | 5°C | 93% | 1 |
| 34 | 呼和浩特 | 华北 | **142** 🟠 | 142 | 60 | 4.1 | -19°C | 84% | 1.5 |
| 35 | 南通 | 华东 | **144** 🟠 | 144 | 66 | 13 | 4°C | 83% | 1 |
| 36 | 上海 | 华东 | **149** 🟠 | 149 | 59 | 15.5 | 4°C | 83% | 1 |
| 37 | 保定 | 华北 | **151** 🔴 | 151 | 71 | 2.5 | -6°C | 73% | 0.5 |
| 38 | 兰州 | 西北 | **151** 🔴 | 151 | 61 | 26.9 | -10°C | 56% | 0.5 |
| 39 | 扬州 | 华东 | **151** 🔴 | 151 | 68 | 18.3 | 1°C | 93% | 1.5 |
| 40 | 宁波 | 华东 | **153** 🔴 | 153 | 77 | 1.3 | 6°C | 81% | 0.5 |
| 41 | 延安 | 西北 | **153** 🔴 | 153 | 79 | 1.7 | 14.6°C | 30% | 4 |
| 42 | 佛山 | 华南 | **154** 🔴 | 154 | 70 | 0.9 | 15°C | 67% | 0.5 |
| 43 | 广州 | 华南 | **154** 🔴 | 154 | 84 | 0.9 | 15°C | 67% | 1 |
| 44 | 澳门 | 港澳台 | **154** 🔴 | 154 | 80 | 6.5 | 16°C | 67% | 0.5 |
| 45 | 珠海 | 华南 | **154** 🔴 | 154 | 80 | 6.5 | 16°C | 67% | 0.5 |
| 46 | 武汉 | 华中 | **155** 🔴 | 155 | 64 | 1.7 | 8°C | 53% | 1.5 |
| 47 | 苏州 | 华东 | **156** 🔴 | 156 | 73 | 15.5 | 4°C | 83% | 1 |
| 48 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 49 | 金华 | 华东 | **157** 🔴 | 157 | 76 | 16.7 | 13.6°C | 96.2% | 2 |
| 50 | 哈尔滨 | 东北 | **158** 🔴 | 158 | 67 | 5.7 | -16°C | 71% | 0.5 |
| 51 | 合肥 | 华东 | **159** 🔴 | 159 | 71 | 3.7 | 4°C | 69% | 2.5 |
| 52 | 济南 | 华东 | **159** 🔴 | 159 | 70 | 5.7 | 0°C | 43% | 7.7 |
| 53 | 嘉兴 | 华东 | **160** 🔴 | 160 | 76 | 20.4 | 5°C | 93% | 1 |
| 54 | 无锡 | 华东 | **160** 🔴 | 160 | 74 | 11 | 12°C | 93% | 0.5 |
| 55 | 芜湖 | 华东 | **160** 🔴 | 160 | 82 | 11.4 | 1°C | 93% | 1.5 |
| 56 | 襄阳 | 华中 | **160** 🔴 | 160 | 78 | 16.3 | 14.6°C | 100% | 2 |
| 57 | 重庆 | 西南 | **160** 🔴 | 160 | 64 | 7 | 8°C | 81% | 3.6 |
| 58 | 西安 | 西北 | **161** 🔴 | 161 | 81 | 1.3 | -1°C | 59% | 1.5 |
| 59 | 常州 | 华东 | **162** 🔴 | 162 | 83 | 10.2 | 12°C | 93% | 0.5 |
| 60 | 长沙 | 华中 | **162** 🔴 | 162 | 76 | 7 | 8°C | 75% | 0.5 |
| 61 | 南京 | 华东 | **167** 🔴 | 167 | 82 | 17.1 | 1°C | 93% | 1.5 |
| 62 | 深圳 | 华南 | **170** 🔴 | 170 | 106 | 31.3 | 17.2°C | 92.8% | 2.2 |
| 63 | 成都 | 西南 | **171** 🔴 | 171 | 79 | 14.3 | 6°C | 75% | 1.5 |
| 64 | 南宁 | 华南 | **172** 🔴 | 172 | 77 | 16.7 | 14°C | 71% | 0.5 |
| 65 | 郑州 | 华中 | **173** 🔴 | 173 | 82 | 17.9 | 2°C | 64% | 1.5 |
| 66 | 岳阳 | 华中 | **174** 🔴 | 174 | 90 | 11 | 15.6°C | 89% | 1 |
| 67 | 邯郸 | 华北 | **178** 🔴 | 178 | 93 | 22.4 | 20.3°C | 36.2% | 4 |
| 68 | 洛阳 | 华中 | **179** 🔴 | 179 | 99 | 24.8 | 13.3°C | 28% | 1.8 |
| 69 | 绵阳 | 西南 | **181** 🔴 | 181 | 92 | 12.6 | 20°C | 44.1% | 3 |
| 70 | 喀什 | 西北 | **185** 🔴 | 185 | 95 | 2.5 | -7°C | 85% | 1.5 |
| 71 | 宜昌 | 华中 | **187** 🔴 | 187 | 85 | 2.1 | 15.2°C | 80.1% | 1 |
| 72 | 乌鲁木齐 | 西北 | **201** 🟣 | 201 | 111 | 2.5 | -18°C | 77% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
