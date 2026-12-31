# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-230%20Days-teal.svg)](data/)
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

## 📊 当前全国概览（更新时间：2027-01-01 04:51 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **80.4** |
| 优良率（AQI ≤ 100） | **70.8%** |
| 当前空气最优 | 🟢 **北京**（AQI 18） |
| 当前污染最重 | 🔴 **南昌**（AQI 184） |
| 等级分布 | 🟢优 18 · 🟡良 33 · 🟠轻度 10 · 🔴中度 11 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 北京 | 华北 | **18** 🟢 | 17 | 13 | 17.9 | -12°C | 33% | 2.5 |
| 2 | 济南 | 华东 | **22** 🟢 | 13 | 19 | 22 | 0°C | 43% | 7.7 |
| 3 | 临沂 | 华东 | **24** 🟢 | 9 | 16 | 23.6 | 18.7°C | 39.9% | 1 |
| 4 | 天津 | 华北 | **24** 🟢 | 13 | 15 | 24.4 | -9°C | 26% | 3.6 |
| 5 | 潍坊 | 华东 | **25** 🟢 | 9 | 25 | 17.9 | 22.6°C | 25.1% | 2 |
| 6 | 保定 | 华北 | **26** 🟢 | 13 | 26 | 13.5 | -12°C | 51% | 0.5 |
| 7 | 大连 | 东北 | **26** 🟢 | 25 | 16 | 25.6 | -9°C | 48% | 3.6 |
| 8 | 烟台 | 华东 | **27** 🟢 | 5 | 18 | 26.9 | 15.6°C | 55% | 4 |
| 9 | 拉萨 | 西南 | **30** 🟢 | 30 | 29 | 26.4 | 12°C | 10% | 6.6 |
| 10 | 西安 | 西北 | **30** 🟢 | 13 | 30 | 27.3 | -2°C | 28% | 4.6 |
| 11 | 徐州 | 华东 | **31** 🟢 | 13 | 31 | 18.3 | 11.1°C | 78.6% | 0.1 |
| 12 | 沈阳 | 东北 | **33** 🟢 | 13 | 33 | 19.5 | -16°C | 50% | 1.5 |
| 13 | 太原 | 华北 | **38** 🟢 | 38 | 18 | 24.8 | -14°C | 46% | 0.5 |
| 14 | 延安 | 西北 | **38** 🟢 | 38 | 32 | 12.6 | 14.6°C | 30% | 4 |
| 15 | 石家庄 | 华北 | **38** 🟢 | 38 | 24 | 14.7 | -12°C | 51% | 0.5 |
| 16 | 邯郸 | 华北 | **41** 🟢 | 38 | 41 | 13.9 | 20.3°C | 36.2% | 4 |
| 17 | 东莞 | 华南 | **42** 🟢 | 42 | 16 | 24.8 | 17°C | 51% | 8.7 |
| 18 | 福州 | 华东 | **46** 🟢 | 46 | 18 | 20.8 | 15°C | 58% | 3.6 |
| 19 | 中山 | 华南 | **53** 🟡 | 53 | 31 | 20.8 | 17°C | 51% | 8.7 |
| 20 | 台北 | 港澳台 | **53** 🟡 | 53 | 16 | 22.4 | 19°C | 72% | 2.5 |
| 21 | 唐山 | 华北 | **53** 🟡 | 53 | 24 | 26.4 | -8°C | 22% | 8.7 |
| 22 | 三亚 | 华南 | **55** 🟡 | 55 | 18 | 30.9 | 22°C | 83% | 0.5 |
| 23 | 佛山 | 华南 | **55** 🟡 | 55 | 31 | 23.6 | 14°C | 50% | 7.7 |
| 24 | 南通 | 华东 | **55** 🟡 | 55 | 32 | 22.4 | 1°C | 59% | 5.6 |
| 25 | 哈尔滨 | 东北 | **55** 🟡 | 55 | 22 | 19.1 | -22°C | 76% | 3.6 |
| 26 | 香港 | 港澳台 | **55** 🟡 | 55 | 18 | 22.1 | 17.7°C | 52% | 16 |
| 27 | 郑州 | 华中 | **56** 🟡 | 55 | 56 | 22.4 | -5°C | 32% | 0.5 |
| 28 | 青岛 | 华东 | **56** 🟡 | 25 | 56 | 21.2 | -5°C | 53% | 9.7 |
| 29 | 厦门 | 华东 | **59** 🟡 | 59 | 23 | 15.1 | 17°C | 63% | 4.6 |
| 30 | 泉州 | 华东 | **59** 🟡 | 59 | 22 | 15.1 | 17°C | 63% | 4.6 |
| 31 | 南宁 | 华南 | **61** 🟡 | 61 | 24 | 25.2 | 15°C | 62% | 2.5 |
| 32 | 上海 | 华东 | **63** 🟡 | 63 | 20 | 23.6 | 1°C | 59% | 5.6 |
| 33 | 长春 | 东北 | **63** 🟡 | 63 | 44 | 15.5 | -21°C | 70% | 1.5 |
| 34 | 呼和浩特 | 华北 | **65** 🟡 | 65 | 22 | 12.2 | -22°C | 63% | 3.6 |
| 35 | 广州 | 华南 | **65** 🟡 | 65 | 24 | 25.2 | 14°C | 50% | 7.7 |
| 36 | 扬州 | 华东 | **68** 🟡 | 68 | 36 | 16.7 | 0°C | 69% | 1.5 |
| 37 | 深圳 | 华南 | **68** 🟡 | 68 | 33 | 28.5 | 21.1°C | 69.2% | 4 |
| 38 | 澳门 | 港澳台 | **68** 🟡 | 68 | 36 | 25.2 | 17°C | 67% | 11.3 |
| 39 | 珠海 | 华南 | **68** 🟡 | 68 | 36 | 25.2 | 17°C | 67% | 11.3 |
| 40 | 苏州 | 华东 | **68** 🟡 | 68 | 25 | 21.6 | 1°C | 59% | 5.6 |
| 41 | 嘉兴 | 华东 | **70** 🟡 | 70 | 30 | 20.4 | 3°C | 60% | 3.6 |
| 42 | 兰州 | 西北 | **74** 🟡 | 74 | 43 | 13.9 | -17°C | 84% | 0.5 |
| 43 | 惠州 | 华南 | **74** 🟡 | 74 | 39 | 23.6 | 15.9°C | 51.8% | 4 |
| 44 | 无锡 | 华东 | **74** 🟡 | 74 | 45 | 20.8 | 12°C | 93% | 0.5 |
| 45 | 洛阳 | 华中 | **74** 🟡 | 74 | 67 | 15.9 | 19.4°C | 39% | 2 |
| 46 | 南京 | 华东 | **78** 🟡 | 78 | 51 | 18.3 | 0°C | 69% | 1.5 |
| 47 | 常州 | 华东 | **78** 🟡 | 78 | 38 | 15.9 | 12°C | 93% | 0.5 |
| 48 | 宁波 | 华东 | **82** 🟡 | 82 | 40 | 26.4 | 4°C | 60% | 4.6 |
| 49 | 昆明 | 西南 | **85** 🟡 | 85 | 52 | 2.1 | 3°C | 86% | 2.5 |
| 50 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 51 | 芜湖 | 华东 | **99** 🟡 | 99 | 68 | 19.1 | 0°C | 69% | 1.5 |
| 52 | 赣州 | 华东 | **102** 🟠 | 102 | 53 | 17.5 | 18.6°C | 89.3% | 1 |
| 53 | 杭州 | 华东 | **104** 🟠 | 104 | 46 | 23.2 | 3°C | 60% | 3.6 |
| 54 | 贵阳 | 西南 | **109** 🟠 | 109 | 42 | 17.1 | 5°C | 86% | 3.6 |
| 55 | 绍兴 | 华东 | **122** 🟠 | 122 | 53 | 24 | 3°C | 60% | 3.6 |
| 56 | 合肥 | 华东 | **124** 🟠 | 124 | 53 | 14.3 | -1°C | 86% | 3.6 |
| 57 | 绵阳 | 西南 | **137** 🟠 | 137 | 65 | 13.9 | 20°C | 44.1% | 3 |
| 58 | 金华 | 华东 | **139** 🟠 | 139 | 59 | 21.2 | 13.6°C | 96.2% | 2 |
| 59 | 温州 | 华东 | **142** 🟠 | 142 | 60 | 24 | 17°C | 72% | 2.5 |
| 60 | 乌鲁木齐 | 西北 | **144** 🟠 | 144 | 93 | 1.3 | -19°C | 77% | 0.5 |
| 61 | 喀什 | 西北 | **149** 🟠 | 149 | 55 | 19.1 | -10°C | 78% | 3.6 |
| 62 | 重庆 | 西南 | **152** 🔴 | 152 | 63 | 15.1 | 8°C | 87% | 0.5 |
| 63 | 成都 | 西南 | **153** 🔴 | 153 | 66 | 0.5 | 5°C | 75% | 0.5 |
| 64 | 襄阳 | 华中 | **153** 🔴 | 153 | 70 | 20.8 | 14.6°C | 100% | 2 |
| 65 | 长沙 | 华中 | **153** 🔴 | 153 | 76 | 26.4 | 3°C | 69% | 0.5 |
| 66 | 海口 | 华南 | **154** 🔴 | 154 | 55 | 14.7 | 21°C | 88% | 2.5 |
| 67 | 桂林 | 华南 | **155** 🔴 | 155 | 56 | 30.1 | 8°C | 75% | 1.5 |
| 68 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 69 | 宜昌 | 华中 | **164** 🔴 | 164 | 75 | 8.6 | 15.2°C | 80.1% | 1 |
| 70 | 岳阳 | 华中 | **165** 🔴 | 165 | 76 | 28.5 | 15.6°C | 89% | 1 |
| 71 | 武汉 | 华中 | **167** 🔴 | 167 | 70 | 21.6 | 3°C | 55% | 2.5 |
| 72 | 南昌 | 华东 | **184** 🔴 | 184 | 99 | 29.3 | 2°C | 100% | 3.6 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
