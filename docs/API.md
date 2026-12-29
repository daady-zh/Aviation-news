# API 说明

本项目采用“静态 JSON 即接口”：没有服务器、没有鉴权、没有限流，数据文件随仓库版本管理，
天然带历史版本与回滚。适合每日一更、低频读取的简报类数据。

## 端点

GitHub 托管地址：

- 最新一期：`GET https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/latest.json`
- 历史索引：`GET https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/index.json`
- 指定日期：`GET https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/{YYYY}/{MM}/{DD}.json`
- 最新一期 Markdown：`GET https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/latest.md`（标题链接原文，可直接转发群聊）
- 指定日期 Markdown：`GET https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/{YYYY}/{MM}/{DD}.md`
- eVTOL 取证跟踪：`GET https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/certification.json`（机型 TC/PC/AC/OC 进度 + 局方法规，Markdown 版为同目录 certification.md）

备选分发（任选其一，路径不变）：

- GitHub Pages：`https://daady-zh.github.io/Aviation-news/data/latest.json`
- jsDelivr：`https://cdn.jsdelivr.net/gh/daady-zh/Aviation-news@main/data/latest.json`

注意：raw.githubusercontent.com 与 jsDelivr 均返回 `Access-Control-Allow-Origin: *`，
浏览器端可直接 fetch；GitHub Pages 同样支持跨域。缓存方面，latest.json 建议客户端
按日期校验：先读 index.json 的 `latest` 字段，变化后再拉正文。

## 响应结构

见 `schema/issue.schema.json`。要点：

- `schema_version`：格式版本，1.x 内只做向后兼容的新增字段；破坏性变更升大版本并保留旧路径。
- `date`：简报期号日期（Asia/Shanghai）。
- `items[].published_at`：新闻本身的日期，可为 `YYYY-MM-DD` 或 `YYYY-MM`（来源未标注确切日期时）。
- `items[].id`：`{date}-{序号}`，一期内唯一，客户端可作去重键。
- 未知字段客户端应忽略，不要因新增字段报错。
- schema 1.1 新增条目字段：`why_it_matters`、`importance`（1–5）、`tags`、`companies`、`region`、`background`（超一周的背景稿）、`follow_up_of`（后续报道指向往期条目 id）。

## 每日更新流程（维护者）

1. 检索并核查当日新闻，写成 `data/YYYY/MM/DD.json`（10–13 条，三类均衡）。
2. 同步覆盖 `data/latest.json`，在 `data/index.json` 头部插入新一期并更新 `latest`。
3. 运行 `python3 scripts/render_md.py` 生成 Markdown，`python3 scripts/validate.py` 校验通过后提交推送。取证新闻涉及机型进度变化时，同步更新 `data/certification.json` 与 `data/certification.md`。

## 客户端示例

见 `examples/fetch-latest.js`（浏览器/Node 通用）与 `examples/scripting-client.js`
（iOS Scripting 风格，仿 DailyBrief 的拉取方式）。
