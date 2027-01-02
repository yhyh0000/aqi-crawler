# 🌏 China Air Quality Open Data, Live API & MCP Server

[![Auto Crawl](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml/badge.svg)](https://github.com/yhyh0000/aqi-crawler/actions/workflows/aqi.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Cities](https://img.shields.io/badge/Cities-72-blue.svg)](#实时榜单)
[![Archive Days](https://img.shields.io/badge/Archive-232%20Days-teal.svg)](data/)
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

## 📊 当前全国概览（更新时间：2027-01-03 02:09 北京时间）

| 指标 | 数值 |
|---|---|
| 监测城市 / 在线城市 | **72** / 72 |
| 全国平均 AQI | **115.8** |
| 优良率（AQI ≤ 100） | **33.3%** |
| 当前空气最优 | 🟢 **太原**（AQI 37） |
| 当前污染最重 | 🔴 **乌鲁木齐**（AQI 175） |
| 等级分布 | 🟢优 2 · 🟡良 22 · 🟠轻度 30 · 🔴中度 18 · 🟣重度+ 0 · ⚪停更 0 |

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
| 1 | 太原 | 华北 | **37** 🟢 | 30 | 37 | 26.9 | -6°C | 45% | 3.6 |
| 2 | 石家庄 | 华北 | **47** 🟢 | 21 | 47 | 21.2 | -5°C | 57% | 0.5 |
| 3 | 三亚 | 华南 | **53** 🟡 | 53 | 10 | 30.1 | 23°C | 64% | 4.6 |
| 4 | 大连 | 东北 | **59** 🟡 | 59 | 24 | 16.7 | -8°C | 67% | 0.5 |
| 5 | 台北 | 港澳台 | **61** 🟡 | 61 | 20 | 20.8 | 12°C | 66% | 1 |
| 6 | 拉萨 | 西南 | **61** 🟡 | 57 | 61 | 10.6 | 12°C | 10% | 6.6 |
| 7 | 郑州 | 华中 | **63** 🟡 | 63 | 23 | 26.9 | 3°C | 21% | 5.6 |
| 8 | 保定 | 华北 | **65** 🟡 | 65 | 38 | 21.2 | -5°C | 57% | 0.5 |
| 9 | 青岛 | 华东 | **68** 🟡 | 68 | 52 | 15.1 | -5°C | 67% | 1.5 |
| 10 | 北京 | 华北 | **72** 🟡 | 72 | 37 | 18.7 | 2°C | 29% | 5.6 |
| 11 | 沈阳 | 东北 | **72** 🟡 | 72 | 34 | 11.4 | -17°C | 71% | 0.5 |
| 12 | 烟台 | 华东 | **72** 🟡 | 72 | 47 | 21.2 | 15.6°C | 55% | 4 |
| 13 | 洛阳 | 华中 | **80** 🟡 | 80 | 47 | 28.5 | 10°C | 84% | 4 |
| 14 | 延安 | 西北 | **85** 🟡 | 85 | 46 | 10.2 | 14.6°C | 30% | 4 |
| 15 | 扬州 | 华东 | **85** 🟡 | 85 | 54 | 7.8 | -1°C | 68% | 1.5 |
| 16 | 济南 | 华东 | **85** 🟡 | 85 | 52 | 24.8 | 0°C | 43% | 7.7 |
| 17 | 南京 | 华东 | **87** 🟡 | 87 | 47 | 9.8 | -1°C | 68% | 1.5 |
| 18 | 合肥 | 华东 | **87** 🟡 | 87 | 42 | 9.8 | 0°C | 59% | 2.5 |
| 19 | 唐山 | 华北 | **87** 🟡 | 87 | 55 | 10.6 | -5.5°C | 55% | 0.5 |
| 20 | 杭州 | 华东 | **89** 🟡 | 89 | 43 | 9 | 0.5°C | 66.5% | 1.5 |
| 21 | 呼和浩特 | 华北 | **95** 🟡 | 95 | 67 | 3.7 | -14°C | 65% | 1.5 |
| 22 | 芜湖 | 华东 | **95** 🟡 | 95 | 56 | 7 | 0°C | 64% | 1.5 |
| 23 | 银川 | 西北 | **95** 🟡 | 95 | 50 | - | -6.2°C | 48.9% | 2 |
| 24 | 昆明 | 西南 | **97** 🟡 | 97 | 50 | 6.5 | 4°C | 86% | 5.6 |
| 25 | 常州 | 华东 | **102** 🟠 | 102 | 57 | 7.8 | 12°C | 93% | 0.5 |
| 26 | 襄阳 | 华中 | **102** 🟠 | 102 | 49 | 11 | 14.6°C | 100% | 2 |
| 27 | 厦门 | 华东 | **104** 🟠 | 104 | 52 | 32.5 | 12°C | 66% | 3.6 |
| 28 | 绍兴 | 华东 | **104** 🟠 | 104 | 54 | 14.7 | 0.5°C | 66.5% | 1.5 |
| 29 | 东莞 | 华南 | **109** 🟠 | 109 | 48 | 26 | 14°C | 47% | 4.6 |
| 30 | 香港 | 港澳台 | **111** 🟠 | 111 | 49 | 13.3 | 15.5°C | 38% | 8 |
| 31 | 嘉兴 | 华东 | **114** 🟠 | 114 | 58 | 4.9 | 0.5°C | 66.5% | 1.5 |
| 32 | 成都 | 西南 | **114** 🟠 | 114 | 45 | 17.1 | 6°C | 60% | 1.5 |
| 33 | 温州 | 华东 | **114** 🟠 | 114 | 56 | 13.9 | 17°C | 72% | 2.5 |
| 34 | 绵阳 | 西南 | **114** 🟠 | 114 | 60 | 17.1 | 20°C | 44.1% | 3 |
| 35 | 惠州 | 华南 | **117** 🟠 | 117 | 53 | 31.3 | 14.8°C | 53.3% | 3 |
| 36 | 泉州 | 华东 | **117** 🟠 | 117 | 39 | 36.2 | 12°C | 66% | 3.6 |
| 37 | 福州 | 华东 | **117** 🟠 | 117 | 40 | 31.7 | 11°C | 66% | 2.5 |
| 38 | 西安 | 西北 | **122** 🟠 | 122 | 61 | 1.3 | -5°C | 62% | 0.5 |
| 39 | 天津 | 华北 | **124** 🟠 | 124 | 61 | 8.6 | -5.5°C | 55% | 0.5 |
| 40 | 广州 | 华南 | **124** 🟠 | 124 | 54 | 26.9 | 13°C | 38.5% | 3 |
| 41 | 重庆 | 西南 | **124** 🟠 | 124 | 50 | 12.6 | 5°C | 93% | 2.5 |
| 42 | 苏州 | 华东 | **127** 🟠 | 127 | 62 | 21.2 | 1.5°C | 59.5% | 1 |
| 43 | 宁波 | 华东 | **132** 🟠 | 132 | 66 | 2.1 | -1°C | 80% | 0.5 |
| 44 | 无锡 | 华东 | **132** 🟠 | 132 | 61 | 9 | 12°C | 93% | 0.5 |
| 45 | 深圳 | 华南 | **132** 🟠 | 132 | 62 | 35.4 | 16.1°C | 58.5% | 4.6 |
| 46 | 贵阳 | 西南 | **132** 🟠 | 132 | 44 | 18.3 | 4°C | 80% | 0.5 |
| 47 | 南宁 | 华南 | **134** 🟠 | 134 | 54 | 28.5 | 12°C | 62% | 1.5 |
| 48 | 桂林 | 华南 | **134** 🟠 | 134 | 53 | 27.3 | 8°C | 61% | 0.5 |
| 49 | 邯郸 | 华北 | **134** 🟠 | 134 | 59 | 16.3 | 20.3°C | 36.2% | 4 |
| 50 | 佛山 | 华南 | **137** 🟠 | 137 | 56 | 26.9 | 13°C | 38.5% | 3 |
| 51 | 兰州 | 西北 | **142** 🟠 | 142 | 66 | 1.3 | -14°C | 78% | 0.5 |
| 52 | 上海 | 华东 | **144** 🟠 | 144 | 64 | 3.7 | 1°C | 61.5% | 0.5 |
| 53 | 哈尔滨 | 东北 | **144** 🟠 | 144 | 56 | 9 | -27°C | 75% | 0.5 |
| 54 | 金华 | 华东 | **144** 🟠 | 144 | 64 | 4.9 | 13.6°C | 96.2% | 2 |
| 55 | 中山 | 华南 | **151** 🔴 | 151 | 64 | 24.4 | 14°C | 47% | 4.6 |
| 56 | 潍坊 | 华东 | **151** 🔴 | 151 | 67 | 9.8 | 22.6°C | 25.1% | 2 |
| 57 | 长春 | 东北 | **151** 🔴 | 151 | 54 | 6.1 | -25°C | 69% | 1.5 |
| 58 | 长沙 | 华中 | **152** 🔴 | 152 | 69 | 20.4 | 5°C | 75% | 1.5 |
| 59 | 临沂 | 华东 | **153** 🔴 | 153 | 71 | 1.7 | 18.7°C | 39.9% | 1 |
| 60 | 澳门 | 港澳台 | **153** 🔴 | 153 | 71 | 23.6 | 14°C | 47% | 4.6 |
| 61 | 珠海 | 华南 | **153** 🔴 | 153 | 71 | 23.6 | 14°C | 47% | 4.6 |
| 62 | 徐州 | 华东 | **154** 🔴 | 154 | 64 | 0.5 | 11.1°C | 78.6% | 0.1 |
| 63 | 海口 | 华南 | **154** 🔴 | 154 | 57 | 24.4 | 18°C | 72% | 4.6 |
| 64 | 赣州 | 华东 | **155** 🔴 | 155 | 55 | 33.3 | 18.6°C | 89.3% | 1 |
| 65 | 南通 | 华东 | **156** 🔴 | 156 | 66 | 1.3 | 1.5°C | 59.5% | 1 |
| 66 | 武汉 | 华中 | **157** 🔴 | 157 | 58 | 22.8 | 2°C | 74% | 1.5 |
| 67 | 西宁 | 西北 | **157** 🔴 | 157 | 66 | 15.5 | -9.4°C | 50% | 6 |
| 68 | 南昌 | 华东 | **161** 🔴 | 161 | 87 | 15.1 | 2°C | 100% | 3.6 |
| 69 | 岳阳 | 华中 | **167** 🔴 | 167 | 73 | 23.2 | 15.6°C | 89% | 1 |
| 70 | 喀什 | 西北 | **168** 🔴 | 168 | 70 | 9.8 | -9°C | 72% | 0.5 |
| 71 | 宜昌 | 华中 | **170** 🔴 | 170 | 79 | 11 | 15.2°C | 80.1% | 1 |
| 72 | 乌鲁木齐 | 西北 | **175** 🔴 | 175 | 108 | 1.7 | -18°C | 84% | 0.5 |

---

📊 图例：🟢 优(0-50) · 🟡 良(51-100) · 🟠 轻度(101-150) · 🔴 中度(151-200) · 🟣 重度(201-300) · 🟤 严重(>300) · ⚪ 停更


## 🔗 我的免 Token 免费开源 API 矩阵

| 项目 | 在线大屏 | 免费 JSON API |
|---|---|---|
| 🌏 **China 72-City Air Quality Open Data**（本仓库） | [全国空气质量大屏](https://yhyh0000.github.io/aqi-crawler/) | [`latest.json`](https://yhyh0000.github.io/aqi-crawler/api/latest.json) |
| 🧠 **LLM Benchmarks & Pricing Unified API** | [大模型性价比象限大屏](https://yhyh0000.github.io/llm-benchmarks-api/) | [`latest.json`](https://yhyh0000.github.io/llm-benchmarks-api/api/latest.json) |

## 📄 License & Citation

代码与自动化归档脚本采用 [MIT License](LICENSE) 开源；监测数据归 [WAQI](https://waqi.info/) 及各地环保监测机构所有。科研引用格式与字段说明见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)。
