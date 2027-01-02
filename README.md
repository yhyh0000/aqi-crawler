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

## 📊 当前全国概览（更新时间：2027-01-02 10:33 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **100.3** |
| 优良率（AQI ≤ 100） | **51.4%** |
| 当前空气最优 | 🟢 **邯郸**（AQI 21） |
| 当前污染最重 | 🔴 **宜昌**（AQI 163） |
| 等级分布 | 🟢优 7 · 🟡良 30 · 🟠轻度 24 · 🔴中度 11 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 邯郸 | 华北 | **21** 🟢 | 9 | 21 | 20.8 | 20.3°C | 36.2% | 4 |
| 2 | 烟台 | 华东 | **29** 🟢 | 9 | 25 | 28.9 | 15.6°C | 55% | 4 |
| 3 | 石家庄 | 华北 | **30** 🟢 | 21 | 30 | 19.9 | 0°C | 28% | 1.5 |
| 4 | 台北 | 港澳台 | **38** 🟢 | 38 | 22 | 20.8 | 14°C | 64.5% | 2.5 |
| 5 | 大连 | 东北 | **38** 🟢 | 38 | 24 | 24 | -4°C | 45% | 1.5 |
| 6 | 保定 | 华北 | **44** 🟢 | 34 | 44 | 19.1 | 0°C | 28% | 1.5 |
| 7 | 北京 | 华北 | **46** 🟢 | 46 | 38 | 27.7 | 2°C | 23% | 6.6 |
| 8 | 三亚 | 华南 | **55** 🟡 | 55 | 20 | 31.3 | 24°C | 60% | 1.5 |
| 9 | 常州 | 华东 | **55** 🟡 | 55 | 30 | 13.5 | 12°C | 93% | 0.5 |
| 10 | 南京 | 华东 | **59** 🟡 | 59 | 51 | 13.9 | 2°C | 51% | 0.5 |
| 11 | 呼和浩特 | 华北 | **59** 🟡 | 59 | 44 | 15.9 | -16°C | 65% | 3.6 |
| 12 | 郑州 | 华中 | **59** 🟡 | 59 | 52 | 26 | 4°C | 18% | 7.7 |
| 13 | 扬州 | 华东 | **61** 🟡 | 61 | 56 | 15.1 | 2°C | 51% | 0.5 |
| 14 | 沈阳 | 东北 | **61** 🟡 | 61 | 29 | 17.9 | -13°C | 51% | 1.5 |
| 15 | 哈尔滨 | 东北 | **63** 🟡 | 63 | 50 | 19.1 | -22°C | 63% | 2.5 |
| 16 | 嘉兴 | 华东 | **65** 🟡 | 65 | 37 | 15.5 | 4°C | 41% | 0.5 |
| 17 | 杭州 | 华东 | **65** 🟡 | 65 | 29 | 13.9 | 4°C | 41% | 0.5 |
| 18 | 长春 | 东北 | **65** 🟡 | 65 | 18 | 20.8 | -20°C | 58% | 0.5 |
| 19 | 合肥 | 华东 | **68** 🟡 | 68 | 54 | 14.7 | 4°C | 44% | 3.6 |
| 20 | 苏州 | 华东 | **68** 🟡 | 68 | 48 | 19.5 | 3°C | 29% | 4.6 |
| 21 | 拉萨 | 西南 | **70** 🟡 | 70 | 46 | 9.4 | 12°C | 10% | 6.6 |
| 22 | 昆明 | 西南 | **72** 🟡 | 72 | 37 | 21.2 | 11°C | 71% | 4.6 |
| 23 | 太原 | 华北 | **74** 🟡 | 74 | 54 | 15.1 | -6°C | 38% | 4.6 |
| 24 | 无锡 | 华东 | **76** 🟡 | 76 | 48 | 21.2 | 12°C | 93% | 0.5 |
| 25 | 芜湖 | 华东 | **78** 🟡 | 78 | 51 | 20.4 | 5°C | 35% | 2.5 |
| 26 | 宁波 | 华东 | **80** 🟡 | 80 | 47 | 16.3 | 3°C | 44% | 3.6 |
| 27 | 洛阳 | 华中 | **80** 🟡 | 80 | 46 | 26.9 | 16.6°C | 31% | 0.8 |
| 28 | 上海 | 华东 | **82** 🟡 | 82 | 50 | 16.3 | 3°C | 29% | 4.6 |
| 29 | 绍兴 | 华东 | **82** 🟡 | 82 | 42 | 9.4 | 4°C | 41% | 0.5 |
| 30 | 重庆 | 西南 | **85** 🟡 | 85 | 46 | 12.2 | 6°C | 100% | 1.5 |
| 31 | 福州 | 华东 | **87** 🟡 | 87 | 43 | 26 | 12°C | 58% | 4.6 |
| 32 | 成都 | 西南 | **93** 🟡 | 93 | 48 | 10.2 | 5°C | 80% | 2.5 |
| 33 | 南通 | 华东 | **95** 🟡 | 95 | 54 | 17.5 | 3°C | 29% | 4.6 |
| 34 | 唐山 | 华北 | **95** 🟡 | 95 | 66 | 3.3 | -1°C | 36% | 1.5 |
| 35 | 济南 | 华东 | **95** 🟡 | 95 | 56 | 8.2 | 0°C | 43% | 7.7 |
| 36 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 37 | 金华 | 华东 | **97** 🟡 | 97 | 53 | 10.2 | 13.6°C | 96.2% | 2 |
| 38 | 厦门 | 华东 | **102** 🟠 | 102 | 51 | 30.9 | 14°C | 54% | 3.6 |
| 39 | 天津 | 华北 | **107** 🟠 | 107 | 60 | 5.7 | -1°C | 36% | 1.5 |
| 40 | 绵阳 | 西南 | **109** 🟠 | 109 | 54 | 14.7 | 20°C | 44.1% | 3 |
| 41 | 延安 | 西北 | **114** 🟠 | 114 | 33 | 11.4 | 14.6°C | 30% | 4 |
| 42 | 武汉 | 华中 | **114** 🟠 | 114 | 50 | 22.8 | 4°C | 60% | 0.5 |
| 43 | 西安 | 西北 | **114** 🟠 | 114 | 46 | 16.3 | 0°C | 46% | 0.5 |
| 44 | 贵阳 | 西南 | **114** 🟠 | 114 | 42 | 19.5 | 2°C | 86% | 1.5 |
| 45 | 青岛 | 华东 | **114** 🟠 | 114 | 69 | 16.7 | -1°C | 43% | 3.6 |
| 46 | 泉州 | 华东 | **117** 🟠 | 117 | 44 | 33.3 | 14°C | 54% | 3.6 |
| 47 | 潍坊 | 华东 | **117** 🟠 | 117 | 69 | 8.6 | 22.6°C | 25.1% | 2 |
| 48 | 香港 | 港澳台 | **119** 🟠 | 119 | 51 | 9.7 | 15.5°C | 41% | 9 |
| 49 | 海口 | 华南 | **129** 🟠 | 129 | 54 | 32.5 | 19°C | 77% | 5.6 |
| 50 | 襄阳 | 华中 | **129** 🟠 | 129 | 63 | 6.5 | 14.6°C | 100% | 2 |
| 51 | 东莞 | 华南 | **132** 🟠 | 132 | 55 | 29.3 | 15°C | 41% | 4.6 |
| 52 | 乌鲁木齐 | 西北 | **132** 🟠 | 132 | 74 | 1.3 | -18°C | 77% | 0.5 |
| 53 | 临沂 | 华东 | **134** 🟠 | 134 | 76 | 9.8 | 18.7°C | 39.9% | 1 |
| 54 | 徐州 | 华东 | **134** 🟠 | 134 | 65 | 7 | 11.1°C | 78.6% | 0.1 |
| 55 | 中山 | 华南 | **137** 🟠 | 137 | 53 | 29.3 | 14.5°C | 42.5% | 5.1 |
| 56 | 佛山 | 华南 | **137** 🟠 | 137 | 56 | 28.5 | 13°C | 43% | 4.6 |
| 57 | 南宁 | 华南 | **139** 🟠 | 139 | 51 | 30.9 | 13°C | 54% | 2.5 |
| 58 | 温州 | 华东 | **139** 🟠 | 139 | 55 | 14.7 | 17°C | 72% | 2.5 |
| 59 | 广州 | 华南 | **144** 🟠 | 144 | 57 | 30.5 | 13°C | 43% | 4.6 |
| 60 | 喀什 | 西北 | **149** 🟠 | 149 | 58 | 6.1 | -11°C | 72% | 3.6 |
| 61 | 长沙 | 华中 | **149** 🟠 | 149 | 67 | 19.9 | 6°C | 56% | 1.5 |
| 62 | 桂林 | 华南 | **151** 🔴 | 151 | 55 | 32.5 | 9°C | 53% | 1.5 |
| 63 | 澳门 | 港澳台 | **152** 🔴 | 152 | 56 | 32.5 | 15°C | 60% | 7.9 |
| 64 | 珠海 | 华南 | **152** 🔴 | 152 | 56 | 32.5 | 15°C | 60% | 7.9 |
| 65 | 深圳 | 华南 | **153** 🔴 | 153 | 61 | 35 | 16.7°C | 61.8% | 3 |
| 66 | 赣州 | 华东 | **153** 🔴 | 153 | 63 | 30.9 | 18.6°C | 89.3% | 1 |
| 67 | 岳阳 | 华中 | **155** 🔴 | 155 | 69 | 14.7 | 15.6°C | 89% | 1 |
| 68 | 惠州 | 华南 | **155** 🔴 | 155 | 67 | 31.3 | 16.1°C | 53.7% | 2 |
| 69 | 兰州 | 西北 | **156** 🔴 | 156 | 82 | 4.5 | -14°C | 78% | 0.5 |
| 70 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 71 | 南昌 | 华东 | **162** 🔴 | 162 | 78 | 18.3 | 2°C | 100% | 3.6 |
| 72 | 宜昌 | 华中 | **163** 🔴 | 163 | 70 | 7 | 15.2°C | 80.1% | 1 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
