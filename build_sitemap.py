#!/usr/bin/env python3
"""Generate sitemap.xml from articles + pages."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
BRANDS = json.loads((ROOT / "articles_data.json").read_text())
BASE = "https://trendora.com"

urls = [(f"{BASE}/", "1.0", "daily")]
for b in BRANDS:
    urls.append((f"{BASE}/articles/{b['slug']}.html", "0.9", "weekly"))

for slug in ["about", "contact", "advertise", "editorial-policy", "affiliate-disclosure",
             "privacy-policy", "terms-of-service", "cookie-policy", "dmca", "disclaimer"]:
    urls.append((f"{BASE}/pages/{slug}.html", "0.5", "monthly"))

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for url, pri, freq in urls:
    lines.append(f"  <url><loc>{url}</loc><changefreq>{freq}</changefreq><priority>{pri}</priority></url>")
lines.append('</urlset>')

(ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")
print(f"Generated sitemap.xml with {len(urls)} URLs")
