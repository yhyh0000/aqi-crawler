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

## 📊 当前全国概览（更新时间：2026-12-31 10:26 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **125.1** |
| 优良率（AQI ≤ 100） | **40.3%** |
| 当前空气最优 | 🟢 **呼和浩特**（AQI 25） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 291） |
| 等级分布 | 🟢优 7 · 🟡良 22 · 🟠轻度 8 · 🔴中度 34 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 呼和浩特 | 华北 | **25** 🟢 | 17 | 13 | 24.8 | -17°C | 49% | 7.7 |
| 2 | 大连 | 东北 | **25** 🟢 | 25 | 20 | 23.6 | -5°C | 41% | 6.6 |
| 3 | 沈阳 | 东北 | **25** 🟢 | 25 | 23 | 22.4 | -9°C | 37% | 5.6 |
| 4 | 北京 | 华北 | **29** 🟢 | 5 | 16 | 29.3 | -6°C | 22% | 9.7 |
| 5 | 天津 | 华北 | **30** 🟢 | 25 | 30 | 24.4 | -1°C | 26% | 11.3 |
| 6 | 昆明 | 西南 | **34** 🟢 | 34 | 27 | 23.6 | 13°C | 30% | 8.7 |
| 7 | 拉萨 | 西南 | **50** 🟢 | 50 | 32 | 12.6 | 12°C | 10% | 6.6 |
| 8 | 唐山 | 华北 | **54** 🟡 | 42 | 54 | 26.9 | 0°C | 28% | 10.8 |
| 9 | 西安 | 西北 | **55** 🟡 | 55 | 40 | 22.8 | 3°C | 37% | 4.6 |
| 10 | 三亚 | 华南 | **57** 🟡 | 57 | 24 | 13 | 23°C | 73% | 0.5 |
| 11 | 太原 | 华北 | **57** 🟡 | 57 | 26 | 20.4 | -4°C | 45% | 7.7 |
| 12 | 石家庄 | 华北 | **59** 🟡 | 57 | 59 | 26.9 | 1°C | 26% | 4.6 |
| 13 | 香港 | 港澳台 | **67** 🟡 | 67 | 36 | 6.5 | 20.5°C | 88% | 5 |
| 14 | 延安 | 西北 | **70** 🟡 | 70 | 36 | 32.9 | 14.6°C | 30% | 4 |
| 15 | 烟台 | 华东 | **70** 🟡 | 70 | 52 | 20.4 | 15.6°C | 55% | 4 |
| 16 | 贵阳 | 西南 | **80** 🟡 | 80 | 38 | 19.1 | 6°C | 75% | 4.6 |
| 17 | 台北 | 港澳台 | **82** 🟡 | 82 | 30 | 4.8 | 21.5°C | 72.5% | 2 |
| 18 | 惠州 | 华南 | **82** 🟡 | 82 | 40 | 3.7 | 20°C | 96.9% | 2 |
| 19 | 绵阳 | 西南 | **82** 🟡 | 82 | 61 | 26.9 | 20°C | 44.1% | 3 |
| 20 | 兰州 | 西北 | **89** 🟡 | 89 | 67 | 6.1 | -12°C | 72% | 1.5 |
| 21 | 海口 | 华南 | **89** 🟡 | 89 | 32 | 13 | 20°C | 93% | 1.5 |
| 22 | 温州 | 华东 | **89** 🟡 | 89 | 42 | 2.5 | 17°C | 72% | 2.5 |
| 23 | 长春 | 东北 | **89** 🟡 | 42 | 89 | 23.6 | -13°C | 46% | 5.6 |
| 24 | 哈尔滨 | 东北 | **93** 🟡 | 93 | 35 | 20.4 | -15°C | 65% | 6.6 |
| 25 | 福州 | 华东 | **95** 🟡 | 95 | 49 | 4.5 | 16°C | 87% | 1.5 |
| 26 | 襄阳 | 华中 | **95** 🟡 | 95 | 56 | 24.4 | 14.6°C | 100% | 2 |
| 27 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 28 | 厦门 | 华东 | **97** 🟡 | 97 | 47 | 11.4 | 19°C | 77% | 1.5 |
| 29 | 洛阳 | 华中 | **97** 🟡 | 97 | 66 | 22.8 | 10.5°C | 65.5% | 1.3 |
| 30 | 南昌 | 华东 | **102** 🟠 | 102 | 55 | 16.7 | 2°C | 100% | 3.6 |
| 31 | 深圳 | 华南 | **112** 🟠 | 112 | 55 | 33.3 | 21°C | 95.2% | 1.5 |
| 32 | 赣州 | 华东 | **114** 🟠 | 114 | 50 | 14.3 | 18.6°C | 89.3% | 1 |
| 33 | 杭州 | 华东 | **122** 🟠 | 122 | 54 | 1.7 | 10.5°C | 57% | 1.5 |
| 34 | 泉州 | 华东 | **132** 🟠 | 132 | 64 | 11.4 | 19°C | 77% | 1.5 |
| 35 | 桂林 | 华南 | **142** 🟠 | 142 | 34 | 15.1 | 12°C | 87% | 1.5 |
| 36 | 南宁 | 华南 | **144** 🟠 | 144 | 52 | 13 | 16°C | 87% | 1.5 |
| 37 | 东莞 | 华南 | **149** 🟠 | 149 | 65 | 1.7 | 19.5°C | 85% | 1.5 |
| 38 | 青岛 | 华东 | **151** 🔴 | 151 | 63 | 24.4 | 4°C | 64% | 4.6 |
| 39 | 保定 | 华北 | **153** 🔴 | 153 | 81 | 23.6 | 2°C | 31% | 3.6 |
| 40 | 重庆 | 西南 | **153** 🔴 | 153 | 70 | 4.5 | 8°C | 93% | 1.5 |
| 41 | 广州 | 华南 | **154** 🔴 | 154 | 80 | 0.9 | 18°C | 82% | 2.5 |
| 42 | 宁波 | 华东 | **157** 🔴 | 157 | 72 | 5.3 | 11°C | 62% | 1.5 |
| 43 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 44 | 喀什 | 西北 | **160** 🔴 | 160 | 69 | 19.5 | -8°C | 85% | 0.5 |
| 45 | 潍坊 | 华东 | **161** 🔴 | 161 | 75 | 9.4 | 22.6°C | 25.1% | 2 |
| 46 | 绍兴 | 华东 | **161** 🔴 | 161 | 72 | 0.5 | 10.5°C | 57% | 1.5 |
| 47 | 扬州 | 华东 | **163** 🔴 | 163 | 81 | 6.5 | 7°C | 75% | 2.5 |
| 48 | 邯郸 | 华北 | **165** 🔴 | 165 | 82 | 16.3 | 20.3°C | 36.2% | 4 |
| 49 | 中山 | 华南 | **166** 🔴 | 166 | 77 | 1.7 | 20°C | 82% | 1.5 |
| 50 | 佛山 | 华南 | **167** 🔴 | 167 | 79 | 2.1 | 18°C | 82% | 2.5 |
| 51 | 嘉兴 | 华东 | **167** 🔴 | 167 | 90 | 2.5 | 10.5°C | 57% | 1.5 |
| 52 | 上海 | 华东 | **168** 🔴 | 168 | 80 | 4.5 | 9°C | 78.5% | 4.1 |
| 53 | 常州 | 华东 | **168** 🔴 | 168 | 88 | 2.5 | 12°C | 93% | 0.5 |
| 54 | 金华 | 华东 | **168** 🔴 | 168 | 86 | 0.9 | 13.6°C | 96.2% | 2 |
| 55 | 临沂 | 华东 | **169** 🔴 | 169 | 75 | 16.7 | 18.7°C | 39.9% | 1 |
| 56 | 澳门 | 港澳台 | **169** 🔴 | 169 | 116 | 9 | 20°C | 93% | 1.5 |
| 57 | 珠海 | 华南 | **169** 🔴 | 169 | 116 | 9 | 20°C | 93% | 1.5 |
| 58 | 南京 | 华东 | **170** 🔴 | 170 | 76 | 13 | 7°C | 75% | 2.5 |
| 59 | 郑州 | 华中 | **171** 🔴 | 171 | 93 | 12.2 | 7°C | 39% | 3.6 |
| 60 | 无锡 | 华东 | **172** 🔴 | 172 | 87 | 2.9 | 12°C | 93% | 0.5 |
| 61 | 武汉 | 华中 | **172** 🔴 | 172 | 75 | 11 | 8°C | 65% | 1.5 |
| 62 | 苏州 | 华东 | **172** 🔴 | 172 | 109 | 2.1 | 9°C | 78.5% | 4.1 |
| 63 | 徐州 | 华东 | **173** 🔴 | 173 | 86 | 4.5 | 11.1°C | 78.6% | 0.1 |
| 64 | 长沙 | 华中 | **173** 🔴 | 173 | 93 | 9 | 10°C | 66% | 6.6 |
| 65 | 岳阳 | 华中 | **176** 🔴 | 176 | 84 | 14.7 | 15.6°C | 89% | 1 |
| 66 | 芜湖 | 华东 | **179** 🔴 | 179 | 103 | 3.3 | 7°C | 70% | 2.5 |
| 67 | 济南 | 华东 | **180** 🔴 | 180 | 98 | 3.7 | 0°C | 43% | 7.7 |
| 68 | 成都 | 西南 | **182** 🔴 | 182 | 90 | 4.1 | 10°C | 34% | 2.5 |
| 69 | 南通 | 华东 | **187** 🔴 | 187 | 92 | 0.5 | 9°C | 78.5% | 4.1 |
| 70 | 合肥 | 华东 | **189** 🔴 | 189 | 99 | 4.5 | 6°C | 75% | 5.6 |
| 71 | 宜昌 | 华中 | **193** 🔴 | 193 | 93 | 2.5 | 15.2°C | 80.1% | 1 |
| 72 | 乌鲁木齐 | 西北 | **291** 🟣 | 291 | 168 | 2.5 | -20°C | 84% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
