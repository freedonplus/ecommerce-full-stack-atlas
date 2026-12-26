#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""电商全链路实操学习台：无依赖静态自检脚本。

用法：python3 scripts/check.py
检查项：页面齐备、Hub 内嵌数据统计口径、问题图谱数据量、站内相对链接、外链脚本 SRI、陈旧口径残留。
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "index.html",
    "simulator/index.html",
    "pages/issues/index.html",
    "pages/platforms/index.html",
    "pages/sourcing/index.html",
    "pages/tracks/index.html",
    "pages/logistics/index.html",
    "pages/traffic/index.html",
    "pages/loop/index.html",
    "pages/middle/index.html",
    "pages/ledger/index.html",
    "pages/compliance/index.html",
    "pages/selection/index.html",
]
EXPECT = {
    "atlasLinks": 11, "platforms": 38, "sourcing": 36, "tracks": 48,
    "logistics": 64, "traffic": 54, "trafficGroups": 9, "trafficStages": 6,
    "issueGroups": 16, "issues": 94, "scenarios": 8, "scripts": 10,
    "checklists": 10, "course": 8, "quiz": 12, "plan30": 4,
}
ISSUE_GROUPS = [
    "setup", "select", "inventory", "listing", "pricing", "traffic", "presale",
    "order", "logistics", "after", "dispute", "review", "compliance", "finance",
    "data", "profit",
]
STALE = ["12 站 / 72", "72 题", "全流程问题 72", "267 套", "60 个售后问题", "231 套", "957 件", "911 个", "58 条依据"]

errors, checks = [], 0


def ok(cond, label, detail=""):
    global checks
    checks += 1
    if not cond:
        errors.append(label + ((" :: " + str(detail)) if detail else ""))


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def extract_raw_array(text, marker):
    i = text.index(marker) + len(marker)
    while i < len(text) and text[i].isspace():
        i += 1
    if text[i] != "[":
        raise ValueError("marker not followed by '[': " + marker)
    depth, in_str, esc = 0, False, False
    for j in range(i, len(text)):
        c = text[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    raise ValueError("unclosed array for " + marker)


def extract_bracket_array(text, marker):
    return json.loads(extract_raw_array(text, marker))


def main():
    for rel in PAGES:
        ok((ROOT / rel).is_file(), "缺少页面 " + rel)
    if errors:
        return finish()

    for rel in PAGES:
        t = read(rel)
        ok('rel="icon"' in t, rel + " 缺少 favicon")
        ok("integrity=" in t or "echarts.min.js" not in t, rel + " ECharts 缺少 SRI")
        for m in re.finditer(r'<script\b[^>]*\bsrc="(https?://[^"]+)"[^>]*>', t):
            ok("integrity=" in m.group(0), rel + " 外部脚本缺少 integrity: " + m.group(0)[:90])
        html_part = re.sub(r'<script\b.*?</script>', '', t, flags=re.S)
        for attr, val in re.findall(r'\b(href|src)="([^"]+)"', html_part):
            if not val or val.startswith(("#", "//")):
                continue
            p = urlsplit(val)
            if p.scheme in ("http", "https", "mailto", "tel", "data", "javascript"):
                continue
            if val.startswith("/"):
                errors.append(rel + " 站内链接使用了根路径（GitHub Pages 子路径会 404）: " + val[:100])
                continue
            if "{" in val or "}" in val:
                continue
            target = (ROOT / rel).parent / (p.path or "index.html")
            if p.path.endswith("/"):
                target = target / "index.html"
            ok(target.exists(), rel + " 站内链接目标不存在: " + val[:100], str(target))

    hub = read("index.html")
    m = re.search(r'<script id="appData" type="application/json">(.*?)</script>', hub, re.S)
    ok(bool(m), "hub 缺少 appData")
    if m:
        data = json.loads(m.group(1))
        for key, n in EXPECT.items():
            got = len(data.get(key, []))
            ok(got == n, "hub appData.%s 应为 %s，实际 %s" % (key, n, got), got)
        ok(sum(len(x.get("solutions", [])) for x in data.get("issues", [])) == 333, "hub 问题解法总数应为 333")
        ok([g.get("id") for g in data.get("issueGroups", [])] == ISSUE_GROUPS, "hub 问题图谱 16 个环节顺序/ID 不符")
        ok([i.get("id") for i in data.get("issues", [])] == ["p%02d" % i for i in range(1, 95)], "hub 问题 ID 应为 p01–p94 连续")
        for link in data.get("atlasLinks", []):
            url = link.get("url", "")
            ok(not url.startswith("/") and not url.startswith("http"), "hub 专题链接应为站内相对路径: " + url)
            ok((ROOT / (url.split("#")[0] or "index.html")).exists(), "hub 专题链接目标不存在: " + url)

    issues = read("pages/issues/index.html")
    groups = extract_bracket_array(issues, "const GROUPS = ")
    src_raw = extract_raw_array(issues, "const SOURCES = ")
    ok(len(groups) == 16, "问题图谱应为 16 个环节，实际 %d" % len(groups))
    ok([g["id"] for g in groups] == ISSUE_GROUPS, "问题图谱环节 ID 顺序不符")
    ids = re.findall(r'\bP\("(p\d+)"', issues)
    ok(sorted(ids) == ["p%02d" % i for i in range(1, 95)], "问题图谱题目应为 p01–p94 连续，实际 %d 题" % len(ids))
    ok(len(re.findall(r'\bS\("', issues)) == 333, "问题图谱解法应为 333 套，实际 %d" % len(re.findall(r'\bS\("', issues)))
    src_entries = len(re.findall(r'(?:"g"|\bg)\s*:', src_raw))
    src_urls = re.findall(r'(?:"url"|\burl)\s*:\s*"([^"]+)"', src_raw)
    ok(src_entries == 69, "问题图谱来源应为 69 条，实际 %d" % src_entries)
    ok(len(src_urls) == 69, "问题图谱来源 URL 应为 69 个，实际 %d" % len(src_urls))
    ok(all(u.startswith("http") for u in src_urls), "问题图谱来源存在非 http 链接")

    readme = read("README.md")
    for token in ["https://freedonplus.github.io/ecommerce-full-stack-atlas/", "16 个环节", "94", "333", "69 条"]:
        ok(token in readme, "README 缺少口径: " + token)
    docs = read("docs/DATA_SOURCES.md")
    for token in ["69 条", "法律法规（16 条）", "国内平台规则（11 条）", "海外平台规则（8 条）", "物流理赔（11 条）", "财税与海关（6 条）", "市场与经营调研（17 条）"]:
        ok(token in docs, "DATA_SOURCES.md 缺少口径: " + token)

    for rel in PAGES + ["README.md", "docs/DATA_SOURCES.md"]:
        t = read(rel)
        for s in STALE:
            ok(s not in t, rel + " 残留旧口径: " + s)
    return finish()


def finish():
    if errors:
        print("FAILED %d / %d checks" % (len(errors), checks))
        for e in errors[:60]:
            print(" -", e)
        return 1
    print("OK %d checks passed: pages=%d, issues=94, groups=16, solutions=333, sources=69" % (checks, len(PAGES)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
