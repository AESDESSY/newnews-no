#!/usr/bin/env python3
"""Тянет несколько RSS BBC News и кладёт src/news_en.json рядом со страницей.
Запускается на сборке (GitHub Action) — не в браузере: тут нет ни CORS, ни CSP.
Локально: python3 tools/fetch_feed_en.py
"""
import json, os, re, sys, urllib.request

CATS = ["world", "business", "science_and_environment", "technology", "entertainment_and_arts", "health"]
FEEDS = ["https://feeds.bbci.co.uk/news/rss.xml"] + [f"https://feeds.bbci.co.uk/news/{c}/rss.xml" for c in CATS]
OUT = os.path.join(os.path.dirname(__file__), "..", "src", "news_en.json")
UA = {"User-Agent": "Mozilla/5.0 (OracleStudio feed fetcher)"}

def strip(s): return re.sub(r"<[^>]+>", "", s or "").strip()

def parse(xml, default="BBC"):
    items = []
    for m in re.finditer(r"<item\b.*?>(.*?)</item>", xml, re.S):
        block = m.group(1)
        def tag(t):
            mm = re.search(rf"<{t}\b[^>]*>(.*?)</{t}>", block, re.S)
            v = mm.group(1) if mm else ""
            v = re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", v, flags=re.S)
            return strip(v)
        title, desc = tag("title"), tag("description")
        rubric = (tag("category") or default).upper()
        if title:
            items.append({"rubric": rubric, "title": title, "text": desc})
    return items

def main():
    all_items = []
    for url in FEEDS:
        try:
            req = urllib.request.Request(url, headers=UA)
            xml = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
            all_items += parse(xml, (url.split("/news/")[1].split("/")[0].replace("_and_", " & ").replace("_", " ") if url.count("/")>5 else "BBC"))
        except Exception as e:
            print(f"warn: {url}: {e}", file=sys.stderr)
    # дедуп по заголовку, ограничим 60
    seen, out = set(), []
    for it in all_items:
        if it["title"] in seen: continue
        seen.add(it["title"]); out.append(it)
    out = out[:60]
    if not out:
        print("нет новостей — news_en.json не перезаписан", file=sys.stderr)
        sys.exit(1)
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"записано {len(out)} новостей → {os.path.normpath(OUT)}")

if __name__ == "__main__":
    main()
