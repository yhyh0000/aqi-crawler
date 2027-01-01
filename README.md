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

## 📊 当前全国概览（更新时间：2027-01-02 05:14 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **92.6** |
| 优良率（AQI ≤ 100） | **58.3%** |
| 当前空气最优 | 🟢 **沈阳**（AQI 25） |
| 当前污染最重 | 🔴 **宜昌**（AQI 170） |
| 等级分布 | 🟢优 11 · 🟡良 31 · 🟠轻度 21 · 🔴中度 9 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 沈阳 | 东北 | **25** 🟢 | 25 | 15 | 19.9 | -13°C | 60% | 2.5 |
| 2 | 大连 | 东北 | **26** 🟢 | 13 | 26 | 25.6 | -4°C | 38% | 5.6 |
| 3 | 昆明 | 西南 | **30** 🟢 | 30 | 11 | 22 | 9°C | 81% | 4.6 |
| 4 | 台北 | 港澳台 | **34** 🟢 | 34 | 22 | 28.1 | 12°C | 81% | 1.5 |
| 5 | 南京 | 华东 | **38** 🟢 | 34 | 38 | 20.8 | -2°C | 58% | 1.5 |
| 6 | 保定 | 华北 | **39** 🟢 | 13 | 39 | 11 | -6°C | 45% | 0.5 |
| 7 | 合肥 | 华东 | **42** 🟢 | 38 | 42 | 7.4 | -1°C | 59% | 2.5 |
| 8 | 太原 | 华北 | **42** 🟢 | 42 | 30 | 26 | -9°C | 44% | 2.5 |
| 9 | 常州 | 华东 | **42** 🟢 | 42 | 25 | 13.5 | 12°C | 93% | 0.5 |
| 10 | 扬州 | 华东 | **42** 🟢 | 42 | 36 | 13.5 | -2°C | 58% | 1.5 |
| 11 | 北京 | 华北 | **50** 🟢 | 50 | 40 | 26 | -1°C | 36% | 3.6 |
| 12 | 拉萨 | 西南 | **53** 🟡 | 53 | 41 | 11.8 | 12°C | 10% | 6.6 |
| 13 | 石家庄 | 华北 | **53** 🟡 | 53 | 39 | 21.6 | -6°C | 45% | 0.5 |
| 14 | 烟台 | 华东 | **55** 🟡 | 55 | 49 | 22 | 15.6°C | 55% | 4 |
| 15 | 芜湖 | 华东 | **55** 🟡 | 55 | 40 | 14.7 | -2°C | 58% | 1.5 |
| 16 | 三亚 | 华南 | **57** 🟡 | 57 | 16 | 34.2 | 21°C | 68% | 1.5 |
| 17 | 宁波 | 华东 | **59** 🟡 | 59 | 33 | 17.9 | 0°C | 64% | 0.5 |
| 18 | 无锡 | 华东 | **59** 🟡 | 59 | 37 | 18.3 | 12°C | 93% | 0.5 |
| 19 | 杭州 | 华东 | **59** 🟡 | 59 | 26 | 10.6 | 0°C | 69% | 0.5 |
| 20 | 郑州 | 华中 | **61** 🟡 | 61 | 29 | 25.6 | 1°C | 19% | 5.6 |
| 21 | 洛阳 | 华中 | **63** 🟡 | 63 | 42 | 27.3 | 21.4°C | 25.6% | 4.3 |
| 22 | 苏州 | 华东 | **63** 🟡 | 63 | 35 | 19.1 | 0°C | 40% | 1.5 |
| 23 | 唐山 | 华北 | **65** 🟡 | 65 | 44 | 10.2 | -4.5°C | 52% | 1.5 |
| 24 | 邯郸 | 华北 | **65** 🟡 | 65 | 28 | 22.4 | 20.3°C | 36.2% | 4 |
| 25 | 上海 | 华东 | **68** 🟡 | 68 | 35 | 13.5 | 0°C | 40% | 1.5 |
| 26 | 天津 | 华北 | **70** 🟡 | 70 | 50 | 5.7 | -7°C | 52% | 0.5 |
| 27 | 济南 | 华东 | **70** 🟡 | 70 | 51 | 18.3 | 0°C | 43% | 7.7 |
| 28 | 金华 | 华东 | **72** 🟡 | 72 | 42 | 10.2 | 13.6°C | 96.2% | 2 |
| 29 | 嘉兴 | 华东 | **74** 🟡 | 74 | 40 | 16.7 | 0°C | 69% | 0.5 |
| 30 | 绍兴 | 华东 | **74** 🟡 | 74 | 40 | 9.8 | 0°C | 69% | 0.5 |
| 31 | 呼和浩特 | 华北 | **76** 🟡 | 76 | 42 | 9.8 | -15°C | 60% | 6.6 |
| 32 | 成都 | 西南 | **76** 🟡 | 76 | 30 | 24 | 5°C | 80% | 1.5 |
| 33 | 青岛 | 华东 | **76** 🟡 | 76 | 51 | 17.1 | -7°C | 52% | 2.5 |
| 34 | 延安 | 西北 | **82** 🟡 | 82 | 36 | 11.4 | 14.6°C | 30% | 4 |
| 35 | 贵阳 | 西南 | **89** 🟡 | 89 | 38 | 25.2 | 1°C | 93% | 1.5 |
| 36 | 徐州 | 华东 | **93** 🟡 | 93 | 59 | 7 | 11.1°C | 78.6% | 0.1 |
| 37 | 武汉 | 华中 | **93** 🟡 | 93 | 35 | 21.6 | 3°C | 64% | 0.5 |
| 38 | 长春 | 东北 | **93** 🟡 | 93 | 37 | 14.7 | -24°C | 69% | 0.5 |
| 39 | 绵阳 | 西南 | **95** 🟡 | 95 | 48 | 17.9 | 20°C | 44.1% | 3 |
| 40 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 41 | 潍坊 | 华东 | **97** 🟡 | 97 | 52 | 2.1 | 22.6°C | 25.1% | 2 |
| 42 | 福州 | 华东 | **97** 🟡 | 97 | 37 | 30.1 | 10°C | 57% | 3.6 |
| 43 | 兰州 | 西北 | **102** 🟠 | 102 | 52 | 17.1 | -15°C | 77% | 0.5 |
| 44 | 南通 | 华东 | **102** 🟠 | 102 | 54 | 19.1 | 0°C | 40% | 1.5 |
| 45 | 哈尔滨 | 东北 | **102** 🟠 | 102 | 45 | 19.5 | -26°C | 69% | 2.5 |
| 46 | 重庆 | 西南 | **102** 🟠 | 102 | 51 | 16.3 | 6°C | 100% | 1.5 |
| 47 | 东莞 | 华南 | **107** 🟠 | 107 | 48 | 35 | 14°C | 44% | 4.1 |
| 48 | 泉州 | 华东 | **107** 🟠 | 107 | 35 | 37 | 12°C | 62% | 4.6 |
| 49 | 厦门 | 华东 | **109** 🟠 | 109 | 52 | 32.9 | 12°C | 62% | 4.6 |
| 50 | 临沂 | 华东 | **114** 🟠 | 114 | 59 | 2.5 | 18.7°C | 39.9% | 1 |
| 51 | 佛山 | 华南 | **117** 🟠 | 117 | 47 | 35.4 | 13°C | 43% | 2 |
| 52 | 襄阳 | 华中 | **117** 🟠 | 117 | 58 | 15.5 | 14.6°C | 100% | 2 |
| 53 | 广州 | 华南 | **119** 🟠 | 119 | 52 | 35.8 | 13°C | 43% | 2 |
| 54 | 海口 | 华南 | **119** 🟠 | 119 | 50 | 34.6 | 19°C | 72% | 4.6 |
| 55 | 香港 | 港澳台 | **121** 🟠 | 121 | 51 | 22.5 | 15°C | 41% | 12 |
| 56 | 中山 | 华南 | **122** 🟠 | 122 | 51 | 34.2 | 14°C | 44% | 4.1 |
| 57 | 西安 | 西北 | **127** 🟠 | 127 | 47 | 15.5 | -5°C | 62% | 2.5 |
| 58 | 南宁 | 华南 | **139** 🟠 | 139 | 52 | 37.4 | 13°C | 47% | 2.5 |
| 59 | 岳阳 | 华中 | **142** 🟠 | 142 | 62 | 25.2 | 15.6°C | 89% | 1 |
| 60 | 喀什 | 西北 | **144** 🟠 | 144 | 59 | 8.6 | -10°C | 66% | 2.5 |
| 61 | 温州 | 华东 | **147** 🟠 | 147 | 59 | 11.8 | 17°C | 72% | 2.5 |
| 62 | 澳门 | 港澳台 | **149** 🟠 | 149 | 55 | 37.8 | 15°C | 62% | 9.2 |
| 63 | 珠海 | 华南 | **149** 🟠 | 149 | 55 | 37.8 | 15°C | 62% | 9.2 |
| 64 | 深圳 | 华南 | **153** 🔴 | 153 | 60 | 41.1 | 16.1°C | 63.5% | 3 |
| 65 | 惠州 | 华南 | **154** 🔴 | 154 | 64 | 33.8 | 14.6°C | 55.9% | 3 |
| 66 | 桂林 | 华南 | **155** 🔴 | 155 | 56 | 34.6 | 9°C | 53% | 1.5 |
| 67 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 68 | 长沙 | 华中 | **158** 🔴 | 158 | 76 | 21.2 | 3°C | 80% | 1.5 |
| 69 | 南昌 | 华东 | **162** 🔴 | 162 | 85 | 19.9 | 2°C | 100% | 3.6 |
| 70 | 赣州 | 华东 | **167** 🔴 | 167 | 66 | 32.5 | 18.6°C | 89.3% | 1 |
| 71 | 乌鲁木齐 | 西北 | **170** 🔴 | 170 | 98 | 1.7 | -19°C | 84% | 0.5 |
| 72 | 宜昌 | 华中 | **170** 🔴 | 170 | 72 | 10.6 | 15.2°C | 80.1% | 1 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
