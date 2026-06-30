# Trendora — Coupons & Deals

Static coupon & deals website with 42 brand pages, copy-to-clipboard coupon codes, real brand logos, and a full set of Google AdSense compliance pages.

## Structure
- `index.html` — homepage (brand grid + hero + categories)
- `articles/` — 42 brand pages, each with 3–4 active coupon codes and a 1,500+ char brand write-up
- `pages/` — compliance & info pages (Privacy, Terms, Cookies, Disclaimer, DMCA, About, Contact, Advertise, Editorial Policy, Affiliate Disclosure)
- `assets/css/style.css` — single shared stylesheet (responsive)
- `assets/js/main.js` — coupon copy-to-clipboard + nav toggle
- `robots.txt`, `sitemap.xml`, `ads.txt` — SEO and AdSense compliance

## Build
The HTML is generated from Python scripts so adding a brand is one dict entry:
```bash
python3 build_brands.py       # 42 brand pages + homepage
python3 build_pages.py        # 10 compliance/info pages
python3 build_sitemap.py      # sitemap.xml
```

## Local preview
```bash
python3 -m http.server 8765
# open http://localhost:8765/
```

## Brand logos
Real brand logos load from Google's S2 favicon service with a DuckDuckGo fallback chain. No API keys required.

## Contact
- **Address:** 244 Madison Avenue, Suite 1207, New York, NY 10016, USA
- **Phone:** +1 (646) 893-7821
- **Email:** hello@trendora.com

## Deploy
Drop the whole folder onto Netlify Drop, Cloudflare Pages, or Vercel — it's plain HTML/CSS/JS with no build step required for deployment.

## AdSense onboarding
1. Update `ads.txt` with your real publisher ID (`pub-XXXXXXXXXXXXXXXX`).
2. Add your AdSense `<script>` tag to the `<head>` block in `build_brands.py` and `build_pages.py`, then re-run both.
3. Ensure all compliance pages are reachable from the footer (already wired up).
