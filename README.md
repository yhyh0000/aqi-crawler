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

## 📊 当前全国概览（更新时间：2026-12-30 22:01 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **140.5** |
| 优良率（AQI ≤ 100） | **23.6%** |
| 当前空气最优 | 🟢 **台北**（AQI 34） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 352） |
| 等级分布 | 🟢优 2 · 🟡良 15 · 🟠轻度 13 · 🔴中度 41 · 🟣重度+ 1 · ⚪停更 0 |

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
| 1 | 台北 | 港澳台 | **34** 🟢 | 34 | 18 | 17.6 | 19°C | 85% | 0.7 |
| 2 | 青岛 | 华东 | **34** 🟢 | 34 | 18 | 24 | 4°C | 80% | 0.5 |
| 3 | 呼和浩特 | 华北 | **55** 🟡 | 55 | 36 | 25.6 | -15°C | 84% | 0.5 |
| 4 | 昆明 | 西南 | **55** 🟡 | 55 | 21 | 28.1 | 16°C | 33% | 8.7 |
| 5 | 厦门 | 华东 | **57** 🟡 | 57 | 19 | 27.3 | 17°C | 82% | 2.5 |
| 6 | 兰州 | 西北 | **59** 🟡 | 57 | 59 | 26.9 | -8°C | 62% | 0.5 |
| 7 | 拉萨 | 西南 | **70** 🟡 | 70 | 47 | 16.3 | 12°C | 10% | 6.6 |
| 8 | 延安 | 西北 | **72** 🟡 | 72 | 43 | 27.7 | 14.6°C | 30% | 4 |
| 9 | 大连 | 东北 | **74** 🟡 | 74 | 35 | 19.1 | 0°C | 86% | 0.5 |
| 10 | 香港 | 港澳台 | **81** 🟡 | 81 | 44 | 10 | 20.5°C | 83% | 10 |
| 11 | 南通 | 华东 | **85** 🟡 | 85 | 54 | 5.3 | 10°C | 87% | 1.5 |
| 12 | 福州 | 华东 | **85** 🟡 | 85 | 40 | 4.5 | 15°C | 87% | 0.5 |
| 13 | 三亚 | 华南 | **93** 🟡 | 93 | 21 | 26.4 | 23°C | 73% | 1.5 |
| 14 | 惠州 | 华南 | **93** 🟡 | 93 | 67 | 16.3 | 19.6°C | 91.6% | 3 |
| 15 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 16 | 泉州 | 华东 | **97** 🟡 | 97 | 25 | 22.8 | 17°C | 82% | 2.5 |
| 17 | 烟台 | 华东 | **99** 🟡 | 99 | 42 | 23.2 | 15.6°C | 55% | 4 |
| 18 | 海口 | 华南 | **107** 🟠 | 107 | 42 | 43.1 | 19°C | 93% | 0.5 |
| 19 | 上海 | 华东 | **112** 🟠 | 112 | 57 | 4.5 | 10°C | 87% | 1.5 |
| 20 | 太原 | 华北 | **114** 🟠 | 114 | 74 | 1.3 | -1°C | 46% | 0.5 |
| 21 | 南宁 | 华南 | **119** 🟠 | 119 | 54 | 41.1 | 14°C | 93% | 0.5 |
| 22 | 长春 | 东北 | **119** 🟠 | 119 | 58 | 14.7 | -8°C | 67% | 2.5 |
| 23 | 赣州 | 华东 | **122** 🟠 | 122 | 64 | 4.1 | 18.6°C | 89.3% | 1 |
| 24 | 温州 | 华东 | **127** 🟠 | 127 | 63 | 1.7 | 17°C | 72% | 2.5 |
| 25 | 长沙 | 华中 | **127** 🟠 | 127 | 59 | 6.1 | 10°C | 61% | 1.5 |
| 26 | 苏州 | 华东 | **129** 🟠 | 129 | 69 | 3.3 | 10°C | 87% | 1.5 |
| 27 | 宁波 | 华东 | **144** 🟠 | 144 | 73 | 0.5 | 10°C | 87% | 0.5 |
| 28 | 无锡 | 华东 | **147** 🟠 | 147 | 97 | 4.5 | 12°C | 93% | 0.5 |
| 29 | 贵阳 | 西南 | **147** 🟠 | 147 | 62 | 20.4 | 9°C | 81% | 5.6 |
| 30 | 常州 | 华东 | **149** 🟠 | 149 | 71 | 0.9 | 12°C | 93% | 0.5 |
| 31 | 西安 | 西北 | **151** 🔴 | 151 | 68 | 15.5 | 4°C | 41% | 4.6 |
| 32 | 潍坊 | 华东 | **153** 🔴 | 153 | 63 | 9.8 | 22.6°C | 25.1% | 2 |
| 33 | 徐州 | 华东 | **154** 🔴 | 154 | 68 | 8.2 | 11.1°C | 78.6% | 0.1 |
| 34 | 扬州 | 华东 | **154** 🔴 | 154 | 84 | 0.5 | 6°C | 100% | 0.5 |
| 35 | 南昌 | 华东 | **157** 🔴 | 157 | 82 | 0.5 | 2°C | 100% | 3.6 |
| 36 | 广州 | 华南 | **157** 🔴 | 157 | 82 | 1.3 | 18°C | 72% | 0.5 |
| 37 | 杭州 | 华东 | **157** 🔴 | 157 | 71 | 0.5 | 9°C | 70% | 1.5 |
| 38 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 39 | 重庆 | 西南 | **158** 🔴 | 158 | 72 | 1.7 | 9°C | 81% | 2.5 |
| 40 | 嘉兴 | 华东 | **159** 🔴 | 159 | 75 | 0.9 | 9°C | 70% | 1.5 |
| 41 | 临沂 | 华东 | **162** 🔴 | 162 | 87 | 5.3 | 18.7°C | 39.9% | 1 |
| 42 | 北京 | 华北 | **162** 🔴 | 162 | 78 | 1.3 | -2°C | 58% | 0.5 |
| 43 | 绵阳 | 西南 | **162** 🔴 | 162 | 75 | 19.5 | 20°C | 44.1% | 3 |
| 44 | 东莞 | 华南 | **163** 🔴 | 163 | 92 | 7.8 | 19°C | 72% | 0.5 |
| 45 | 哈尔滨 | 东北 | **163** 🔴 | 163 | 73 | 4.1 | -12°C | 85% | 2.5 |
| 46 | 桂林 | 华南 | **163** 🔴 | 163 | 72 | 13.5 | 11°C | 87% | 0.5 |
| 47 | 深圳 | 华南 | **163** 🔴 | 163 | 98 | 34.6 | 20°C | 91.6% | 3 |
| 48 | 绍兴 | 华东 | **163** 🔴 | 163 | 84 | 0.5 | 9°C | 70% | 1.5 |
| 49 | 武汉 | 华中 | **164** 🔴 | 164 | 79 | 1.7 | 8°C | 75% | 0.5 |
| 50 | 澳门 | 港澳台 | **165** 🔴 | 165 | 103 | 22 | 19°C | 88% | 0.5 |
| 51 | 珠海 | 华南 | **165** 🔴 | 165 | 103 | 22 | 19°C | 88% | 0.5 |
| 52 | 佛山 | 华南 | **166** 🔴 | 166 | 80 | 0.5 | 18°C | 72% | 0.5 |
| 53 | 南京 | 华东 | **167** 🔴 | 167 | 82 | 4.5 | 6°C | 100% | 0.5 |
| 54 | 洛阳 | 华中 | **167** 🔴 | 167 | 89 | 23.6 | 8.8°C | 45.5% | 6 |
| 55 | 保定 | 华北 | **168** 🔴 | 168 | 102 | 2.5 | -1°C | 63% | 0.5 |
| 56 | 合肥 | 华东 | **168** 🔴 | 168 | 81 | 0.5 | 7°C | 75% | 0.5 |
| 57 | 济南 | 华东 | **168** 🔴 | 168 | 111 | 1.7 | 0°C | 43% | 7.7 |
| 58 | 岳阳 | 华中 | **169** 🔴 | 169 | 82 | 12.6 | 15.6°C | 89% | 1 |
| 59 | 成都 | 西南 | **169** 🔴 | 169 | 81 | 13.5 | 8°C | 65% | 1.5 |
| 60 | 沈阳 | 东北 | **170** 🔴 | 170 | 86 | 4.1 | -1°C | 86% | 1.5 |
| 61 | 中山 | 华南 | **171** 🔴 | 171 | 91 | 0.5 | 19°C | 72% | 0.5 |
| 62 | 金华 | 华东 | **173** 🔴 | 173 | 105 | 1.3 | 13.6°C | 96.2% | 2 |
| 63 | 襄阳 | 华中 | **174** 🔴 | 174 | 91 | 17.5 | 14.6°C | 100% | 2 |
| 64 | 喀什 | 西北 | **175** 🔴 | 175 | 83 | 21.2 | -8°C | 92% | 2.5 |
| 65 | 石家庄 | 华北 | **175** 🔴 | 175 | 110 | 4.5 | -1°C | 63% | 0.5 |
| 66 | 芜湖 | 华东 | **182** 🔴 | 182 | 101 | 4.5 | 6°C | 100% | 0.5 |
| 67 | 唐山 | 华北 | **185** 🔴 | 185 | 111 | 0.9 | -1°C | 74% | 3.6 |
| 68 | 邯郸 | 华北 | **187** 🔴 | 187 | 99 | 15.5 | 20.3°C | 36.2% | 4 |
| 69 | 郑州 | 华中 | **189** 🔴 | 189 | 98 | 6.5 | 5°C | 70% | 0.5 |
| 70 | 天津 | 华北 | **190** 🔴 | 190 | 102 | 0.9 | -0.5°C | 69% | 1 |
| 71 | 宜昌 | 华中 | **199** 🔴 | 199 | 108 | 9 | 15.2°C | 80.1% | 1 |
| 72 | 乌鲁木齐 | 西北 | **352** 🟤 | 352 | 193 | 0.9 | -19°C | 84% | 1.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
