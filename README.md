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

## 📊 当前全国概览（更新时间：2027-01-01 10:34 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **80.5** |
| 优良率（AQI ≤ 100） | **70.8%** |
| 当前空气最优 | 🟢 **常州**（AQI 21） |
| 当前污染最重 | 🔴 **南昌**（AQI 180） |
| 等级分布 | 🟢优 23 · 🟡良 28 · 🟠轻度 12 · 🔴中度 9 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 常州 | 华东 | **21** 🟢 | 13 | 14 | 21.2 | 12°C | 93% | 0.5 |
| 2 | 临沂 | 华东 | **22** 🟢 | 21 | 22 | 22 | 18.7°C | 39.9% | 1 |
| 3 | 扬州 | 华东 | **25** 🟢 | 5 | 13 | 24.8 | 1°C | 34% | 2.5 |
| 4 | 西安 | 西北 | **26** 🟢 | 13 | 26 | 25.2 | -2°C | 25% | 4.6 |
| 5 | 烟台 | 华东 | **28** 🟢 | 21 | 19 | 27.7 | 15.6°C | 55% | 4 |
| 6 | 保定 | 华北 | **30** 🟢 | 25 | 30 | 17.1 | -7°C | 44% | 1.5 |
| 7 | 太原 | 华北 | **30** 🟢 | 13 | 23 | 29.7 | -9°C | 34% | 3.6 |
| 8 | 拉萨 | 西南 | **30** 🟢 | 30 | 14 | 28.5 | 12°C | 10% | 6.6 |
| 9 | 合肥 | 华东 | **31** 🟢 | 13 | 31 | 19.1 | -1°C | 36% | 4.6 |
| 10 | 济南 | 华东 | **31** 🟢 | 21 | 31 | 15.1 | 0°C | 43% | 7.7 |
| 11 | 青岛 | 华东 | **34** 🟢 | 34 | 29 | 24.4 | -5°C | 45% | 4.6 |
| 12 | 徐州 | 华东 | **36** 🟢 | 25 | 36 | 15.1 | 11.1°C | 78.6% | 0.1 |
| 13 | 北京 | 华北 | **38** 🟢 | 38 | 25 | 19.5 | -5°C | 25% | 2.5 |
| 14 | 南通 | 华东 | **40** 🟢 | 25 | 40 | 20.8 | 1°C | 34% | 8.7 |
| 15 | 呼和浩特 | 华北 | **42** 🟢 | 42 | 18 | 15.9 | -20°C | 58% | 4.6 |
| 16 | 唐山 | 华北 | **42** 🟢 | 42 | 24 | 22.4 | -8°C | 27% | 4.6 |
| 17 | 大连 | 东北 | **42** 🟢 | 42 | 26 | 22 | -6°C | 45% | 2.5 |
| 18 | 石家庄 | 华北 | **44** 🟢 | 9 | 44 | 20.8 | -3°C | 27% | 3.6 |
| 19 | 邯郸 | 华北 | **44** 🟢 | 13 | 44 | 12.2 | 20.3°C | 36.2% | 4 |
| 20 | 三亚 | 华南 | **46** 🟢 | 46 | 20 | 30.9 | 27°C | 50% | 5.6 |
| 21 | 潍坊 | 华东 | **46** 🟢 | 46 | 27 | 17.1 | 22.6°C | 25.1% | 2 |
| 22 | 南京 | 华东 | **47** 🟢 | 38 | 47 | 17.9 | 1°C | 34% | 2.5 |
| 23 | 上海 | 华东 | **50** 🟢 | 50 | 22 | 21.2 | 1°C | 37% | 7.7 |
| 24 | 厦门 | 华东 | **53** 🟡 | 53 | 20 | 23.6 | 17°C | 55% | 7.7 |
| 25 | 苏州 | 华东 | **53** 🟡 | 53 | 28 | 22 | 1°C | 34% | 8.7 |
| 26 | 郑州 | 华中 | **54** 🟡 | 53 | 54 | 17.1 | -1°C | 31% | 3.6 |
| 27 | 嘉兴 | 华东 | **57** 🟡 | 57 | 27 | 19.5 | 2.5°C | 53% | 4.6 |
| 28 | 香港 | 港澳台 | **58** 🟡 | 58 | 25 | 9.8 | 15.5°C | 41% | 17 |
| 29 | 中山 | 华南 | **59** 🟡 | 59 | 27 | 26.9 | 15°C | 44% | 7.2 |
| 30 | 天津 | 华北 | **59** 🟡 | 59 | 39 | 15.5 | -8°C | 27% | 4.6 |
| 31 | 宁波 | 华东 | **59** 🟡 | 59 | 27 | 21.6 | 2°C | 51% | 4.6 |
| 32 | 芜湖 | 华东 | **59** 🟡 | 59 | 47 | 21.6 | 1°C | 34% | 2.5 |
| 33 | 哈尔滨 | 东北 | **61** 🟡 | 61 | 22 | 22 | -19°C | 64% | 3.6 |
| 34 | 澳门 | 港澳台 | **65** 🟡 | 65 | 33 | 26.9 | 16°C | 59% | 11 |
| 35 | 珠海 | 华南 | **65** 🟡 | 65 | 33 | 26.9 | 16°C | 59% | 11 |
| 36 | 洛阳 | 华中 | **66** 🟡 | 57 | 66 | 19.9 | 10.5°C | 66% | 1.6 |
| 37 | 东莞 | 华南 | **70** 🟡 | 70 | 30 | 26.4 | 15°C | 44% | 7.2 |
| 38 | 沈阳 | 东北 | **70** 🟡 | 70 | 55 | 16.7 | -14°C | 50% | 3.6 |
| 39 | 福州 | 华东 | **72** 🟡 | 72 | 47 | 18.7 | 12°C | 58% | 9.7 |
| 40 | 无锡 | 华东 | **76** 🟡 | 76 | 56 | 19.9 | 12°C | 93% | 0.5 |
| 41 | 长春 | 东北 | **78** 🟡 | 78 | 25 | 19.1 | -17°C | 54% | 3.6 |
| 42 | 佛山 | 华南 | **80** 🟡 | 80 | 40 | 23.6 | 14°C | 50% | 7.2 |
| 43 | 泉州 | 华东 | **85** 🟡 | 85 | 48 | 27.3 | 17°C | 55% | 7.7 |
| 44 | 绍兴 | 华东 | **85** 🟡 | 85 | 40 | 19.5 | 2.5°C | 53% | 4.6 |
| 45 | 台北 | 港澳台 | **89** 🟡 | 89 | 40 | 21.6 | 13°C | 68.5% | 4.6 |
| 46 | 杭州 | 华东 | **93** 🟡 | 93 | 38 | 17.9 | 2.5°C | 53% | 4.6 |
| 47 | 深圳 | 华南 | **93** 🟡 | 93 | 46 | 29.7 | 20°C | 63.1% | 5 |
| 48 | 南宁 | 华南 | **95** 🟡 | 95 | 37 | 25.6 | 15°C | 54% | 3.6 |
| 49 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 50 | 延安 | 西北 | **97** 🟡 | 97 | 19 | 9.4 | 14.6°C | 30% | 4 |
| 51 | 昆明 | 西南 | **99** 🟡 | 99 | 34 | 17.5 | 7°C | 81% | 0.5 |
| 52 | 兰州 | 西北 | **102** 🟠 | 102 | 62 | 6.5 | -13°C | 71% | 0.5 |
| 53 | 惠州 | 华南 | **102** 🟠 | 102 | 51 | 27.3 | 15.3°C | 58.1% | 5 |
| 54 | 海口 | 华南 | **102** 🟠 | 102 | 54 | 19.1 | 20°C | 77% | 6.6 |
| 55 | 襄阳 | 华中 | **102** 🟠 | 102 | 65 | 19.5 | 14.6°C | 100% | 2 |
| 56 | 广州 | 华南 | **107** 🟠 | 107 | 50 | 22.4 | 14°C | 50% | 7.2 |
| 57 | 武汉 | 华中 | **117** 🟠 | 117 | 52 | 16.3 | 1°C | 47% | 3.6 |
| 58 | 温州 | 华东 | **119** 🟠 | 119 | 50 | 28.9 | 17°C | 72% | 2.5 |
| 59 | 绵阳 | 西南 | **124** 🟠 | 124 | 63 | 16.7 | 20°C | 44.1% | 3 |
| 60 | 宜昌 | 华中 | **142** 🟠 | 142 | 59 | 5.3 | 15.2°C | 80.1% | 1 |
| 61 | 贵阳 | 西南 | **142** 🟠 | 142 | 58 | 28.1 | 5°C | 65% | 2.5 |
| 62 | 重庆 | 西南 | **144** 🟠 | 144 | 64 | 13 | 7°C | 100% | 1.5 |
| 63 | 桂林 | 华南 | **149** 🟠 | 149 | 58 | 32.1 | 10°C | 46% | 2.5 |
| 64 | 喀什 | 西北 | **151** 🔴 | 151 | 59 | 4.9 | -11°C | 72% | 2.5 |
| 65 | 金华 | 华东 | **155** 🔴 | 155 | 65 | 18.7 | 13.6°C | 96.2% | 2 |
| 66 | 成都 | 西南 | **156** 🔴 | 156 | 68 | 1.3 | 8°C | 53% | 1.5 |
| 67 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 68 | 长沙 | 华中 | **163** 🔴 | 163 | 75 | 29.3 | 6°C | 60% | 3.6 |
| 69 | 赣州 | 华东 | **167** 🔴 | 167 | 71 | 22.4 | 18.6°C | 89.3% | 1 |
| 70 | 岳阳 | 华中 | **170** 🔴 | 170 | 83 | 22.8 | 15.6°C | 89% | 1 |
| 71 | 乌鲁木齐 | 西北 | **175** 🔴 | 175 | 92 | 2.1 | -19°C | 77% | 1.5 |
| 72 | 南昌 | 华东 | **180** 🔴 | 180 | 97 | 22.4 | 2°C | 100% | 3.6 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
