#!/usr/bin/env python3
"""Validate issue JSON files against the schema 1.x contract (stdlib only)."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
CATS = {"china_aviation", "low_altitude", "global_evtol"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PUB = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
errors = []
def check_issue(path):
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"{path}: invalid JSON: {e}"); return None
    if not str(d.get("schema_version", "")).startswith("1."):
        errors.append(f"{path}: schema_version must be 1.x")
    if not DATE.match(str(d.get("date", ""))):
        errors.append(f"{path}: date must be YYYY-MM-DD")
    items = d.get("items") or []
    if not (1 <= len(items) <= 30):
        errors.append(f"{path}: items count {len(items)} out of range")
    seen = set()
    for it in items:
        for k in ("id", "category", "title", "summary", "published_at", "source_name", "source_url"):
            if not it.get(k):
                errors.append(f"{path}: item missing {k}: {it.get('id')}")
        if it.get("category") not in CATS:
            errors.append(f"{path}: bad category {it.get('category')}")
        if not PUB.match(str(it.get("published_at", ""))):
            errors.append(f"{path}: bad published_at {it.get('published_at')}")
        if not str(it.get("source_url", "")).startswith(("http://", "https://")):
            errors.append(f"{path}: bad source_url {it.get('source_url')}")
        if it.get("id") in seen:
            errors.append(f"{path}: duplicate id {it.get('id')}")
        seen.add(it.get("id"))
        imp = it.get("importance")
        if imp is not None and not (isinstance(imp, int) and 1 <= imp <= 5):
            errors.append(f"{path}: bad importance {imp} in {it.get('id')}")
        for k in ("tags", "companies"):
            if k in it and not isinstance(it[k], list):
                errors.append(f"{path}: {k} must be a list in {it.get('id')}")
    return d
issues = sorted((ROOT / "data").glob("*/*/*.json"))
latest = None
for p in issues:
    d = check_issue(p)
    if d and (latest is None or d["date"] > latest["date"]):
        latest = d
lp = ROOT / "data/latest.json"
if lp.exists():
    d = check_issue(lp)
    if latest and d and d["date"] != latest["date"]:
        errors.append("data/latest.json is not the newest issue")
ip = ROOT / "data/index.json"
if ip.exists() and latest:
    idx = json.loads(ip.read_text(encoding="utf-8"))
    if idx.get("latest") != latest["date"]:
        errors.append("data/index.json latest mismatch")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"OK: {len(issues)} issue(s) valid, latest={latest['date'] if latest else None}")
