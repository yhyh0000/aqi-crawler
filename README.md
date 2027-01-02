# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-231%20Days-teal.svg)](data/)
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

## 📊 当前全国概览（更新时间：2027-01-02 19:15 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **96.5** |
| 优良率（AQI ≤ 100） | **61.1%** |
| 当前空气最优 | 🟢 **太原**（AQI 32） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 209） |
| 等级分布 | 🟢优 6 · 🟡良 38 · 🟠轻度 17 · 🔴中度 10 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 太原 | 华北 | **32** 🟢 | 13 | 23 | 32.1 | 0°C | 28% | 5.6 |
| 2 | 拉萨 | 西南 | **36** 🟢 | 25 | 10 | 35.8 | 12°C | 10% | 6.6 |
| 3 | 扬州 | 华东 | **38** 🟢 | 38 | 38 | 25.2 | 4°C | 35% | 1.5 |
| 4 | 昆明 | 西南 | **38** 🟢 | 38 | 20 | 32.9 | 15°C | 33% | 9.7 |
| 5 | 石家庄 | 华北 | **40** 🟢 | 30 | 40 | 24.8 | 2°C | 27% | 1.5 |
| 6 | 烟台 | 华东 | **46** 🟢 | 46 | 36 | 26 | 15.6°C | 55% | 4 |
| 7 | 北京 | 华北 | **53** 🟡 | 53 | 45 | 25.2 | 2°C | 29% | 2.5 |
| 8 | 大连 | 东北 | **55** 🟡 | 55 | 36 | 20.4 | -6°C | 41% | 1.5 |
| 9 | 天津 | 华北 | **57** 🟡 | 57 | 32 | 27.7 | 3°C | 21% | 1.5 |
| 10 | 南京 | 华东 | **59** 🟡 | 59 | 42 | 27.7 | 4°C | 35% | 1.5 |
| 11 | 合肥 | 华东 | **59** 🟡 | 59 | 44 | 21.2 | 4°C | 35% | 1.5 |
| 12 | 哈尔滨 | 东北 | **59** 🟡 | 59 | 24 | 21.6 | -24°C | 63% | 0.5 |
| 13 | 襄阳 | 华中 | **59** 🟡 | 59 | 21 | 31.7 | 14.6°C | 100% | 2 |
| 14 | 西安 | 西北 | **59** 🟡 | 59 | 30 | 31.3 | 0°C | 34% | 1.5 |
| 15 | 青岛 | 华东 | **59** 🟡 | 59 | 51 | 24 | -1°C | 43% | 2.5 |
| 16 | 杭州 | 华东 | **61** 🟡 | 61 | 31 | 22 | 6°C | 33% | 3 |
| 17 | 郑州 | 华中 | **61** 🟡 | 61 | 40 | 30.5 | 5°C | 20% | 2.5 |
| 18 | 沈阳 | 东北 | **63** 🟡 | 63 | 34 | 17.9 | -14°C | 60% | 0.5 |
| 19 | 宁波 | 华东 | **65** 🟡 | 65 | 39 | 28.5 | 5°C | 32% | 0.5 |
| 20 | 保定 | 华北 | **68** 🟡 | 68 | 39 | 29.3 | 2°C | 27% | 1.5 |
| 21 | 唐山 | 华北 | **70** 🟡 | 70 | 51 | 22.8 | 3°C | 23% | 0.5 |
| 22 | 常州 | 华东 | **70** 🟡 | 70 | 52 | 27.3 | 12°C | 93% | 0.5 |
| 23 | 济南 | 华东 | **70** 🟡 | 70 | 42 | 24.8 | 0°C | 43% | 7.7 |
| 24 | 潍坊 | 华东 | **70** 🟡 | 70 | 51 | 17.1 | 22.6°C | 25.1% | 2 |
| 25 | 芜湖 | 华东 | **72** 🟡 | 72 | 51 | 26.4 | 4°C | 35% | 1.5 |
| 26 | 台北 | 港澳台 | **74** 🟡 | 74 | 34 | 26.4 | 13°C | 66% | 2.3 |
| 27 | 徐州 | 华东 | **76** 🟡 | 76 | 53 | 22.4 | 11.1°C | 78.6% | 0.1 |
| 28 | 无锡 | 华东 | **78** 🟡 | 78 | 52 | 28.5 | 12°C | 93% | 0.5 |
| 29 | 嘉兴 | 华东 | **80** 🟡 | 80 | 53 | 23.6 | 6°C | 33% | 3 |
| 30 | 成都 | 西南 | **80** 🟡 | 80 | 51 | 32.1 | 11°C | 34% | 1.5 |
| 31 | 绍兴 | 华东 | **80** 🟡 | 80 | 44 | 19.9 | 6°C | 33% | 3 |
| 32 | 三亚 | 华南 | **85** 🟡 | 85 | 29 | 36.2 | 25°C | 61% | 5.6 |
| 33 | 绵阳 | 西南 | **85** 🟡 | 85 | 48 | 27.3 | 20°C | 44.1% | 3 |
| 34 | 邯郸 | 华北 | **85** 🟡 | 85 | 33 | 26.4 | 20.3°C | 36.2% | 4 |
| 35 | 上海 | 华东 | **87** 🟡 | 87 | 50 | 20.4 | 5°C | 26.5% | 2.5 |
| 36 | 贵阳 | 西南 | **89** 🟡 | 89 | 36 | 20.4 | 4°C | 75% | 2.5 |
| 37 | 重庆 | 西南 | **89** 🟡 | 89 | 50 | 19.9 | 7°C | 81% | 1.5 |
| 38 | 呼和浩特 | 华北 | **95** 🟡 | 95 | 71 | 13 | -10°C | 61% | 1.5 |
| 39 | 洛阳 | 华中 | **95** 🟡 | 95 | 49 | 33.3 | 9.2°C | 90% | 4.6 |
| 40 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 41 | 厦门 | 华东 | **97** 🟡 | 97 | 51 | 45.1 | 14°C | 62% | 4.6 |
| 42 | 喀什 | 西北 | **99** 🟡 | 99 | 52 | 31.7 | -6°C | 62% | 1.5 |
| 43 | 武汉 | 华中 | **99** 🟡 | 99 | 41 | 33.3 | 9°C | 29% | 1.5 |
| 44 | 苏州 | 华东 | **99** 🟡 | 99 | 55 | 26.9 | 5°C | 26.5% | 2.5 |
| 45 | 临沂 | 华东 | **102** 🟠 | 102 | 60 | 20.4 | 18.7°C | 39.9% | 1 |
| 46 | 惠州 | 华南 | **104** 🟠 | 104 | 53 | 32.5 | 15°C | 57.6% | 1 |
| 47 | 泉州 | 华东 | **104** 🟠 | 104 | 48 | 39.8 | 14°C | 62% | 4.6 |
| 48 | 福州 | 华东 | **104** 🟠 | 104 | 52 | 32.5 | 10°C | 71% | 3.6 |
| 49 | 海口 | 华南 | **107** 🟠 | 107 | 50 | 51.3 | 18°C | 72% | 5.6 |
| 50 | 温州 | 华东 | **114** 🟠 | 114 | 60 | 30.1 | 17°C | 72% | 2.5 |
| 51 | 南宁 | 华南 | **117** 🟠 | 117 | 53 | 33.8 | 14°C | 47% | 2.5 |
| 52 | 南通 | 华东 | **117** 🟠 | 117 | 64 | 16.7 | 5°C | 26.5% | 2.5 |
| 53 | 宜昌 | 华中 | **124** 🟠 | 124 | 52 | 35.4 | 15.2°C | 80.1% | 1 |
| 54 | 长春 | 东北 | **124** 🟠 | 124 | 41 | 21.2 | -20°C | 58% | 2.5 |
| 55 | 金华 | 华东 | **134** 🟠 | 134 | 62 | 30.9 | 13.6°C | 96.2% | 2 |
| 56 | 东莞 | 华南 | **139** 🟠 | 139 | 58 | 26.9 | 15°C | 45.5% | 4.1 |
| 57 | 兰州 | 西北 | **139** 🟠 | 139 | 60 | 21.2 | -8°C | 67% | 0.5 |
| 58 | 岳阳 | 华中 | **147** 🟠 | 147 | 64 | 31.3 | 15.6°C | 89% | 1 |
| 59 | 延安 | 西北 | **147** 🟠 | 147 | 74 | 22.8 | 14.6°C | 30% | 4 |
| 60 | 香港 | 港澳台 | **148** 🟠 | 148 | 62 | 8.5 | 15.5°C | 44% | 15 |
| 61 | 长沙 | 华中 | **149** 🟠 | 149 | 66 | 24.8 | 7°C | 48% | 1.5 |
| 62 | 中山 | 华南 | **151** 🔴 | 151 | 61 | 31.7 | 15°C | 45.5% | 4.1 |
| 63 | 佛山 | 华南 | **151** 🔴 | 151 | 63 | 29.7 | 13°C | 47% | 3.6 |
| 64 | 深圳 | 华南 | **151** 🔴 | 151 | 64 | 39.8 | 17.2°C | 58% | 1 |
| 65 | 赣州 | 华东 | **151** 🔴 | 151 | 52 | 35.4 | 18.6°C | 89.3% | 1 |
| 66 | 广州 | 华南 | **152** 🔴 | 152 | 62 | 29.3 | 13°C | 47% | 3.6 |
| 67 | 澳门 | 港澳台 | **152** 🔴 | 152 | 63 | 28.9 | 15°C | 54% | 7.9 |
| 68 | 珠海 | 华南 | **152** 🔴 | 152 | 63 | 28.9 | 15°C | 54% | 7.9 |
| 69 | 桂林 | 华南 | **155** 🔴 | 155 | 56 | 33.3 | 10°C | 53% | 2.5 |
| 70 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 71 | 南昌 | 华东 | **160** 🔴 | 160 | 83 | 28.1 | 2°C | 100% | 3.6 |
| 72 | 乌鲁木齐 | 西北 | **209** 🟣 | 209 | 113 | 8.2 | -15°C | 71% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
