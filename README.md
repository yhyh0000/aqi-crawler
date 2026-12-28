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

## 📊 当前全国概览（更新时间：2026-12-29 00:13 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **120.1** |
| 优良率（AQI ≤ 100） | **34.7%** |
| 当前空气最优 | 🟢 **成都**（AQI 5） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 254） |
| 等级分布 | 🟢优 3 · 🟡良 22 · 🟠轻度 26 · 🔴中度 20 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 成都 | 西南 | **5** 🟢 | 152 | 64 | 4.5 | 7°C | 65% | 0.5 |
| 2 | 台北 | 港澳台 | **21** 🟢 | 21 | 8 | 20.8 | 18°C | 72% | 4.3 |
| 3 | 太原 | 华北 | **34** 🟢 | 34 | 29 | 26 | -4°C | 38% | 0.5 |
| 4 | 大连 | 东北 | **55** 🟡 | 55 | 28 | 23.6 | -7°C | 73% | 0.2 |
| 5 | 昆明 | 西南 | **61** 🟡 | 61 | 16 | 24 | 13°C | 54% | 9.7 |
| 6 | 福州 | 华东 | **61** 🟡 | 61 | 29 | 24 | 13°C | 66% | 3.6 |
| 7 | 泉州 | 华东 | **68** 🟡 | 68 | 33 | 29.7 | 13°C | 76% | 0.5 |
| 8 | 厦门 | 华东 | **72** 🟡 | 72 | 44 | 28.1 | 13°C | 76% | 0.5 |
| 9 | 三亚 | 华南 | **74** 🟡 | 74 | 33 | 35.4 | 19°C | 72% | 1.5 |
| 10 | 拉萨 | 西南 | **76** 🟡 | 76 | 63 | 5.7 | 12°C | 10% | 6.6 |
| 11 | 海口 | 华南 | **76** 🟡 | 76 | 38 | 50.6 | 16°C | 87% | 0.5 |
| 12 | 烟台 | 华东 | **76** 🟡 | 76 | 38 | 17.5 | 15.6°C | 55% | 4 |
| 13 | 唐山 | 华北 | **85** 🟡 | 85 | 52 | 7.8 | -1°C | 47% | 1.5 |
| 14 | 北京 | 华北 | **91** 🟡 | 91 | 54 | 8.6 | -6°C | 59.5% | 0.5 |
| 15 | 金华 | 华东 | **93** 🟡 | 93 | 53 | 5.7 | 13.6°C | 96.2% | 2 |
| 16 | 长春 | 东北 | **93** 🟡 | 93 | 39 | 15.9 | -11°C | 66% | 4.6 |
| 17 | 温州 | 华东 | **95** 🟡 | 95 | 57 | 19.1 | 17°C | 72% | 2.5 |
| 18 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 19 | 香港 | 港澳台 | **96** 🟡 | 96 | 43 | 7.7 | 14.4°C | 58% | 1.5 |
| 20 | 嘉兴 | 华东 | **97** 🟡 | 97 | 56 | 11.8 | 2.5°C | 71.5% | 0.2 |
| 21 | 绍兴 | 华东 | **97** 🟡 | 97 | 52 | 7 | 2.5°C | 71.5% | 0.2 |
| 22 | 保定 | 华北 | **99** 🟡 | 99 | 72 | 2.5 | -6°C | 62% | 0.5 |
| 23 | 惠州 | 华南 | **99** 🟡 | 99 | 55 | 13 | 13.8°C | 65.7% | 1 |
| 24 | 杭州 | 华东 | **99** 🟡 | 99 | 53 | 1.7 | 2.5°C | 71.5% | 0.2 |
| 25 | 青岛 | 华东 | **99** 🟡 | 99 | 53 | 15.9 | -3°C | 58% | 0.5 |
| 26 | 东莞 | 华南 | **104** 🟠 | 104 | 61 | 7.8 | 12.5°C | 43% | 2 |
| 27 | 宁波 | 华东 | **104** 🟠 | 104 | 60 | 1.3 | 2°C | 69% | 0.5 |
| 28 | 赣州 | 华东 | **107** 🟠 | 107 | 59 | 5.7 | 18.6°C | 89.3% | 1 |
| 29 | 天津 | 华北 | **109** 🟠 | 109 | 96 | 1.7 | -1°C | 47% | 1.5 |
| 30 | 贵阳 | 西南 | **109** 🟠 | 109 | 56 | 25.6 | 6°C | 70% | 1.5 |
| 31 | 无锡 | 华东 | **112** 🟠 | 112 | 58 | 15.9 | 12°C | 93% | 0.5 |
| 32 | 深圳 | 华南 | **112** 🟠 | 112 | 63 | 24.8 | 15.4°C | 90.3% | 2 |
| 33 | 上海 | 华东 | **114** 🟠 | 114 | 58 | 15.9 | 3°C | 64.5% | 0.5 |
| 34 | 石家庄 | 华北 | **119** 🟠 | 119 | 71 | 15.9 | -6°C | 62% | 0.5 |
| 35 | 南京 | 华东 | **122** 🟠 | 122 | 60 | 3.3 | 0°C | 92% | 0.5 |
| 36 | 长沙 | 华中 | **122** 🟠 | 122 | 54 | 4.9 | 8°C | 70% | 0.5 |
| 37 | 中山 | 华南 | **124** 🟠 | 124 | 51 | 3.7 | 12.5°C | 43% | 2 |
| 38 | 南昌 | 华东 | **127** 🟠 | 127 | 68 | 7.4 | 2°C | 100% | 3.6 |
| 39 | 常州 | 华东 | **127** 🟠 | 127 | 65 | 9.4 | 12°C | 93% | 0.5 |
| 40 | 武汉 | 华中 | **127** 🟠 | 127 | 57 | 2.9 | 6°C | 65% | 1.5 |
| 41 | 扬州 | 华东 | **129** 🟠 | 129 | 69 | 0.9 | 0°C | 92% | 0.5 |
| 42 | 芜湖 | 华东 | **132** 🟠 | 132 | 71 | 17.5 | 0°C | 92% | 0.5 |
| 43 | 重庆 | 西南 | **132** 🟠 | 132 | 58 | 7 | 7°C | 75% | 0.5 |
| 44 | 郑州 | 华中 | **134** 🟠 | 134 | 59 | 9.4 | 0°C | 50% | 0.5 |
| 45 | 广州 | 华南 | **137** 🟠 | 137 | 65 | 4.9 | 10.5°C | 64% | 1.5 |
| 46 | 澳门 | 港澳台 | **137** 🟠 | 137 | 68 | 15.9 | 15°C | 58% | 4.1 |
| 47 | 珠海 | 华南 | **137** 🟠 | 137 | 68 | 15.9 | 15°C | 58% | 4.1 |
| 48 | 南宁 | 华南 | **139** 🟠 | 139 | 54 | 36.2 | 8°C | 75% | 0.5 |
| 49 | 苏州 | 华东 | **139** 🟠 | 139 | 69 | 6.5 | 3°C | 64.5% | 0.5 |
| 50 | 岳阳 | 华中 | **142** 🟠 | 142 | 60 | 27.3 | 15.6°C | 89% | 1 |
| 51 | 沈阳 | 东北 | **142** 🟠 | 142 | 66 | 1.7 | -15°C | 84% | 0.5 |
| 52 | 合肥 | 华东 | **151** 🔴 | 151 | 64 | 0.5 | 4°C | 64% | 0.5 |
| 53 | 邯郸 | 华北 | **152** 🔴 | 152 | 69 | 2.9 | 20.3°C | 36.2% | 4 |
| 54 | 佛山 | 华南 | **153** 🔴 | 153 | 69 | 0.9 | 10.5°C | 64% | 1.5 |
| 55 | 济南 | 华东 | **154** 🔴 | 154 | 73 | 8.6 | 0°C | 43% | 7.7 |
| 56 | 南通 | 华东 | **155** 🔴 | 155 | 70 | 0.9 | 3°C | 64.5% | 0.5 |
| 57 | 桂林 | 华南 | **156** 🔴 | 156 | 67 | 5.7 | 5°C | 93% | 0.5 |
| 58 | 喀什 | 西北 | **157** 🔴 | 157 | 64 | 24 | -7°C | 85% | 0.5 |
| 59 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 60 | 哈尔滨 | 东北 | **158** 🔴 | 158 | 64 | 4.9 | -14°C | 71% | 2.5 |
| 61 | 潍坊 | 华东 | **158** 🔴 | 158 | 78 | 1.7 | 22.6°C | 25.1% | 2 |
| 62 | 延安 | 西北 | **159** 🔴 | 159 | 75 | 1.3 | 14.6°C | 30% | 4 |
| 63 | 呼和浩特 | 华北 | **161** 🔴 | 161 | 80 | 11 | -21°C | 83% | 2.5 |
| 64 | 临沂 | 华东 | **164** 🔴 | 164 | 84 | 4.9 | 18.7°C | 39.9% | 1 |
| 65 | 徐州 | 华东 | **167** 🔴 | 167 | 79 | 7 | 11.1°C | 78.6% | 0.1 |
| 66 | 洛阳 | 华中 | **168** 🔴 | 168 | 89 | 7 | 11.3°C | 19.5% | 3 |
| 67 | 绵阳 | 西南 | **169** 🔴 | 169 | 93 | 5.3 | 20°C | 44.1% | 3 |
| 68 | 襄阳 | 华中 | **169** 🔴 | 169 | 87 | 5.3 | 14.6°C | 100% | 2 |
| 69 | 兰州 | 西北 | **171** 🔴 | 171 | 81 | 0.5 | -14°C | 71% | 2.5 |
| 70 | 西安 | 西北 | **171** 🔴 | 171 | 85 | 2.9 | -4°C | 85% | 0.5 |
| 71 | 宜昌 | 华中 | **188** 🔴 | 188 | 96 | 9.8 | 15.2°C | 80.1% | 1 |
| 72 | 乌鲁木齐 | 西北 | **254** 🟣 | 254 | 162 | 1.3 | -22°C | 76% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
