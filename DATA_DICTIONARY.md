# 数据字典与科研引用说明 (Data Dictionary & Citation)

本仓库持续采集中国 **72 个重点城市**（覆盖直辖市、省会、港澳台及核心二线城市）的空气质量与气象数据，原始数据源为 [WAQI (World Air Quality Index)](https://waqi.info/)。

---

## 1. 数据文件目录结构

| 路径 | 格式 | 更新频率 | 说明 |
|---|---|---|---|
| `data/hourly/YYYY-MM.csv` | CSV (UTF-8 BOM) | 每 2 小时追加 | **主科研时序数据集**，按月分卷，Excel 与 Pandas 直接打开不乱码 |
| `data/YYYY-MM-DD.json` | JSON | 每日快照 | 向后兼容的按日最新快照（自 `2026-05-17` 起连续归档） |
| `docs/api/latest.json` | JSON | 每 2 小时覆盖 | 全量 72 城最新实时数据 + 全国/分区域统计 + 生活健康建议 |
| `docs/api/summary.json` | JSON | 每 2 小时覆盖 | 近 30 天全国日均曲线 + 最优/最差 TOP10 榜单 |
| `docs/api/cities/<en>.json` | JSON | 每 2 小时覆盖 | 单城市实时 + 未来 3~5 天预报 + 近 30 天日均 + 近 7 天逐小时数据 |
| `docs/badges/<en>.svg` | SVG | 每 2 小时覆盖 | 可直接嵌入博客或 GitHub README 的实时空气质量卡片 |

---

## 2. CSV 字段定义 (`data/hourly/YYYY-MM.csv`)

| 字段名 | 类型 | 单位 / 范围 | 说明 |
|---|---|---|---|
| `timestamp` | string | `YYYY-MM-DD HH:MM` | 采集时间（北京时间 UTC+8） |
| `city` | string | - | 城市中文名（如 `北京`） |
| `en` | string | - | 城市英文拼音标识（如 `beijing`） |
| `region` | string | 8 大地理分区 | `华北` / `东北` / `华东` / `华中` / `华南` / `西南` / `西北` / `港澳台` |
| `aqi` | integer | `0–500+`（空值表示停更） | 综合空气质量指数（US EPA / WAQI 口径） |
| `level` | string | 6 级 + 停更 | `优`(≤50) / `良`(51-100) / `轻度污染`(101-150) / `中度污染`(151-200) / `重度污染`(201-300) / `严重污染`(>300) |
| `pm25` | number | IAQI 分指数 | 细颗粒物 PM2.5 分指数 |
| `pm10` | number | IAQI 分指数 | 可吸入颗粒物 PM10 分指数 |
| `o3` | number | IAQI 分指数 | 臭氧 O₃ 分指数 |
| `no2` | number | IAQI 分指数 | 二氧化氮 NO₂ 分指数 |
| `so2` | number | IAQI 分指数 | 二氧化硫 SO₂ 分指数 |
| `co` | number | IAQI 分指数 | 一氧化碳 CO 分指数 |
| `temp` | number | `°C` | 站点气温 |
| `humidity` | number | `%` | 相对湿度 |
| `wind` | number | `m/s` | 风速 |
| `dominant` | string | - | 首要污染物（如 `pm25` / `pm10` / `o3`） |

---

## 3. 快速读取示例

### Python (Pandas)
```python
import pandas as pd

url = "https://cdn.jsdelivr.net/gh/yhyh0000/aqi-crawler@main/data/hourly/2026-12.csv"
df = pd.read_csv(url, parse_dates=["timestamp"])
print(df.groupby("region")["aqi"].mean().sort_values())
```

### R
```r
df <- read.csv("https://cdn.jsdelivr.net/gh/yhyh0000/aqi-crawler@main/data/hourly/2026-12.csv", fileEncoding = "UTF-8-BOM")
aggregate(aqi ~ region, data = df, FUN = mean, na.rm = TRUE)
```

---

## 4. 学术 / 论文引用格式 (BibTeX)

如果在课程论文、数据分析报告或开源项目中使用了本数据集，欢迎按以下格式引用：

```bibtex
@dataset{china_aqi_open_data_2026,
  author       = {yhyh0000},
  title        = {China 72-City Air Quality Open Dataset and Live API},
  year         = {2026},
  publisher    = {GitHub},
  url          = {https://github.com/yhyh0000/aqi-crawler}
}
```
