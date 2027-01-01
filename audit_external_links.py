#!/usr/bin/env python3
"""
逐页外链可达性复核脚本（准确第一）

与 check_dead_links.py 的区别：
- 默认不跳过任何域名，逐一真实请求；
- 使用 GET（HEAD 常返回 405）与浏览器 User-Agent；
- 记录最终重定向 URL、状态分类、响应时长、错误类型；
- 输出逐页明细 + 去重 URL 汇总，便于人工核实替代链接。

用法：
  python audit_external_links.py --output link_audit_2026-12-31.md
  python audit_external_links.py --all --output link_audit_all.md
"""

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

NEW_16 = [
    "infor-compass", "velocity-suite", "cloudsuite-map", "xa", "lx", "system21",
    "fourth-shift", "visual", "distribution-sx-e", "compass-long-tail",
    "data-platform", "hospitality", "healthcare-integration", "mongoose",
    "rhythm-commerce", "nexus-extensions",
]
SYNC_PAGES = [
    "docs/index.md",
    "docs/by-product/eam.md",
    "docs/by-product/nexus.md",
    "docs/by-product/csi.md",
    "docs/products/by-product-line/index.md",
]

LINK_RE = re.compile(r"\[[^\]]*\]\s*\((\s*[^)\s]+?\s*)\)")
REF_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)\s*$", re.MULTILINE)
ANGLE_RE = re.compile(r"<(https?://[^>]+)>")
BARE_RE = re.compile(r"(?<![\(\[])(https?://\S+)(?![\)\]])")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def extract_external(file_path: Path):
    """返回 [(line_no, url), ...]"""
    results = []
    text = file_path.read_text(encoding="utf-8")
    for line_no, line in enumerate(text.splitlines(), 1):
        found = []
        for m in LINK_RE.finditer(line):
            u = m.group(1).strip().rstrip("`\"'")
            if u.startswith(("http://", "https://")):
                found.append(u)
        for m in REF_RE.finditer(line):
            u = m.group(1).strip().rstrip("`\"'")
            if u.startswith(("http://", "https://")):
                found.append(u)
        for m in ANGLE_RE.finditer(line):
            found.append(m.group(1).strip().rstrip("`\"'"))
        for m in BARE_RE.finditer(line):
            u = m.group(1).strip().rstrip(".,;)`\"'")
            if u not in found:
                found.append(u)
        for u in found:
            results.append((line_no, u))
    return results


def classify(status, error):
    """返回 (分类, 简述)"""
    if status is not None and 200 <= status < 400:
        return "OK", f"HTTP {status}"
    if status in (404, 410):
        return "DEAD", f"HTTP {status}"
    if status == 403:
        return "BLOCKED", "HTTP 403（反爬/权限，需人工确认）"
    if status == 429:
        return "BLOCKED", "HTTP 429（限流，需人工确认）"
    if status is not None and status >= 400:
        return "ERROR", f"HTTP {status}"
    err = error or ""
    if "SSLError" in err or "Certificate" in err:
        return "SSL", "证书/SSL 异常"
    if "Timeout" in err or "timed out" in err.lower():
        return "TIMEOUT", "连接或读取超时"
    if "ProxyError" in err or "ConnectionError" in err:
        return "NETWORK", "网络/代理连接失败"
    return "ERROR", err[:160]


def probe(url, timeout=15, retries=2):
    headers = {
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
    }
    last_err = ""
    for attempt in range(retries + 1):
        try:
            t0 = time.time()
            with requests.get(
                url, headers=headers, timeout=timeout, allow_redirects=True,
                stream=True, verify=False,
            ) as resp:
                # 读少量正文以触发某些站点的真实 404
                try:
                    next(resp.iter_content(chunk_size=512), b"")
                except Exception:
                    pass
                elapsed = round(time.time() - t0, 2)
                cat, desc = classify(resp.status_code, "")
                return {
                    "status": resp.status_code,
                    "category": cat,
                    "desc": desc,
                    "final_url": resp.url,
                    "elapsed": elapsed,
                    "content_type": resp.headers.get("Content-Type", ""),
                    "error": "",
                }
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            if attempt < retries:
                time.sleep(0.8 * (attempt + 1))
    cat, desc = classify(None, last_err)
    return {
        "status": None,
        "category": cat,
        "desc": desc,
        "final_url": "",
        "elapsed": None,
        "content_type": "",
        "error": last_err,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="link_audit_2026-12-31.md")
    ap.add_argument("--json", default="link_audit_2026-12-31.json")
    ap.add_argument("--all", action="store_true", help="复核 docs/ 下全部 Markdown 外链")
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--timeout", type=int, default=15)
    args = ap.parse_args()

    if args.all:
        files = sorted(Path("docs").rglob("*.md"))
    else:
        files = [Path("docs/by-product") / (n + ".md") for n in NEW_16]
        files += [Path(p) for p in SYNC_PAGES]
        files = [f for f in files if f.exists()]

    occurrences = []  # (rel_path, line, url)
    for f in files:
        for line, url in extract_external(f):
            occurrences.append((str(f).replace("\\", "/"), line, url))

    unique_urls = sorted({u for _, _, u in occurrences})
    print(f"文件 {len(files)} 个，外链引用 {len(occurrences)} 处，去重 URL {len(unique_urls)} 条", flush=True)

    results = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(probe, u, args.timeout): u for u in unique_urls}
        for i, fut in enumerate(as_completed(futs), 1):
            u = futs[fut]
            results[u] = fut.result()
            if i % 25 == 0 or i == len(futs):
                print(f"  已检测 {i}/{len(futs)}", flush=True)

    Path(args.json).write_text(
        json.dumps({"occurrences": occurrences, "results": results}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # 生成报告
    counts = {}
    for r in results.values():
        counts[r["category"]] = counts.get(r["category"], 0) + 1
    lines = [
        "# 🔎 外链可达性逐页复核报告",
        "",
        f"- 复核时间：{time.strftime('%Y-%m-%d %H:%M:%S')}",
        f"- 复核范围：{'docs/ 全量' if args.all else '16 个新增产品/专题页 + 同步修改页'}",
        f"- 文件数：{len(files)}；外链引用：{len(occurrences)} 处；去重 URL：{len(unique_urls)} 条",
        f"- 检测方式：GET + 浏览器 UA + 重定向跟随 + 15s 超时 + 2 次重试（不跳过任何域名）",
        "",
        "## 汇总（按去重 URL）",
        "",
        "| 分类 | 数量 | 含义 |",
        "|------|------|------|",
    ]
    meaning = {
        "OK": "可达（2xx/3xx）",
        "DEAD": "确认失效（404/410）",
        "BLOCKED": "403/429 反爬或访问限制，需人工核实",
        "ERROR": "其他 4xx/5xx 或异常",
        "SSL": "证书/SSL 异常",
        "TIMEOUT": "超时（可能为站点慢/阻断）",
        "NETWORK": "网络/代理连接失败",
    }
    for cat in ["OK", "DEAD", "BLOCKED", "ERROR", "SSL", "TIMEOUT", "NETWORK"]:
        if counts.get(cat):
            lines.append(f"| {cat} | {counts[cat]} | {meaning.get(cat, '')} |")

    bad = {cat: [] for cat in ["DEAD", "BLOCKED", "ERROR", "SSL", "TIMEOUT", "NETWORK"]}
    for u, r in sorted(results.items()):
        if r["category"] != "OK":
            bad[r["category"]].append((u, r))

    for cat in ["DEAD", "BLOCKED", "ERROR", "SSL", "TIMEOUT", "NETWORK"]:
        if not bad[cat]:
            continue
        lines += ["", f"## ⚠️ {cat}（{len(bad[cat])} 条）", "", "| URL | 详情 | 重定向终址 |", "|-----|------|-----------|"]
        for u, r in bad[cat]:
            lines.append(f"| {u} | {r['desc']} | {r['final_url'] or '-'} |")

    lines += ["", "## 逐页明细", ""]
    by_file = {}
    for rel, line, u in occurrences:
        by_file.setdefault(rel, []).append((line, u))
    for rel, items in by_file.items():
        ok = sum(1 for _, u in items if results[u]["category"] == "OK")
        lines += [f"### `{rel}`（{ok}/{len(items)} 可达）", "", "| 行 | URL | 状态 |", "|----|-----|------|"]
        for line, u in items:
            r = results[u]
            lines.append(f"| {line} | {u} | {r['category']} {r['desc']} |")
        lines.append("")

    Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    print(f"报告已保存：{args.output}", flush=True)
    print("分类统计：", counts, flush=True)


if __name__ == "__main__":
    main()
