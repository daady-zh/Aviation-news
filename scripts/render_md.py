#!/usr/bin/env python3
"""Render each issue JSON to a shareable Markdown file (stdlib only).

Usage: python3 scripts/render_md.py
Writes data/YYYY/MM/DD.md next to each issue JSON and data/latest.md
for the newest issue. Titles link to the original article, so the .md
can be forwarded to a group chat as-is.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT_ORDER = ["china_aviation", "low_altitude", "global_evtol"]
CAT_LABEL = {"china_aviation": "国内航空板块", "low_altitude": "低空经济", "global_evtol": "全球 eVTOL"}


def render(issue):
    lines = [f"# {issue['title']} · {issue['date']}", ""]
    if issue.get("tip"):
        lines += [f"> 今日看点：{issue['tip']}", ""]
    items = sorted(issue["items"],
                   key=lambda x: (CAT_ORDER.index(x["category"]), -x.get("importance", 0)))
    current = None
    n = 0
    for it in items:
        if it["category"] != current:
            current = it["category"]
            lines += [f"## {it.get('category_label') or CAT_LABEL[current]}", ""]
        n += 1
        star = " ⭐" if it.get("importance", 0) >= 5 else ""
        bg = "（背景）" if it.get("background") else ""
        lines.append(f"**{n}. [{it['title']}]({it['source_url']})**{star}{bg}")
        lines.append(it["summary"])
        if it.get("why_it_matters"):
            lines.append(f"👉 {it['why_it_matters']}")
        meta = f"{it['source_name']} · {it['published_at']}"
        if it.get("tags"):
            meta += " · " + " ".join("#" + t for t in it["tags"])
        lines += [f"<sub>{meta}</sub>", ""]
    lines += ["---",
              "数据接口：https://raw.githubusercontent.com/daady-zh/Aviation-news/main/data/latest.json",
              "取证跟踪：https://github.com/daady-zh/Aviation-news/blob/main/data/certification.md"]
    return "\n".join(lines) + "\n"


def main():
    issues = sorted((ROOT / "data").glob("*/*/*.json"))
    latest = None
    for p in issues:
        d = json.loads(p.read_text(encoding="utf-8"))
        p.with_suffix(".md").write_text(render(d), encoding="utf-8")
        if latest is None or d["date"] > latest["date"]:
            latest = d
    if latest:
        (ROOT / "data/latest.md").write_text(render(latest), encoding="utf-8")
        print(f"rendered {len(issues)} issue(s), latest={latest['date']}")


if __name__ == "__main__":
    main()
