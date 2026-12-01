#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSRecon v1.0 - 前端资产与 API 端点侦察工具

从目标站的公开前端资源（HTML/JS/CSS）中自动提取：
  - JS/CSS 资源清单
  - API 端点路径（/v1/xxx, /api/xxx 等）
  - 关联域名 / 网关地址
  - 敏感线索（token/key/secret 字面量）
并对提取到的端点做【只读 GET】鉴权探测，输出 JSON + Markdown 报告。

用途：授权渗透测试 / SRC 众测 / 安全自评估
纪律：默认仅只读 GET；可配限速；不对数据做写操作；请仅对授权目标使用。

零第三方依赖，Python 3.8+ 开箱即用。

用法：
  python jsrecon.py --targets targets.txt --out report
  python jsrecon.py --targets targets.txt --out report --probe --delay 0.5
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

VERSION = "1.0"
DEFAULT_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")

# ---------- HTTP ----------

def fetch(url, timeout=15, headers=None, ua=DEFAULT_UA):
    """返回 (status, body_text, headers_dict, error)。仅做 GET。"""
    hdrs = {"User-Agent": ua, "Accept": "application/json,text/plain,*/*"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            ctype = r.headers.get("Content-Type", "")
            charset = "utf-8"
            m = re.search(r"charset=([\w-]+)", ctype, re.I)
            if m:
                charset = m.group(1)
            try:
                body = raw.decode(charset, errors="replace")
            except LookupError:
                body = raw.decode("utf-8", errors="replace")
            return r.status, body, dict(r.headers), None
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", errors="replace")
        except Exception:
            body = ""
        return e.code, body, dict(e.headers or {}), "HTTPError"
    except Exception as e:
        return -1, "", {}, "%s: %s" % (type(e).__name__, e)


def normalize_asset(src, base_url):
    """把 <script src>/<link href> 的相对/协议相对 URL 绝对化。"""
    if not src:
        return ""
    src = src.strip()
    if src.startswith("//"):
        return "https:" + src
    if src.startswith("/"):
        return urllib.parse.urljoin(base_url, src)
    if src.startswith("http://") or src.startswith("https://"):
        return src
    return urllib.parse.urljoin(base_url, src)


# ---------- 提取 ----------

RE_SCRIPT = re.compile(r"<script[^>]+?src=[\"']([^\"']+)[\"']", re.I | re.S)
RE_LINK = re.compile(r"<link[^>]+?href=[\"']([^\"']+)[\"']", re.I | re.S)
RE_TITLE = re.compile(r"<title>(.*?)</title>", re.I | re.S)

# API 路径：以 / 开头，常见前缀或 /v1 /v2 数字版本，字符集合规
RE_API_PATH = re.compile(
    r"[\"'](/((?:api|v\d+|openapi|internal|console|web|itam|eval|agent|user|app|list|v2)[A-Za-z0-9_/{}\.\-]{1,90}))[\"']"
)
RE_URL = re.compile(r"https?://[A-Za-z0-9.\-]+(?::\d+)?/[A-Za-z0-9_/{}\.\-]{0,90}")
RE_SECRET = re.compile(
    r"(api[_-]?key|secret|token|password|access[_-]?key|private[_-]?key)[\"'\s:=]{1,6}([A-Za-z0-9_\-]{12,64})",
    re.I,
)

STATIC_EXT = re.compile(r"\.(png|jpg|jpeg|gif|svg|css|woff2?|ttf|eot|ico|map)(\?|$)", re.I)


def extract_from_html(html, base_url):
    scripts = [normalize_asset(s, base_url) for s in RE_SCRIPT.findall(html)]
    links = [normalize_asset(s, base_url) for s in RE_LINK.findall(html)]
    title_m = RE_TITLE.search(html)
    title = title_m.group(1).strip() if title_m else ""
    js = [u for u in scripts if u.lower().split("?")[0].endswith(".js") or "/static/js/" in u.lower()]
    return {
        "title": title,
        "js": sorted(set(js)),
        "css": sorted(set(u for u in links if ".css" in u.lower())),
        "all_assets": sorted(set(scripts + links)),
    }


def extract_from_js(js_text):
    paths = sorted(set(m.group(1) for m in RE_API_PATH.finditer(js_text)))
    urls = sorted(set(m.group(0) for m in RE_URL.finditer(js_text)))
    hosts = sorted(set(urllib.parse.urlparse(u).netloc for u in urls if urllib.parse.urlparse(u).netloc))
    secrets = []
    seen = set()
    for m in RE_SECRET.finditer(js_text):
        key, val = m.group(1), m.group(2)
        if val in seen:
            continue
        seen.add(val)
        secrets.append({"key": key, "value_head": val[:6] + "..." + val[-2:]})
    return {"paths": paths, "urls": urls, "hosts": hosts, "secrets": secrets[:20]}


# ---------- 探测 ----------

def probe_endpoint(base, path, timeout, ua):
    url = urllib.parse.urljoin(base.rstrip("/") + "/", path.lstrip("/"))
    status, body, headers, err = fetch(url, timeout=timeout, ua=ua)
    ctype = headers.get("Content-Type", "")
    stripped = body.lstrip()
    if status == 200 and stripped[:1] in "[{":
        kind = "JSON"
    elif "<html" in body[:2000].lower():
        kind = "HTML"
    elif status == 200:
        kind = "OTHER"
    else:
        kind = "HTTP_%s" % status
    return {
        "url": url,
        "status": status,
        "content_type": ctype,
        "length": len(body),
        "kind": kind,
        "snippet": re.sub(r"\s+", " ", stripped[:160]),
        "error": err,
    }


# ---------- 流程 ----------

def scan_host(host, timeout, ua, probe, delay, max_js):
    host = host.strip()
    if not host or host.startswith("#"):
        return None
    if not host.startswith("http"):
        host = "https://" + host
    parsed = urllib.parse.urlparse(host)
    base = "%s://%s" % (parsed.scheme, parsed.netloc)

    result = {"target": host, "base": base, "fetched_at": datetime.now(timezone.utc).isoformat()}
    status, html, headers, err = fetch(host, timeout=timeout, ua=ua)
    result["home"] = {"status": status, "length": len(html), "server": headers.get("Server", ""),
                      "content_type": headers.get("Content-Type", ""), "error": err}
    if status != 200 or not html:
        result["assets"] = {"title": "", "js": [], "css": [], "all_assets": []}
        result["findings"] = {"paths": [], "urls": [], "hosts": [], "secrets": []}
        result["probes"] = []
        return result

    assets = extract_from_html(html, host)
    result["assets"] = assets

    paths, urls, hosts, secrets = set(), set(), set(), []
    for js_url in assets["js"][:max_js]:
        if delay:
            time.sleep(delay)
        js_status, js_text, _, js_err = fetch(js_url, timeout=timeout, ua=ua)
        if js_status != 200 or not js_text:
            continue
        ex = extract_from_js(js_text)
        paths.update(ex["paths"])
        urls.update(ex["urls"])
        hosts.update(ex["hosts"])
        secrets.extend(ex["secrets"])

    result["findings"] = {
        "paths": sorted(paths),
        "urls": sorted(urls),
        "hosts": sorted(x for x in (hosts - {parsed.netloc}) if x),
        "secrets": secrets[:20],
    }

    if probe:
        probes = []
        for p in sorted(paths)[:40]:
            if delay:
                time.sleep(delay)
            probes.append(probe_endpoint(base, p, timeout, ua))
        result["probes"] = probes
    else:
        result["probes"] = []
    return result


def render_markdown(results, probe_on):
    lines = ["# JSRecon 侦察报告", ""]
    lines.append("> 生成时间：%s　工具版本：v%s　探测模式：%s" % (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"), VERSION, "只读GET" if probe_on else "仅提取"))
    lines.append("")
    for r in results:
        if not r:
            continue
        lines.append("## %s" % r["target"])
        h = r["home"]
        lines.append("- 首页：HTTP %s，长度 %s，Server=%s，标题=%s" % (
            h["status"], h["length"], h.get("server", ""), r["assets"].get("title", "")))
        js = r["assets"].get("js", [])
        lines.append("- JS 资源：%d 个" % len(js))
        for u in js[:15]:
            lines.append("  - `%s`" % u)
        f = r["findings"]
        lines.append("- API 路径：%d 个" % len(f["paths"]))
        for p in f["paths"][:40]:
            lines.append("  - `%s`" % p)
        if f["hosts"]:
            lines.append("- 关联域名：%s" % ", ".join("`%s`" % x for x in f["hosts"][:20]))
        if f["secrets"]:
            lines.append("- 敏感字面量线索：")
            for s in f["secrets"]:
                lines.append("  - %s = `%s`" % (s["key"], s["value_head"]))
        if probe_on and r["probes"]:
            lines.append("- 鉴权探测（只读 GET）：")
            lines.append("")
            lines.append("  | 状态 | 类型 | 长度 | 端点 |")
            lines.append("  |---|---|---|---|")
            for pr in r["probes"]:
                lines.append("  | %s | %s | %s | `%s` |" % (
                    pr["status"], pr["kind"], pr["length"], pr["url"]))
            notable = [p for p in r["probes"] if p["kind"] == "JSON" and p["length"] > 10]
            lines.append("")
            lines.append("  **无鉴权 JSON 响应：%d 个**" % len(notable))
            for p in notable:
                lines.append("  - `%s` → %s" % (p["url"], p["snippet"]))
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="JSRecon - 前端资产与 API 端点侦察")
    ap.add_argument("--targets", required=True, help="目标列表文件，每行一个域名或URL，# 开头为注释")
    ap.add_argument("--out", default="jsrecon-report", help="输出目录")
    ap.add_argument("--probe", action="store_true", help="对提取到的 API 路径做只读 GET 探测")
    ap.add_argument("--delay", type=float, default=0.0, help="每个请求间隔秒数（限速，默认0）")
    ap.add_argument("--timeout", type=int, default=15, help="单请求超时秒数")
    ap.add_argument("--threads", type=int, default=4, help="并发主机数")
    ap.add_argument("--max-js", type=int, default=12, help="每台主机最多分析的 JS 数量")
    ap.add_argument("--ua", default=DEFAULT_UA, help="自定义 User-Agent")
    args = ap.parse_args()

    if not os.path.isfile(args.targets):
        print("[!] 目标文件不存在: %s" % args.targets, file=sys.stderr)
        sys.exit(2)
    with open(args.targets, "r", encoding="utf-8") as fh:
        targets = [ln.strip() for ln in fh if ln.strip() and not ln.strip().startswith("#")]

    os.makedirs(args.out, exist_ok=True)
    print("[*] JSRecon v%s | 目标 %d 个 | 探测=%s | 输出=%s" % (
        VERSION, len(targets), args.probe, args.out))

    results = []
    with ThreadPoolExecutor(max_workers=args.threads) as ex:
        futs = {ex.submit(scan_host, t, args.timeout, args.ua, args.probe, args.delay, args.max_js): t
                for t in targets}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                r = fut.result()
                if r:
                    results.append(r)
                    f = r["findings"]
                    print("  [%d/%d] %-45s JS=%d API=%d 探测=%d" % (
                        i, len(targets), r["target"], len(r["assets"].get("js", [])),
                        len(f["paths"]), len(r["probes"])))
            except Exception as e:
                print("  [!] %s 失败: %s" % (futs[fut], e), file=sys.stderr)

    results.sort(key=lambda r: r["target"])
    json_path = os.path.join(args.out, "jsrecon.json")
    md_path = os.path.join(args.out, "jsrecon.md")
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(render_markdown(results, args.probe))

    total_paths = sum(len(r["findings"]["paths"]) for r in results)
    total_notable = sum(1 for r in results for p in r["probes"] if p["kind"] == "JSON" and p["length"] > 10)
    print("[+] 完成：API 路径 %d 个，无鉴权 JSON 响应 %d 个" % (total_paths, total_notable))
    print("[+] JSON: %s" % json_path)
    print("[+] Markdown: %s" % md_path)


if __name__ == "__main__":
    main()
