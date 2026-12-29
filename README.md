# 航空低空每日简报 · Aviation Daily Brief

每日更新的中文航空简报，覆盖**国内航空板块**、**全球低空经济**与 **eVTOL**，每期 10–13 条。
数据与页面分离：本仓库只存结构化 JSON，任何客户端（网页、iOS Scripting、小程序、RSS 生成器）都可直接消费。

## 接口（静态 JSON，无需服务器）

以下路径即为公开接口：

| 用途 | 路径 |
|---|---|
| 最新一期 | `https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/latest.json` |
| 历史索引 | `https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/index.json` |
| 指定日期 | `https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/2026/12/29.json` |
| 数据格式 | `schema/issue.schema.json` |

也可以启用 GitHub Pages 或 jsDelivr CDN 获得更稳定的地址，详见 [docs/API.md](docs/API.md)。

## 数据格式（schema 1.0）

```json
{
  "schema_version": "1.0",
  "date": "2026-12-29",
  "title": "航空低空每日简报",
  "tip": "今日看点一句话",
  "items": [
    {
      "id": "2026-12-29-01",
      "category": "china_aviation",
      "category_label": "国内航空板块",
      "title": "……",
      "summary": "自写摘要，1–2 句",
      "published_at": "2026-12-29",
      "source_name": "来源媒体",
      "source_url": "https://原文链接"
    }
  ]
}
```

`category` 枚举：`china_aviation`（国内航空板块）、`low_altitude`（低空经济）、`global_evtol`（全球 eVTOL）。

## 编辑原则

- 每条标注新闻真实日期；慢新闻日可收近一周稿件，不凑数、不编造数字。
- 优先政府/监管机构、公司公告与主流媒体；意向/MoU 与已取证/已交付/已运营严格区分，适航消息注明证书类型。
- A股行情只报事实，不构成投资建议。
- 只发布自写标题与摘要、来源名与原文链接，不转载原文全文。

## 校验

```bash
python3 scripts/validate.py
```

## 授权

代码与 schema 采用 MIT（见 LICENSE）；简报数据（自写标题、摘要与编排）采用 CC BY 4.0，转载请署名并保留每条的来源与原文链接（见 DATA_LICENSE.md）。原文版权归各来源所有。
