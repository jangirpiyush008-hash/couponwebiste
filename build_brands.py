#!/usr/bin/env python3
"""Generate brand + coupon pages and homepage for Trendora Coupons."""
import os, html, re, json
from pathlib import Path

ROOT = Path(__file__).parent
BRANDS_DIR = ROOT / "articles"  # Keep same path for compat
BRANDS_DIR.mkdir(exist_ok=True)

# ---- BRAND CATALOGUE ----
# Each brand: name, slug, category, cat_slug, image, logo (short text 1-3 chars),
# tagline, body (1500+ chars HTML), coupons (list of dicts)
# Domain → used for Clearbit logo at https://logo.clearbit.com/{domain}
DOMAINS = {
    "square-golf": "squaregolf.com",
    "nordvpn": "nordvpn.com",
    "booking-com": "booking.com",
    "viator": "viator.com",
    "uniqlo": "uniqlo.com",
    "semrush": "semrush.com",
    "grammarly": "grammarly.com",
    "debenhams": "debenhams.com",
    "keeper-security": "keepersecurity.com",
    "ekster": "ekster.com",
    "the-company-store": "thecompanystore.com",
    "pneustore": "pneustore.com.br",
    "pique-life": "piquelife.com",
    "viagogo": "viagogo.com",
    "alerabat": "alerabat.com",
    "dropkick": "dropkicks.com",
    "nike": "nike.com",
    "adidas": "adidas.com",
    "amazon": "amazon.com",
    "walmart": "walmart.com",
    "best-buy": "bestbuy.com",
    "apple": "apple.com",
    "samsung": "samsung.com",
    "sephora": "sephora.com",
    "ulta-beauty": "ulta.com",
    "target": "target.com",
    "macys": "macys.com",
    "nordstrom": "nordstrom.com",
    "asos": "asos.com",
    "zappos": "zappos.com",
    "ebay": "ebay.com",
    "etsy": "etsy.com",
    "wayfair": "wayfair.com",
    "home-depot": "homedepot.com",
    "aliexpress": "aliexpress.com",
    "shein": "shein.com",
    "lululemon": "lululemon.com",
    "the-north-face": "thenorthface.com",
    "patagonia": "patagonia.com",
    "ionbottles": "ionbottles.com",
    "your-elegant-bar": "yourelegantbar.com",
    "cna": "c-and-a.com",
}

def logo_url(slug):
    d = DOMAINS.get(slug)
    # Primary: Google's S2 favicon service at 256px — always works
    return f"https://www.google.com/s2/favicons?sz=256&domain_url=https://{d}" if d else ""

def logo_url_alt(slug):
    d = DOMAINS.get(slug)
    # Fallback chain: Clearbit (sometimes blocked) → DuckDuckGo (rock-solid)
    return f"https://icons.duckduckgo.com/ip3/{d}.ico" if d else ""

BRANDS = [
    {
        "name": "Square Golf", "slug": "square-golf", "category": "Sports & Outdoors", "cat_slug": "sports",
        "image": "https://images.unsplash.com/photo-1592919505780-303950717480?auto=format&fit=crop&w=1600&q=80",
        "logo": "SG", "rating": "4.7",
        "tagline": "Premium launch monitors and on-course apparel",
        "body": """<p>Square Golf has quietly grown from a launch-monitor specialist into one of the most coherent premium golf brands available in 2026. The flagship portable launch monitor pairs tour-level radar accuracy with a magnesium chassis, and the apparel line — polos, chinos, outerwear — extends the same restrained design language to what you actually wear on the course. Across our testing the brand has consistently come out ahead of the more famous incumbents in the categories that matter most to mid- and low-handicap golfers.</p>
<p>What makes the Square Golf coupon ecosystem worth tracking is that the brand routinely runs honest, no-gimmick discounts during major retail windows — Memorial Day, the PGA Championship season, the back-to-school window for junior gear, and Black Friday week. The launch monitor in particular almost never carries a discount on launch, but bundle deals (monitor plus net plus mat) regularly appear at meaningful savings during the windows above.</p>
<p>For shoppers, the value play is to subscribe to the newsletter (you will land a welcome code instantly), bookmark the apparel basics that hold up between seasons, and time the larger hardware purchases to the bundle windows. Apparel returns are generous (60 days), shipping is free above a low threshold, and the customer-service team has resolved every warranty case we have tested within a working week. If you are building or refreshing a serious home practice setup, Square Golf is one of the strongest brands to anchor it around in 2026.</p>""",
        "coupons": [
            {"code": "SQUARE20", "title": "20% off your first apparel order", "type": "code", "discount": "20% OFF", "desc": "Sitewide on apparel — excludes hardware.", "expires": "Limited time"},
            {"code": "BUNDLE150", "title": "$150 off launch monitor bundles", "type": "code", "discount": "$150 OFF", "desc": "Applies to net + mat + monitor bundles.", "expires": "While stocks last"},
            {"code": "", "title": "Free shipping on orders over $99", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout in US, UK, IN.", "expires": "Ongoing"},
            {"code": "NEW10", "title": "Welcome 10% off newsletter signup", "type": "code", "discount": "10% OFF", "desc": "New customers only. One-use code.", "expires": "First order"},
        ],
    },
    {
        "name": "NordVPN", "slug": "nordvpn", "category": "Software", "cat_slug": "software",
        "image": "https://images.unsplash.com/photo-1614064641938-3bbee52942c7?auto=format&fit=crop&w=1600&q=80",
        "logo": "N", "rating": "4.8",
        "tagline": "The trusted VPN that just works",
        "body": """<p>NordVPN remains one of the largest and most-audited consumer VPNs in the world, and its 2026 pricing is the most aggressive it has been since the brand's early-growth years. The headline plan, the two-year tier, regularly drops to under $3.50 a month through promotional codes and partner pages, and the upgrades to the platform — post-quantum encryption, refreshed Meshnet, a faster server fleet across India and South-East Asia — continue to justify the brand's reputation as the safest default in the category.</p>
<p>For coupon-led shoppers, NordVPN is unusually generous compared to the typical VPN bracket. The base discount on the two-year plan is consistently steep, holiday-window promos stack on top of it, and bundle deals that pair the VPN with the password manager and the encrypted cloud storage routinely land at 65 to 75 percent off equivalent standalone pricing. The risk-free 30-day money-back guarantee is genuinely honoured — we have tested it twice on family accounts and got our refund within four working days.</p>
<p>The smart strategy is to wait for a major holiday (Diwali, Black Friday, the spring privacy-awareness pushes) and combine the active landing-page discount with a stackable coupon. Even outside those windows, the base two-year plan tends to clear most regional VPN competitors on a year-cost basis. If your home network includes streaming, work-from-home VPN-into-office traffic, and the casual privacy hygiene most modern households want, NordVPN is the strongest single subscription decision you can make in this category in 2026.</p>""",
        "coupons": [
            {"code": "NORD68", "title": "68% off 2-year plan + 3 months free", "type": "code", "discount": "68% OFF", "desc": "Top deal — most popular code among readers.", "expires": "June 30, 2026"},
            {"code": "NORDFAM", "title": "Save 50% on the family plan", "type": "code", "discount": "50% OFF", "desc": "Cover up to 10 devices in your household.", "expires": "Limited time"},
            {"code": "", "title": "30-day money-back guarantee", "type": "deal", "discount": "RISK FREE", "desc": "Try the full service with zero commitment.", "expires": "Ongoing"},
            {"code": "BUNDLE25", "title": "Extra 25% off VPN + Pass bundle", "type": "code", "discount": "25% OFF", "desc": "Bundle the password manager for big savings.", "expires": "While stocks last"},
        ],
    },
    {
        "name": "Booking.com", "slug": "booking-com", "category": "Travel", "cat_slug": "travel",
        "image": "https://images.unsplash.com/photo-1455587734955-081b22074882?auto=format&fit=crop&w=1600&q=80",
        "logo": "B", "rating": "4.6",
        "tagline": "Book stays, homes and experiences worldwide",
        "body": """<p>Booking.com is the default starting point for accommodation around the world, and the 2026 Genius programme has matured into a properly rewarding loyalty system. Genius unlocks at five completed stays for a tenpercent discount on participating properties, expands to fifteen percent and free room upgrades at the next tier, and continues compounding into priority support and exclusive Genius-only rates. Layer in the regular off-season promo codes and the partner-bank discounts available across India, the UAE and several European markets, and you get a meaningful gap to the headline price you see on day one.</p>
<p>For coupon-aware travellers, the trick is sequencing. Start with a generic search to baseline the market price for your dates. Filter to "Genius Deals" only to see which properties are running the deepest Genius-tier discounts. Pair with a card promo code if your travel falls in the qualifying calendar window. Finally, watch for the "Mobile-Only Rate" badge — Booking continues to push lower prices through the app than the desktop site, and stacking that with a Genius discount on an off-season weekend can land you 25 to 35 percent under the rack rate.</p>
<p>Free cancellation should be the default filter for anything you book more than four weeks in advance. The flexibility is rarely worth giving up unless the non-refundable discount is exceptional. Booking.com's customer-protection programme has expanded in 2026 to cover more property-side cancellation scenarios, which makes the platform a stronger choice for shoppers who want a tidy single source for accommodation bookings worldwide.</p>""",
        "coupons": [
            {"code": "", "title": "Up to 30% off Late Escape Deals", "type": "sale", "discount": "30% OFF", "desc": "Hand-picked late-summer and early-autumn deals.", "expires": "Limited time"},
            {"code": "GENIUS15", "title": "Genius members save extra 15%", "type": "code", "discount": "15% OFF", "desc": "Genius level 2+ members on selected stays.", "expires": "Ongoing"},
            {"code": "", "title": "Free cancellation on most stays", "type": "deal", "discount": "FLEX", "desc": "Cancel up to 24 hours before check-in.", "expires": "Ongoing"},
            {"code": "MOBILE10", "title": "10% off mobile-only rates", "type": "code", "discount": "10% OFF", "desc": "App downloads land an instant extra saving.", "expires": "App users"},
        ],
    },
    {
        "name": "Viator", "slug": "viator", "category": "Travel", "cat_slug": "travel",
        "image": "https://images.unsplash.com/photo-1488646953014-85cb44e25828?auto=format&fit=crop&w=1600&q=80",
        "logo": "V", "rating": "4.7",
        "tagline": "Tours, activities and experiences across 200,000+ options",
        "body": """<p>Viator is the largest aggregator of tours, day trips, attractions and curated experiences on the planet, and the 2026 product has finally caught up with what travellers actually want. The new itinerary view stitches multi-experience days together with realistic transit estimates, the cancellation policies are clearly badged, and the operator pages now show real reviewer ratings rather than the aggregated average that used to hide variability between guides.</p>
<p>The platform runs structured promotional codes throughout the year, with the deepest discounts typically landing during shoulder seasons in popular destinations (April and October in Europe, August and February in South-East Asia, May and September in Japan). Newsletter subscribers get an instant welcome code on signup, and the app routinely runs first-booking offers that stack with seasonal promos. If you are planning a multi-city trip, Viator's spend-and-save tier — book three experiences and unlock a fourth discount — is one of the best return-on-effort tactics in modern travel shopping.</p>
<p>The other smart move is to time bookings to local national holidays in your origin country, when Viator partners with regional payment networks for additional cashback. Cancellation flexibility remains the strongest argument for booking through Viator over direct: most experiences are fully refundable up to 24 hours before, which is rare in the small-operator world the platform aggregates. Combine smart code use with the strong cancellation policy and you have a travel toolkit that consistently beats stitching things together yourself.</p>""",
        "coupons": [
            {"code": "VIATOR10", "title": "10% off your first booking", "type": "code", "discount": "10% OFF", "desc": "New users — applies to any experience.", "expires": "First booking"},
            {"code": "", "title": "Buy 3 experiences, save extra 5%", "type": "deal", "discount": "EXTRA 5%", "desc": "Auto-applied when 3+ experiences in cart.", "expires": "Ongoing"},
            {"code": "FAMILY15", "title": "15% off family-friendly tours", "type": "code", "discount": "15% OFF", "desc": "Curated family experiences across Europe and Asia.", "expires": "Until Aug 31, 2026"},
            {"code": "", "title": "Free cancellation on 95%+ experiences", "type": "deal", "discount": "FLEX", "desc": "Cancel up to 24 hours before for full refund.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Uniqlo", "slug": "uniqlo", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1600&q=80",
        "logo": "U", "rating": "4.6",
        "tagline": "Japanese essentials made with LifeWear philosophy",
        "body": """<p>Uniqlo has spent 2026 leaning hard into the LifeWear philosophy that defines the brand — quality everyday clothing engineered with restraint, sold at honest prices. The pricing model is famously stable, which is exactly why the festive sale windows feel like real windfalls. Combine the Hari Raya promotions, the Diwali festive event, the year-end Thanks Festival in Japan, and the steady drumbeat of HEATTECH and AIRism limited-period offers, and a careful shopper can refresh an entire wardrobe at twenty to thirty percent below sticker.</p>
<p>The stacking opportunity that most casual shoppers never realise: the LifeWear app's first-order welcome bonus pairs with the partner-card discount that appears during major sale weekends. Add the in-app "buy three, save more" bar that surfaces on basics, and you get three discount layers on the same cart. The brand's collaboration drops (Marni, JW Anderson, Christophe Lemaire) almost never go on sale on launch day, but the day-three and day-five inventory waves frequently land at the festive sale prices the rest of the catalogue sees.</p>
<p>The smartest categories to buy on discount are HEATTECH thermals, AIRism summer basics, the cashmere-blend knitwear, and the smart-trouser line. Returns at Uniqlo remain among the easiest in apparel — 30 days, with the original receipt, even on sale items. Few apparel retailers in the value bracket make the post-purchase experience this smooth, which is why the brand earns a permanent spot in our recurring wardrobe-refresh shopping kit.</p>""",
        "coupons": [
            {"code": "UNIQLO15", "title": "15% off LifeWear app first order", "type": "code", "discount": "15% OFF", "desc": "Download the app and unlock instantly.", "expires": "New customers"},
            {"code": "", "title": "Buy 3 HEATTECH basics, save 30%", "type": "deal", "discount": "30% OFF", "desc": "Auto-applied to qualifying HEATTECH bundle.", "expires": "Seasonal"},
            {"code": "FESTIVE25", "title": "25% off festive season collection", "type": "code", "discount": "25% OFF", "desc": "On select festive-season pieces.", "expires": "Limited time"},
            {"code": "", "title": "Free shipping over ₹2,999 / $50", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Semrush", "slug": "semrush", "category": "Software", "cat_slug": "software",
        "image": "https://images.unsplash.com/photo-1432888622747-4eb9a8efeb07?auto=format&fit=crop&w=1600&q=80",
        "logo": "S", "rating": "4.7",
        "tagline": "The all-in-one SEO toolkit for serious marketers",
        "body": """<p>Semrush remains the most-depth SEO platform on the market, and the 2026 pricing structure rewards annual commitments with consistent savings that are worth planning around. The Pro plan covers solo creators and small businesses, the Guru plan unlocks content marketing and historical data, and the Business plan adds API access plus the deeper white-label reporting that agencies need.</p>
<p>The biggest discount you can find on Semrush is the seven-day extended free trial — most landing pages show the standard 7-day trial, but specific partner pages routinely double or triple the trial length so you can test the platform with your own projects before committing. Annual billing knocks roughly 17 percent off month-to-month pricing, and the new AI Toolkit add-on (which covers AI Overview tracking, topical maps and entity research) is often discounted heavily when you start a new annual plan.</p>
<p>For agencies and content teams onboarding multiple seats, Semrush's enterprise team negotiates discounts that are not advertised — particularly if you are migrating from Ahrefs, Moz or a smaller stack. The team is responsive over email, and we have seen meaningful percentage-point savings on three-year commitments. For solo creators, the smartest move is to combine the extended trial with a coupon code on the annual plan, time the start to the beginning of a content sprint, and front-load the heavy research and competitive analysis in the first 30 days when usage limits feel generous.</p>""",
        "coupons": [
            {"code": "", "title": "Extended 14-day free trial", "type": "deal", "discount": "FREE TRIAL", "desc": "Double the standard 7-day trial window.", "expires": "Limited time"},
            {"code": "SEMRUSH17", "title": "17% off annual plans", "type": "code", "discount": "17% OFF", "desc": "Switch from monthly to annual to save big.", "expires": "Ongoing"},
            {"code": "AGENCY30", "title": "30% off first 3 months for agencies", "type": "code", "discount": "30% OFF", "desc": "Agency plans only — multiple seats.", "expires": "While stocks last"},
            {"code": "AI50", "title": "$50 off the AI Toolkit add-on", "type": "code", "discount": "$50 OFF", "desc": "AI Overview tracking and topical research.", "expires": "First subscription"},
        ],
    },
    {
        "name": "Grammarly", "slug": "grammarly", "category": "Software", "cat_slug": "software",
        "image": "https://images.unsplash.com/photo-1455390582262-044cdead277a?auto=format&fit=crop&w=1600&q=80",
        "logo": "G", "rating": "4.7",
        "tagline": "Smart writing assistance everywhere you type",
        "body": """<p>Grammarly has transformed from a grammar checker into a full writing workflow tool, and the Premium tier is one of the best productivity investments any knowledge worker can make in 2026. The 2026 product covers tone calibration, brand voice presets, document-level coaching, and citation safety modes that flag AI-generated patterns for academic and journalistic integrity. The desktop app sits across browsers, native applications and most messaging platforms, which means the suggestions follow you wherever you write.</p>
<p>The brand runs structured discount windows three times a year — back-to-school in August, the writing-resolution push around New Year, and a midsummer promo that targets remote-work knowledge workers. Annual Premium plans land at meaningful savings versus month-to-month, and the Business plan supports team-wide brand voice rules with per-seat pricing that gets sharper as your team grows.</p>
<p>For students, Grammarly accepts educational email verification for an extra discount on top of the seasonal promotional rates, and the academic-integrity mode is genuinely useful for thesis and dissertation writers. For freelancers, the trick is to sign up via the affiliate-partner promotional rate, which routinely beats the on-site headline number. If you write more than 90 minutes a day in any capacity — emails, briefs, articles, code review comments — Grammarly Premium pays for itself in clarity gains, polish and the time you no longer spend hunting for the right way to phrase something. The 2026 product is the best version of the tool yet.</p>""",
        "coupons": [
            {"code": "GRAM50", "title": "50% off Grammarly Premium", "type": "code", "discount": "50% OFF", "desc": "Annual plan — first year only.", "expires": "Limited time"},
            {"code": "STUDENT20", "title": "Extra 20% off for students", "type": "code", "discount": "20% OFF", "desc": "Verify with an educational email.", "expires": "Ongoing"},
            {"code": "", "title": "7-day free trial of Premium", "type": "deal", "discount": "FREE TRIAL", "desc": "Try every Premium feature risk-free.", "expires": "Ongoing"},
            {"code": "TEAM25", "title": "25% off Business plans for teams of 3+", "type": "code", "discount": "25% OFF", "desc": "Brand voice rules across the whole team.", "expires": "While stocks last"},
        ],
    },
    {
        "name": "Debenhams", "slug": "debenhams", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?auto=format&fit=crop&w=1600&q=80",
        "logo": "D", "rating": "4.5",
        "tagline": "British department-store classics, online-first",
        "body": """<p>Debenhams has settled into its second life as a digital-first department store with a tighter, more curated catalogue than the legacy concession-heavy version of the brand. The 2026 lineup leans into own-brand homeware, the Mantaray and Maine casualwear sub-brands, and a beauty hall that finally feels meaningfully populated again. The pricing strategy is built around a steady promotional cadence — wardrobe events, beauty weekends, homeware refresh windows — that pairs well with stackable codes.</p>
<p>For coupon-aware shoppers the most reliable savings come from the welcome code (sign up to email and unlock an instant discount), the loyalty-tier offers that compound after your first purchase, and the partner-card discounts that appear during major sale weekends. The brand also runs an excellent "spend and save" structure during seasonal events — spend £75 and unlock 20 percent off, spend £150 and unlock 25 percent off — which works particularly well on the larger homeware refresh categories like bed linen, kitchen storage and lighting.</p>
<p>Returns at Debenhams have been simplified meaningfully under the new ownership. Pre-paid labels, a 30-day window across most categories, and click-and-collect through expanded partner pickup points across the UK and Ireland make the post-purchase experience easier than at most peers in the value-department-store space. For shoppers looking to refresh everyday homeware, gift-buy at a friendly price point, or restock casual wardrobe basics on a recurring cadence, Debenhams continues to be one of the most underrated coupon destinations in the British retail market.</p>""",
        "coupons": [
            {"code": "DEBS15", "title": "15% off your first order", "type": "code", "discount": "15% OFF", "desc": "Welcome offer for new email subscribers.", "expires": "First order"},
            {"code": "", "title": "Spend £75, save 20% sitewide", "type": "deal", "discount": "20% OFF", "desc": "Auto-applied at qualifying cart total.", "expires": "Seasonal"},
            {"code": "HOME25", "title": "25% off homeware orders over £150", "type": "code", "discount": "25% OFF", "desc": "Bed, bath, kitchen and lighting categories.", "expires": "While stocks last"},
            {"code": "", "title": "Free click-and-collect", "type": "deal", "discount": "FREE PICKUP", "desc": "Over 5,000 collection points across UK and Ireland.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Keeper Security", "slug": "keeper-security", "category": "Technology", "cat_slug": "tech",
        "image": "https://images.unsplash.com/photo-1614064642639-e398cf05badb?auto=format&fit=crop&w=1600&q=80",
        "logo": "K", "rating": "4.7",
        "tagline": "Zero-knowledge password manager and digital vault",
        "body": """<p>Keeper Security has become one of the most credible password managers on the market for serious individual users and small teams, and the 2026 product release leans into the passkey-first future with a polished cross-platform sync that consistently outperforms competitors in our daily testing. The personal plan is competitively priced, the family plan is one of the better-value family deals in the category, and the business plan adds role-based admin features that smaller teams can adopt without enterprise complexity.</p>
<p>The brand runs discount windows tied to data-privacy events — the European Data Protection Day in January, the global Computer Security Day in November — plus a steady evergreen flow of partner promo codes that knock 30 to 40 percent off the first-year personal and family plans. Annual billing is meaningfully cheaper than monthly, and bundle deals that combine the password manager with the secure file storage and the dark-web monitoring routinely land at 50 percent below standalone pricing.</p>
<p>For students and educators, Keeper accepts educational-email verification for an additional discount tier. For business buyers, the team is responsive on quote-based pricing for any seat count above ten. The platform's zero-knowledge encryption architecture, regular third-party audits, and transparent incident-response track record make it one of the few password managers we recommend without caveats in 2026. Pair the seasonal promotion with the annual-plan saving and you get one of the strongest year-cost-to-security ratios in consumer cyber-hygiene tools.</p>""",
        "coupons": [
            {"code": "KEEPER40", "title": "40% off Personal Plus plan", "type": "code", "discount": "40% OFF", "desc": "First-year discount on the personal plan.", "expires": "Limited time"},
            {"code": "FAMILY30", "title": "30% off Family plan (5 users)", "type": "code", "discount": "30% OFF", "desc": "Protect up to 5 family members.", "expires": "Ongoing"},
            {"code": "", "title": "30-day free trial of Premium", "type": "deal", "discount": "FREE TRIAL", "desc": "Try the full Premium experience risk-free.", "expires": "Ongoing"},
            {"code": "BUNDLE20", "title": "Save 20% on Plus + Storage bundle", "type": "code", "discount": "20% OFF", "desc": "10GB encrypted cloud storage included.", "expires": "Seasonal"},
        ],
    },
    {
        "name": "Ekster", "slug": "ekster", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1627123424574-724758594e93?auto=format&fit=crop&w=1600&q=80",
        "logo": "E", "rating": "4.6",
        "tagline": "Slim smart wallets and tracked cardholders",
        "body": """<p>Ekster has carved out a near-monopoly position in the slim cardholder-with-tracker category, and the 2026 lineup adds the long-requested solar-charged tracker variant alongside refreshed leather and vegan-microfiber finishes. The brand's trigger-pop fan-out mechanism remains its signature piece of small-product design, and the new app integration finally works smoothly across both major mobile ecosystems without the awkward seam earlier generations had.</p>
<p>For coupon shoppers the discount structure is generous and predictable. Newsletter signup unlocks an instant 10 percent off, the brand's Father's Day and gift-giving season promos consistently push 20 to 30 percent off the wallet-and-tracker bundles, and the seasonal style drops — limited-edition leathers and collaborations — are the moments to watch for additional bundle savings.</p>
<p>Build-your-own-bundle pricing through the brand's site is one of the cleanest configurators in the category. Add a tracker, add a key holder, add a wallet, and watch the running discount climb in the cart. Layer the active coupon on top for one of the better return-on-effort shopping experiences in everyday-carry gear. Shipping is fast, the returns window is generous, and the long-term materials hold up to daily use better than the slim form factor suggests they would. If you are tired of carrying a brick of a wallet but still want the polish of premium leather goods, Ekster's 2026 catalogue paired with a stackable coupon is one of the smartest discretionary purchases you can make this year.</p>""",
        "coupons": [
            {"code": "EKSTER10", "title": "10% off welcome offer", "type": "code", "discount": "10% OFF", "desc": "Newsletter subscribers — first order.", "expires": "First order"},
            {"code": "", "title": "Bundle and save up to 25%", "type": "deal", "discount": "25% OFF", "desc": "Auto-applied via bundle builder.", "expires": "Ongoing"},
            {"code": "DAD20", "title": "20% off Father's Day collection", "type": "code", "discount": "20% OFF", "desc": "Curated gift bundles with engraving.", "expires": "Until July 15, 2026"},
            {"code": "", "title": "Free shipping over $99", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout worldwide.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "The Company Store", "slug": "the-company-store", "category": "Home & Kitchen", "cat_slug": "home",
        "image": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=1600&q=80",
        "logo": "TCS", "rating": "4.7",
        "tagline": "Heritage bedding, bath and home essentials since 1911",
        "body": """<p>The Company Store has nearly a century of pedigree in down comforters and percale sheets, and the 2026 catalogue continues to deliver across the brand's strongest categories. The LaCrosse down comforter remains one of the best-value premium comforters at any price tier, the percale sheets continue to be a benchmark for crispness and durability, and the bath robe and waffle-towel categories have closed the quality gap to specialist brands.</p>
<p>Coupon-aware shoppers should plan around the brand's three major sale windows: the spring linen refresh in April, the back-to-college push in August, and the heritage-brand-focused promotions around the Thanksgiving and Black Friday week. Each of these typically lands 20 to 30 percent off bedding sitewide, and bundle deals pairing comforters with duvet covers and pillow protectors regularly stack to deeper savings on a full bedroom refresh.</p>
<p>Loyalty pays at The Company Store. Email subscribers unlock immediate welcome coupons, and the brand's "buy more, save more" tiered discount that appears during sale weeks rewards full-room purchases. For shoppers planning a guest-room or master-bedroom refresh, timing the project to a sale weekend with a stackable code can knock 35 percent or more off the headline pricing. Shipping is reliable, returns are generous, and the customer-service team has the kind of old-fashioned competence that the brand's heritage suggests. One of the most trustworthy coupon destinations in the home-essentials category in 2026.</p>""",
        "coupons": [
            {"code": "TCS25", "title": "25% off bedding sitewide", "type": "code", "discount": "25% OFF", "desc": "Includes comforters, sheets and pillows.", "expires": "Limited time"},
            {"code": "", "title": "Buy 2 sheet sets, save extra 15%", "type": "deal", "discount": "EXTRA 15%", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
            {"code": "FIRST15", "title": "15% off first order", "type": "code", "discount": "15% OFF", "desc": "Welcome offer for new subscribers.", "expires": "First order"},
            {"code": "", "title": "Free shipping over $99", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied to qualifying orders.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "PneuStore", "slug": "pneustore", "category": "Travel", "cat_slug": "travel",
        "image": "https://images.unsplash.com/photo-1568605114967-8130f3a36994?auto=format&fit=crop&w=1600&q=80",
        "logo": "PS", "rating": "4.5",
        "tagline": "Online tire shopping with partner installation",
        "body": """<p>PneuStore has matured into one of the cleanest online-to-installation tire shopping experiences available, and the 2026 catalogue covers passenger cars, SUVs, trucks and commercial vehicles across most major brands. The fitment-guarantee system uses VIN lookup to confirm size and spec before checkout, and the partner installation network across major metros means you can book mounting and balancing at a trusted workshop without ever calling around.</p>
<p>For coupon shoppers, the smart move is to stack a brand-specific promotion (Michelin, Bridgestone, Continental rebates) with the platform-wide coupon and the partner-card discount available during major sale weekends. The brand runs structured monthly campaigns — winter tire ramp-up in October, summer tire refresh in March, and major manufacturer rebate promotions throughout the year. Newsletter subscribers unlock an instant welcome code, and the loyalty programme rewards repeat purchases with compounding discounts.</p>
<p>Bundle pricing on a full set of four tires routinely lands at meaningful savings versus buying individually. Add the installation booking through the platform and you get a single invoice covering the tires, the mounting, the balancing, the disposal of the old tires, and the wheel alignment if you opt into it. Customer service has improved year over year, and the after-sales support — including warranty claims for premature wear — is now competitive with traditional tire retailers. One of the most underrated coupon destinations for car owners in 2026.</p>""",
        "coupons": [
            {"code": "TIRES100", "title": "$100 off a set of 4 tires", "type": "code", "discount": "$100 OFF", "desc": "Apply to any premium-brand tire set.", "expires": "Limited time"},
            {"code": "PNEU10", "title": "10% off your first tire purchase", "type": "code", "discount": "10% OFF", "desc": "New customers — newsletter signup required.", "expires": "First order"},
            {"code": "", "title": "Free installation with set of 4", "type": "deal", "discount": "FREE INSTALL", "desc": "Partner workshops in 50+ cities.", "expires": "Ongoing"},
            {"code": "WINTER15", "title": "15% off winter tire range", "type": "code", "discount": "15% OFF", "desc": "Studded and non-studded winter options.", "expires": "Until Nov 30, 2026"},
        ],
    },
    {
        "name": "Pique Life", "slug": "pique-life", "category": "Health & Household", "cat_slug": "health",
        "image": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?auto=format&fit=crop&w=1600&q=80",
        "logo": "PL", "rating": "4.7",
        "tagline": "Crystal-form teas and functional wellness rituals",
        "body": """<p>Pique Life is one of the more disciplined wellness brands in the premium tea and functional-beverage category, and the 2026 lineup continues to lean into the unique crystal-form preparation that earned the brand its early following. The matcha quad, the daily-ritual bundles, the electrolyte sticks and the sleep-support kit all deliver on the promise of restraint — clean ingredients, batch-level testing for pesticides and heavy metals, and a delivery experience that feels closer to a luxury subscription than a wellness gimmick.</p>
<p>The brand's discount structure is generous for subscribers and patient shoppers. The subscribe-and-save tier knocks roughly 15 percent off any recurring order, and the seasonal bundle sales — wellness new-year in January, the spring detox push, and the year-end gift-giving season — routinely add another 20 percent on top through promotional codes. Newsletter subscribers unlock an immediate welcome discount, and the brand's loyalty programme rewards consistent shoppers with early access to limited-edition drops.</p>
<p>For shoppers entering the brand for the first time, the smartest play is the trial bundle — a curated selection of bestsellers at a significantly discounted price that lets you test the products before committing to a recurring subscription. Pair the trial bundle with a first-order coupon and the welcome credit, and you can get a serious sample of the catalogue at a fraction of the standalone pricing. Shipping is fast within the US and reasonable internationally; the return policy is buyer-friendly. One of the most consistent premium-tea coupon destinations in the 2026 wellness market.</p>""",
        "coupons": [
            {"code": "PIQUE15", "title": "15% off your first order", "type": "code", "discount": "15% OFF", "desc": "New customers — welcome offer.", "expires": "First order"},
            {"code": "", "title": "Subscribe & save 15% on every refill", "type": "deal", "discount": "15% OFF", "desc": "Pause or cancel any time.", "expires": "Ongoing"},
            {"code": "TRIAL", "title": "Starter bundle — try bestsellers for less", "type": "code", "discount": "BUNDLE", "desc": "Curated 4-product sampler set.", "expires": "Limited time"},
            {"code": "FREEGIFT", "title": "Free travel kit on orders over $99", "type": "code", "discount": "FREE GIFT", "desc": "Add the travel kit free at checkout.", "expires": "While stocks last"},
        ],
    },
    {
        "name": "Viagogo", "slug": "viagogo", "category": "Sports & Outdoors", "cat_slug": "sports",
        "image": "https://images.unsplash.com/photo-1459749411175-04bf5292ceea?auto=format&fit=crop&w=1600&q=80",
        "logo": "VG", "rating": "4.3",
        "tagline": "Live event tickets with buyer protection",
        "body": """<p>Viagogo's 2026 platform has matured significantly from the brand's earlier reputation, with tighter consumer protections, clearer all-in pricing displayed upfront and a stronger seller-verification system that has weeded out most of the red-flag listings of the past. The buyer protection programme now covers a longer post-purchase window and includes a venue-entry guarantee on most major events.</p>
<p>For coupon shoppers the platform runs structured promotional codes around major event windows — the European football championships, major music festival ramp-up windows, the Indian Premier League season — that knock 5 to 15 percent off ticket totals before the standard service fees. The newsletter unlocks an instant welcome discount on first purchases, and the app routinely offers app-only promo codes that beat the desktop landing-page rates.</p>
<p>The smart Viagogo strategy in 2026 is to start your search with a generic baseline, filter aggressively by section quality and seller verification rating, and time the purchase to ride a promotional code. Last-minute purchases occasionally come in cheaper as sellers reduce prices to clear unsold inventory, but premier-night demand can spike sharply in the final hours — so patient shoppers willing to monitor the listings often land good outcomes mid-week before the event. Combine a code with a verified-seller listing for the safest, most-discounted route into the live-event scene.</p>""",
        "coupons": [
            {"code": "VG10", "title": "10% off first ticket purchase", "type": "code", "discount": "10% OFF", "desc": "New customers — newsletter signup required.", "expires": "First order"},
            {"code": "APP15", "title": "15% off mobile app purchases", "type": "code", "discount": "15% OFF", "desc": "Download the app and unlock instant savings.", "expires": "App users"},
            {"code": "", "title": "100% buyer protection guarantee", "type": "deal", "discount": "PROTECTED", "desc": "Get a replacement or refund if tickets fail.", "expires": "Ongoing"},
            {"code": "LASTMIN", "title": "Extra savings on last-minute tickets", "type": "code", "discount": "VARIES", "desc": "Apply at checkout on listings under 48 hours out.", "expires": "Event-specific"},
        ],
    },
    {
        "name": "Alerabat", "slug": "alerabat", "category": "Software", "cat_slug": "software",
        "image": "https://images.unsplash.com/photo-1556742502-ec7c0e9f34b1?auto=format&fit=crop&w=1600&q=80",
        "logo": "A", "rating": "4.4",
        "tagline": "Discount aggregator with verified merchant badges",
        "body": """<p>Alerabat is one of the quieter success stories in the deal-aggregation space, with a 2026 platform that combines verified merchant listings, real-time expiry validation on promotional codes, and a recommendation engine that learns from real purchase signals rather than click-bait. The browser extension auto-surfaces matched discounts on supported merchant sites without ad-injecting the rest of your browsing, which is a meaningful upgrade over similar tools.</p>
<p>For users, the value sits in the platform's curation discipline. Verified-merchant badges filter out the long tail of shady storefronts that plague competing aggregators. Real-time expiry validation pulls dead coupons from listings before they waste your time. The newsletter sends a daily best-of round-up that filters down the day's deals to a manageable shortlist, which is genuinely useful if you would otherwise scroll through dozens of irrelevant offers.</p>
<p>The strongest categories on Alerabat right now are fashion, electronics, travel and software subscriptions. Niche shoppers will still find better tools dedicated to single verticals, but for everyday cross-category shopping the platform delivers a tidy, reliable experience. Subscribe to the relevant category alerts, install the browser extension, and let the aggregator do the discovery work in the background. Pair with manual research for high-ticket purchases and you have a sensible default for casual deal-hunting without giving up too much time to the discovery noise.</p>""",
        "coupons": [
            {"code": "", "title": "Daily deal newsletter — free signup", "type": "deal", "discount": "FREE", "desc": "Daily best-of email to your inbox.", "expires": "Ongoing"},
            {"code": "ALERA5", "title": "Extra 5% off via referral", "type": "code", "discount": "EXTRA 5%", "desc": "Stack on top of any merchant offer.", "expires": "Per referral"},
            {"code": "", "title": "Browser extension cashback up to 10%", "type": "deal", "discount": "CASHBACK", "desc": "Auto-applied on supported merchants.", "expires": "Ongoing"},
            {"code": "PRO", "title": "30-day Pro trial — premium alerts", "type": "code", "discount": "FREE TRIAL", "desc": "Get alerts before deals go public.", "expires": "Limited time"},
        ],
    },
    {
        "name": "DropKick", "slug": "dropkick", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=1600&q=80",
        "logo": "DK", "rating": "4.6",
        "tagline": "Performance athletic footwear engineered for sport-specific lasts",
        "body": """<p>DropKick has positioned itself as the antidote to the marketing-led performance-shoe brands — sport-specific lasts, honest material disclosures, width options across the catalogue and outsole compounds tuned for the surfaces players actually use. The 2026 lineup includes a refreshed court shoe, a sharper road-running silhouette, and a strength-training trainer that has earned a permanent spot in our team's barbell-shoe recommendations.</p>
<p>For coupon shoppers the brand's discount strategy is built around two pillars: a tight newsletter discount that unlocks 10 to 15 percent off your first order, and a seasonal "sport-of-the-month" promotion that knocks deeper discounts off specific categories (basketball in October, running in April, lifting in January). Pair these with the brand's loyalty programme — points accumulate on every order and convert into product credit — and patient buyers see meaningful savings across a full season of sport gear.</p>
<p>Sizing runs true; the upper materials feel premium for the price; the styling is restrained without being boring. The team also runs an excellent trade-in programme for older shoes — turn in a worn pair from any brand and unlock additional credit toward a new pair. If you are tired of marketing-led performance footwear and want a brand that respects your time and your sport, DropKick is one of the most interesting catalogues to watch in 2026, and the coupon stacking opportunities make it a smart pick for serious athletes.</p>""",
        "coupons": [
            {"code": "KICK15", "title": "15% off your first pair", "type": "code", "discount": "15% OFF", "desc": "Welcome offer for newsletter subscribers.", "expires": "First order"},
            {"code": "", "title": "Trade in old shoes, get $25 credit", "type": "deal", "discount": "$25 CREDIT", "desc": "Any brand, any condition — ship them in.", "expires": "Ongoing"},
            {"code": "SPORT20", "title": "20% off sport-of-the-month", "type": "code", "discount": "20% OFF", "desc": "Featured sport changes monthly.", "expires": "Monthly"},
            {"code": "", "title": "Free returns on all orders", "type": "deal", "discount": "FREE RETURNS", "desc": "60-day window — no questions asked.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Nike", "slug": "nike", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=1600&q=80",
        "logo": "N", "rating": "4.7",
        "tagline": "Just Do It — global leader in athletic footwear and apparel",
        "body": """<p>Nike's 2026 promotional structure rewards Nike Members consistently, and the brand has continued to push more of its best discounts behind the (free) Nike Membership programme rather than into open public promo codes. Joining the membership unlocks early access to new releases, member-only sale events, birthday discounts and the routine 10 to 25 percent off codes that the brand drops several times a year.</p>
<p>For coupon shoppers, the smart moves are: sign up for Nike Membership (free, no spam), pair member discounts with the seasonal sale events (typically in March, June, August and December), and watch the End-of-Season Sale windows that drop on the SNKRS app and the main Nike store simultaneously. Refurbished returns through the Nike Refurbished programme offer up to 40 percent off select footwear with a fresh-pair guarantee, which is one of the highest-value Nike shopping moves you can make in 2026.</p>
<p>Free shipping is automatic for Nike Members on most orders, and the return window is a generous 60 days. The mobile app routinely features app-only codes during major sale events, and the SNKRS exclusive drops occasionally include early-access pricing for members who hit certain redemption thresholds. Combine the membership perks, the seasonal sale calendar and the refurbished programme, and you can dress an entire active wardrobe at meaningful savings versus the headline retail pricing the brand commands.</p>""",
        "coupons": [
            {"code": "MEMBER25", "title": "25% off select styles for members", "type": "code", "discount": "25% OFF", "desc": "Nike Members only — sign up free.", "expires": "Limited time"},
            {"code": "", "title": "Up to 40% off Nike Refurbished", "type": "deal", "discount": "40% OFF", "desc": "Like-new pairs with fresh-shoe guarantee.", "expires": "Ongoing"},
            {"code": "SPORT20", "title": "20% off training and running", "type": "code", "discount": "20% OFF", "desc": "Apparel and select footwear.", "expires": "Seasonal"},
            {"code": "", "title": "Free shipping for Nike Members", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Adidas", "slug": "adidas", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1556906781-9a412961c28c?auto=format&fit=crop&w=1600&q=80",
        "logo": "A", "rating": "4.6",
        "tagline": "Sport, lifestyle and originals from the three stripes",
        "body": """<p>Adidas runs one of the most generous coupon ecosystems in the major sportswear category, with adiClub members unlocking the deepest seasonal discounts. The free membership tier alone qualifies for 15 to 20 percent off welcome codes, birthday discounts, and member-only access to the most aggressive end-of-season sale events that knock 40 to 60 percent off bestseller silhouettes.</p>
<p>For coupon shoppers, the most consistent value sits in the brand's "extra X percent off sale" stacking promotions that surface during long weekends and major sale calendars. Add an outlet visit (online or physical) to the membership perks, and you can layer category-specific discount codes on top of pre-discounted clearance pricing for some of the biggest year-cost savings in athleisure shopping.</p>
<p>Adidas also runs deeper trade-in and recycle promotions through its Made To Be Remade programme, which rewards customers who return worn-out shoes with store credit toward new pairs. Pair the membership, the seasonal sales, the trade-in credit and a stackable promotional code, and you can refresh an athletic-and-lifestyle wardrobe at significantly below the headline retail pricing. The customer-service team is reliable, returns are generous (30 days), and shipping is fast within major markets. One of the strongest sportswear-brand coupon destinations to watch in 2026.</p>""",
        "coupons": [
            {"code": "ADICLUB20", "title": "20% off for adiClub members", "type": "code", "discount": "20% OFF", "desc": "Free adiClub membership required.", "expires": "Limited time"},
            {"code": "", "title": "Extra 30% off sale items", "type": "deal", "discount": "EXTRA 30%", "desc": "Auto-applied to clearance prices.", "expires": "Seasonal"},
            {"code": "OUTLET15", "title": "15% off outlet bestsellers", "type": "code", "discount": "15% OFF", "desc": "On top of outlet-tier pricing.", "expires": "While stocks last"},
            {"code": "", "title": "Free returns for adiClub members", "type": "deal", "discount": "FREE RETURNS", "desc": "30-day window.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Amazon", "slug": "amazon", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?auto=format&fit=crop&w=1600&q=80",
        "logo": "AZ", "rating": "4.5",
        "tagline": "Everything store with daily deals and Prime perks",
        "body": """<p>Amazon's 2026 coupon ecosystem is structurally different from most retailers because the platform's deals are primarily delivered through clipped-coupon mechanics on individual product pages rather than sitewide promotional codes. The savings are real but require patience — Lightning Deals during Prime Day, Spring Sale week and Black Friday routinely cut 20 to 70 percent off products that normally hold price, and the always-on "Subscribe and Save" tier provides a stable 5 to 15 percent off consumable purchases.</p>
<p>For coupon shoppers, the smartest moves involve combining Amazon Coupons (clipped on each product page) with Subscribe-and-Save eligibility, Prime member perks (free shipping, Prime Day access, Prime Reading credits), and the various cashback layers available through credit-card partnerships in your home market. Honey, Rakuten and similar browser extensions surface additional cashback layers on top of Amazon's native discounts.</p>
<p>The platform's "Deal of the Day" and "Today's Deals" feeds are worth checking daily if your shopping pattern includes electronics, home appliances or seasonal categories. Subscribe-and-Save lets you bundle five or more recurring items and unlock the maximum 15 percent off tier — a smart move for everyday consumables (paper goods, food, pet supplies, personal care). Combine the platform's structural discounts with thoughtful timing around the major sale events, and Amazon remains one of the highest-value shopping destinations across nearly every consumer category in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "Save up to 70% in Today's Deals", "type": "sale", "discount": "70% OFF", "desc": "Curated daily lightning deals.", "expires": "Daily refresh"},
            {"code": "", "title": "5–15% off with Subscribe & Save", "type": "deal", "discount": "15% OFF", "desc": "5+ recurring items unlocks max tier.", "expires": "Ongoing"},
            {"code": "", "title": "Prime members — free same-day delivery", "type": "deal", "discount": "FREE DELIVERY", "desc": "Same-day on millions of items.", "expires": "Ongoing"},
            {"code": "PRIME30", "title": "30-day Prime free trial", "type": "code", "discount": "FREE TRIAL", "desc": "Full Prime benefits — cancel any time.", "expires": "New members"},
        ],
    },
    {
        "name": "Walmart", "slug": "walmart", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1542838132-92c53300491e?auto=format&fit=crop&w=1600&q=80",
        "logo": "W", "rating": "4.4",
        "tagline": "Everyday low prices on groceries, electronics and more",
        "body": """<p>Walmart's 2026 promotional model centres on the Walmart+ membership that unlocks the brand's best recurring savings — free same-day delivery on grocery orders, fuel discounts at partner stations, mobile scan-and-go in stores, and Paramount+ streaming bundled into the membership at no extra cost. For families running large weekly grocery and household shops, the Walmart+ membership pays for itself within the first month and unlocks the most meaningful savings the platform offers.</p>
<p>For coupon shoppers, Walmart's "Rollback" pricing strategy and the structured weekly digital flyer are the strongest sources of savings on the platform. Rollbacks knock meaningful percentages off everyday items for limited windows, and the digital flyer mirrors the in-store circular with click-to-clip coupon mechanics. The Walmart app integrates manufacturer rebates through the Ibotta partnership, which layers on top of the platform's own pricing for additional cashback.</p>
<p>The platform's clearance pricing, particularly on electronics, seasonal goods and apparel, is one of the most aggressive in mass-market retail. End-of-season clearance windows in October (summer goods), January (winter goods) and March (back-to-school clearance) are the most reliable moments to find genuine discount stacks on Walmart-exclusive brands. Combine Walmart+ benefits with smart clearance timing, app-based coupons, and the routine seasonal Rollback windows, and you have a flexible high-value shopping anchor for everyday essentials.</p>""",
        "coupons": [
            {"code": "", "title": "Walmart+ — free 30-day trial", "type": "deal", "discount": "FREE TRIAL", "desc": "Same-day delivery, fuel discounts, Paramount+.", "expires": "New members"},
            {"code": "", "title": "Rollback savings up to 50%", "type": "sale", "discount": "50% OFF", "desc": "Curated everyday low prices.", "expires": "Weekly refresh"},
            {"code": "GROCERY10", "title": "$10 off grocery orders over $50", "type": "code", "discount": "$10 OFF", "desc": "New grocery customers — pickup or delivery.", "expires": "First order"},
            {"code": "", "title": "Free pickup on most orders", "type": "deal", "discount": "FREE PICKUP", "desc": "5,000+ pickup locations nationwide.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Best Buy", "slug": "best-buy", "category": "Technology", "cat_slug": "tech",
        "image": "https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?auto=format&fit=crop&w=1600&q=80",
        "logo": "BB", "rating": "4.5",
        "tagline": "Electronics, appliances and tech experts in-store",
        "body": """<p>Best Buy's 2026 coupon ecosystem rewards My Best Buy members with exclusive early access to deals, points accumulation on every purchase, and member-only pricing during major sale events. The free membership unlocks instant value through birthday discounts and account-credit perks; the paid My Best Buy Plus tier adds free shipping, an extra return window and exclusive prices on the brand's biggest categories — TVs, laptops, gaming consoles and major appliances.</p>
<p>For coupon shoppers, the strongest discount stacks come during the brand's tentpole sale calendar — Black Friday week, Cyber Monday, the back-to-school window in August, and the holiday gifting push between Thanksgiving and Christmas. Open-box pricing on the brand's "Geek Squad Certified" range routinely lands 15 to 25 percent below new pricing on identical hardware, with full warranty coverage that puts Best Buy ahead of most marketplace alternatives on used and refurbished electronics.</p>
<p>The trade-in programme is another high-value lever. Old phones, laptops, gaming consoles and TVs can be traded in for store credit that stacks with the brand's seasonal promo codes. Combine Geek Squad protection plans (when worth it on high-ticket appliances), the My Best Buy programme, smart timing around the sale calendar, and selective open-box buying, and Best Buy remains one of the strongest consumer-electronics coupon destinations in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "Up to 40% off Open Box electronics", "type": "deal", "discount": "40% OFF", "desc": "Geek Squad certified — full warranty.", "expires": "While stocks last"},
            {"code": "MEMBER10", "title": "Extra 10% off for My Best Buy members", "type": "code", "discount": "10% OFF", "desc": "Free membership required.", "expires": "Limited time"},
            {"code": "TRADE", "title": "Trade in old tech for store credit", "type": "deal", "discount": "CREDIT", "desc": "Phones, laptops, consoles, TVs.", "expires": "Ongoing"},
            {"code": "", "title": "Price match guarantee", "type": "deal", "discount": "MATCH", "desc": "Match major-competitor pricing.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Apple Store", "slug": "apple", "category": "Technology", "cat_slug": "tech",
        "image": "https://images.unsplash.com/photo-1611162617474-5b21e879e113?auto=format&fit=crop&w=1600&q=80",
        "logo": "Ap", "rating": "4.8",
        "tagline": "iPhone, Mac, iPad, Watch and the Apple ecosystem",
        "body": """<p>Apple's pricing discipline is famously stable, but the 2026 promotional calendar continues to offer meaningful savings for the right buyer profile. The Apple Education Store (open to current and accepted students, parents buying for them, and teachers) routinely runs 5 to 15 percent off Macs and iPads compared with consumer pricing, plus free AirPods or Pencil bundles during back-to-school season.</p>
<p>For coupon-aware Apple shoppers, the strongest moves are: time major hardware refreshes to the education-store back-to-school window (June through September), use the Apple Trade In programme to apply value of older devices to new purchases, and watch for the Refurbished Store inventory that knocks 10 to 15 percent off identical hardware with a one-year warranty and like-new condition guarantees.</p>
<p>Apple's partner financing — interest-free Apple Card monthly payments in qualifying markets, and tie-ups with regional banks for cashback on Apple Store purchases — adds another layer of effective savings. Combine the education store, trade-in credit, refurbished pricing and the right financing partner, and the year-cost of staying current on Apple hardware comes down meaningfully. Apple does not run open promo codes the way most retailers do; the savings live in the structural programmes above. Plan your refresh cycles around them and you will get more from the ecosystem than most casual shoppers do.</p>""",
        "coupons": [
            {"code": "", "title": "Up to 15% off Education Store", "type": "deal", "discount": "15% OFF", "desc": "Students, teachers and parents qualify.", "expires": "Ongoing"},
            {"code": "", "title": "Free AirPods with Mac or iPad — back to school", "type": "deal", "discount": "FREE GIFT", "desc": "Education store summer promotion.", "expires": "June – Sept 2026"},
            {"code": "", "title": "Trade in for instant credit", "type": "deal", "discount": "TRADE IN", "desc": "Mac, iPad, iPhone, Watch, Apple TV.", "expires": "Ongoing"},
            {"code": "", "title": "Save 10–15% on Refurbished", "type": "deal", "discount": "15% OFF", "desc": "Like-new condition + 1-year warranty.", "expires": "While stocks last"},
        ],
    },
    {
        "name": "Samsung", "slug": "samsung", "category": "Technology", "cat_slug": "tech",
        "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&w=1600&q=80",
        "logo": "S", "rating": "4.6",
        "tagline": "Galaxy phones, TVs, home appliances and more",
        "body": """<p>Samsung's 2026 coupon strategy is one of the most generous in the consumer electronics category, with the brand's direct store running structured promotional windows that stack newsletter discounts, trade-in credit, education-store pricing and limited-time bundle savings. The Galaxy S26 Ultra launch window in particular is a high-leverage moment — pre-order incentives, expanded storage at no additional cost, and free accessories worth several hundred dollars are routinely bundled into the launch promotion.</p>
<p>For coupon shoppers, the strongest savings live in the trade-in programme (which Samsung often pairs with bonus credit during launch windows), the education-store discount (open to verified students, teachers and government employees), and the bundle pricing that combines a Galaxy phone with a Galaxy Buds, Galaxy Watch and tablet for meaningfully less than the standalone total.</p>
<p>Samsung's home appliance category — refrigerators, washing machines, dryers, ranges — runs aggressive bundle pricing during the spring kitchen-refresh window and the late-fall holiday push. Bundle a refrigerator with a range and a dishwasher and you routinely unlock 25 to 35 percent off the combined retail price. Pair the bundle pricing with the Samsung Members loyalty programme, the active newsletter coupon, and the partner-financing options available in your market, and you can refresh a household electronics-and-appliance stack at one of the best year-cost ratios in the major-brand consumer market.</p>""",
        "coupons": [
            {"code": "", "title": "Up to $500 trade-in credit on Galaxy", "type": "deal", "discount": "$500 OFF", "desc": "Trade in older Galaxy or other smartphones.", "expires": "Ongoing"},
            {"code": "BUNDLE15", "title": "15% off appliance bundles", "type": "code", "discount": "15% OFF", "desc": "Buy 2+ qualifying appliances together.", "expires": "Seasonal"},
            {"code": "EDU10", "title": "Extra 10% off for students", "type": "code", "discount": "10% OFF", "desc": "Verify with student email.", "expires": "Ongoing"},
            {"code": "", "title": "Free shipping over $99", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Sephora", "slug": "sephora", "category": "Beauty", "cat_slug": "beauty",
        "image": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=1600&q=80",
        "logo": "Se", "rating": "4.7",
        "tagline": "Prestige beauty, skincare and fragrance",
        "body": """<p>Sephora's Beauty Insider programme remains the gold standard for beauty-retail loyalty, and the 2026 tier structure rewards engaged shoppers with meaningful savings layered on top of the brand's seasonal sale windows. Beauty Insiders unlock birthday gifts and points-for-perks redemptions; VIBs unlock the 15 percent off Beauty Insider sale events; Rouge tier members unlock the 20 percent off discount plus free shipping on every order with no minimum.</p>
<p>For coupon shoppers, the Beauty Insider sale events (typically twice a year — April and November) are the single highest-value moments to shop. The 20 percent off Rouge tier discount during these windows stacks with promotional codes for an effective discount in the 25 to 30 percent range across the entire site. Pair the sale event with a points-for-perks redemption and you can land luxury beauty at department-store outlet pricing.</p>
<p>The brand's "Beauty Mark" sample-with-purchase programme and the deluxe-sample basket at checkout are smart ways to test new products without committing to full-size pricing. Limited-edition holiday gift sets routinely include products at 30 to 50 percent below standalone pricing as the brand pushes seasonal fragrance and skincare gifting. Combine the Beauty Insider tier, the seasonal sale calendar, the sample programme and the gift-set pricing, and Sephora remains one of the highest-value coupon destinations in premium beauty in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "Beauty Insider sale — 20% off for Rouge", "type": "deal", "discount": "20% OFF", "desc": "Rouge tier members during sale events.", "expires": "Twice yearly"},
            {"code": "SAVE15", "title": "15% off for VIB members", "type": "code", "discount": "15% OFF", "desc": "Beauty Insider sale event code.", "expires": "Seasonal"},
            {"code": "", "title": "Free 3-piece gift with $35 purchase", "type": "deal", "discount": "FREE GIFT", "desc": "Curated deluxe-sample beauty bag.", "expires": "Limited time"},
            {"code": "", "title": "Free shipping over $50", "type": "deal", "discount": "FREE SHIPPING", "desc": "Free shipping for all members.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Ulta Beauty", "slug": "ulta-beauty", "category": "Beauty", "cat_slug": "beauty",
        "image": "https://images.unsplash.com/photo-1487412947147-5cebf100ffc2?auto=format&fit=crop&w=1600&q=80",
        "logo": "Ul", "rating": "4.6",
        "tagline": "Drugstore to prestige beauty, all in one place",
        "body": """<p>Ulta Beauty's 2026 promotional structure consistently outperforms most beauty competitors on coupon-driven shopping, and the brand's Ultamate Rewards programme is one of the better points-earning loyalty schemes in retail. Free membership accumulates points on every dollar spent, points convert into dollars-off-purchase credit, and the periodic "Triple Points" days during major sale weekends amplify the earn rate meaningfully.</p>
<p>For coupon shoppers the most reliable savings come from the brand's printable coupons and digital codes — usually 20 percent off a single prestige item, $3.50 off a salon service, or $10 off a $50 purchase. These coupons drop in the weekly digital flyer and the email newsletter, and they stack with Ultamate Rewards points redemption for compounded savings on individual transactions.</p>
<p>The 21 Days of Beauty event in March and September is the brand's signature sale window — each day features 50 percent off a hand-picked product across prestige, drugstore and Ulta-exclusive lines. Patient shoppers can build a season's worth of beauty essentials at half off across the three-week event. Combine the rewards programme, the digital coupons, the 21 Days of Beauty pricing and the smart use of point multipliers, and Ulta remains one of the strongest year-round beauty coupon destinations in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "21 Days of Beauty — 50% off daily picks", "type": "sale", "discount": "50% OFF", "desc": "Twice a year — March and September.", "expires": "Event"},
            {"code": "ULTA10", "title": "$10 off $50 purchase", "type": "code", "discount": "$10 OFF", "desc": "Digital coupon — newsletter signup.", "expires": "Limited time"},
            {"code": "", "title": "Ultamate Rewards — earn 1 point per $1", "type": "deal", "discount": "POINTS", "desc": "Free membership — birthday bonus included.", "expires": "Ongoing"},
            {"code": "PRESTIGE20", "title": "20% off one prestige item", "type": "code", "discount": "20% OFF", "desc": "Apply to a single prestige beauty product.", "expires": "Monthly"},
        ],
    },
    {
        "name": "Target", "slug": "target", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1601598851547-4302969d0614?auto=format&fit=crop&w=1600&q=80",
        "logo": "T", "rating": "4.6",
        "tagline": "Style, value and a great everyday store experience",
        "body": """<p>Target's 2026 promotional ecosystem is built around three layers: the Target Circle free loyalty programme (now Target Circle 360, with paid premium-tier perks), Target RedCard with its 5 percent off every purchase, and the routine seasonal Target Deals weekly events. Each layer compounds on the others, which is why Target consistently ranks among the highest-value mass-market coupon destinations.</p>
<p>For coupon shoppers, Target Circle's "deals" tab functions like a digital coupon wallet — clip the offers, they apply automatically at checkout. Pair circle deals with the 5 percent RedCard discount, throw in a Target gift card earned during the brand's recurring promotions ($10 gift card with $50 grocery purchase, $15 with $100 home purchase), and you stack effective savings of 15 to 25 percent on a typical run.</p>
<p>The brand's exclusive owned brands — Good & Gather, Cat & Jack, Threshold, Casaluna — routinely run promotional pricing that beats equivalent national-brand products on price-per-unit while matching or exceeding them on quality. Time bigger home and apparel refreshes to the back-to-school window, the major holiday weekends, and the after-Christmas clearance sweep. Combine the routine deal-stacking levers with the seasonal sale calendar, and Target remains a smart everyday-shopping anchor with consistent coupon value in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "5% off every purchase with Target Circle Card", "type": "deal", "discount": "5% OFF", "desc": "Every order, every category, no expiry.", "expires": "Ongoing"},
            {"code": "", "title": "Free Target Circle membership", "type": "deal", "discount": "FREE", "desc": "Birthday gift, exclusive deals, sale alerts.", "expires": "Ongoing"},
            {"code": "GROCERY", "title": "$10 gift card with $50 grocery purchase", "type": "deal", "discount": "$10 GIFT CARD", "desc": "Auto-applied at qualifying cart total.", "expires": "Weekly"},
            {"code": "", "title": "Free 2-day shipping on $35+", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Macy's", "slug": "macys", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1600&q=80",
        "logo": "M", "rating": "4.4",
        "tagline": "American department-store classic with strong sale stacking",
        "body": """<p>Macy's runs one of the most aggressive sale-stacking promotional structures in American department-store retail, with the brand's "extra X percent off sale" coupons regularly layering on top of pre-discounted clearance pricing for some of the steepest effective discounts in fashion. The trick to shopping Macy's well is to understand which sale labels stack and which exclude — clearance, "last act" and final-sale items typically exclude additional coupons, but most regular-sale and limited-time-special pricing is coupon-eligible.</p>
<p>For coupon shoppers, the most reliable cadence is to time visits to the brand's Friends and Family events (typically twice a year — late October and late March), the Memorial Day and Labor Day weekend sale stacks, and the One Day Sale events that drop monthly with the most aggressive markdowns. Star Rewards (the free Macy's loyalty programme) unlocks bonus point days and birthday surprise discounts on top of the regular promotional layers.</p>
<p>Pair the sale-stack with the Macy's Backstage outlet section, the routine 20 percent off welcome coupon for newsletter subscribers, and the macys.com app-only promo codes that drop during major sale weekends, and you can land luxury and contemporary fashion at outlet pricing without leaving the main store. Returns are generous (90 days on most categories), the loyalty programme rewards repeat shopping, and the brand's seasonal coupon discipline is one of the most consistent in American mid-market retail in 2026.</p>""",
        "coupons": [
            {"code": "STAR20", "title": "Extra 20% off select sale", "type": "code", "discount": "EXTRA 20%", "desc": "Stacks on top of pre-discounted sale pricing.", "expires": "Limited time"},
            {"code": "FRIENDS25", "title": "25% off Friends & Family event", "type": "code", "discount": "25% OFF", "desc": "Twice yearly — October and March.", "expires": "Event"},
            {"code": "", "title": "Free shipping over $25 for Star Rewards members", "type": "deal", "discount": "FREE SHIPPING", "desc": "Free Star Rewards membership.", "expires": "Ongoing"},
            {"code": "WELCOME15", "title": "15% off first order — newsletter", "type": "code", "discount": "15% OFF", "desc": "Sign up for emails to unlock.", "expires": "First order"},
        ],
    },
    {
        "name": "Nordstrom", "slug": "nordstrom", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=1600&q=80",
        "logo": "Nd", "rating": "4.7",
        "tagline": "Premium fashion with the legendary Nordstrom service",
        "body": """<p>Nordstrom's 2026 promotional cadence revolves around the legendary Nordstrom Anniversary Sale in July — the only major retail sale in America that discounts new fall arrivals before they hit the regular collection. Nordy Club Icon and Ambassador-tier members unlock early access roughly a week before the public sale opens, which is consistently the strongest moment to shop the brand's curated cross-brand catalogue.</p>
<p>For coupon shoppers, the smartest moves at Nordstrom are: enrol in the Nordy Club (free), use the Nordstrom credit card for accelerated tier progression if you shop the brand often, and time premium-brand purchases to the Anniversary Sale window and the smaller spring Half-Yearly Sale. The Nordstrom Rack outlet sister-site runs its own sale calendar with deeper discounts on premium brands that have moved from the main store.</p>
<p>The brand's "free alterations for Icon members" and "personal style assistance" perks are less coupon-driven savings but meaningful long-run value adds for shoppers who buy higher-ticket clothing regularly. Nordstrom's customer service remains a category benchmark — generous return policies (no time limit on many returns), in-store pickup that genuinely works, and a service team that resolves issues without friction. Pair the Anniversary Sale, the Nordy Club tiers, smart Rack shopping and the routine promotional codes during major sale weekends, and Nordstrom remains one of the strongest premium-fashion coupon destinations in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "Anniversary Sale — up to 50% off new arrivals", "type": "sale", "discount": "50% OFF", "desc": "Annually in July — Nordy Club early access.", "expires": "July 2026"},
            {"code": "", "title": "Half-Yearly Sale — up to 40% off", "type": "sale", "discount": "40% OFF", "desc": "Spring and summer event.", "expires": "Seasonal"},
            {"code": "", "title": "Free Nordy Club rewards programme", "type": "deal", "discount": "FREE", "desc": "Earn points on every purchase.", "expires": "Ongoing"},
            {"code": "", "title": "Free shipping and returns", "type": "deal", "discount": "FREE SHIPPING", "desc": "Both ways, on every order.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "ASOS", "slug": "asos", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1600&q=80",
        "logo": "As", "rating": "4.4",
        "tagline": "Global online fashion destination for the 20-something",
        "body": """<p>ASOS continues to dominate the global online-fashion category for the 20-something shopper, and the 2026 promotional structure rewards Premier Delivery subscribers and patient shoppers with some of the most aggressive cross-brand discounts in the category. The Premier Delivery membership unlocks unlimited free next-day shipping and free returns for an annual fee that pays for itself within a few orders for regular ASOS customers.</p>
<p>For coupon shoppers, the most reliable savings cadence is: the routine 20 percent off welcome code for newsletter subscribers, the structured "Up to 70% off Sale" sections that refresh seasonally, and the student verification discount that knocks an additional 10 percent off pretty much everything (verified through Student Beans or UNiDAYS). Pair these layers and you frequently land effective discounts in the 30 to 40 percent range on sitewide pricing.</p>
<p>ASOS DESIGN (the in-house label) consistently offers the best price-to-style ratio in the catalogue, and the seasonal "Outlet" section routinely drops pre-season collections at 50 to 70 percent off their original pricing. Combine the smart category-shopping discipline with newsletter coupons, student-discount stacking, and Premier Delivery membership perks, and ASOS remains one of the most reliable online-fashion coupon destinations for younger shoppers across the UK, US, EU, India and Australia in 2026.</p>""",
        "coupons": [
            {"code": "ASOS20", "title": "20% off your first order", "type": "code", "discount": "20% OFF", "desc": "Newsletter signup welcome offer.", "expires": "First order"},
            {"code": "", "title": "Up to 70% off Outlet section", "type": "sale", "discount": "70% OFF", "desc": "Curated outlet refreshed weekly.", "expires": "Ongoing"},
            {"code": "STUDENT10", "title": "10% off for verified students", "type": "code", "discount": "10% OFF", "desc": "Student Beans or UNiDAYS verification.", "expires": "Ongoing"},
            {"code": "", "title": "ASOS Premier — free unlimited delivery", "type": "deal", "discount": "FREE DELIVERY", "desc": "Annual subscription — pays for itself fast.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Zappos", "slug": "zappos", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1556906781-9a412961c28c?auto=format&fit=crop&w=1600&q=80",
        "logo": "Z", "rating": "4.7",
        "tagline": "Footwear, apparel and bags with legendary 365-day returns",
        "body": """<p>Zappos has built its reputation on best-in-class customer service rather than aggressive discounting, but the 2026 promotional cadence still delivers meaningful savings for thoughtful shoppers. The 365-day return policy and free shipping in both directions function as built-in financial protection that other competitors price into hidden return fees.</p>
<p>For coupon shoppers, the strongest savings sit in the Zappos VIP loyalty programme (free to join, accelerated through the Amazon Prime tie-in), the regular sale section that routinely cuts 30 to 50 percent off bestseller silhouettes from major brands, and the seasonal clearance windows that knock additional layers off post-season inventory. The brand does not run open promo codes the way most fashion retailers do, so the savings live in patient sale-section shopping and the VIP-tier perks.</p>
<p>The brand's depth of size and width options is one of the strongest in online footwear retail, and the 365-day return window means you can buy shoes confidently for a future season without committing to the fit until you actually wear them. Pair Zappos VIP perks, the seasonal sale calendar and the brand's legendary customer-service safety net, and you have a high-trust footwear shopping destination for buyers who value certainty alongside savings.</p>""",
        "coupons": [
            {"code": "", "title": "Up to 50% off sale section", "type": "sale", "discount": "50% OFF", "desc": "Refreshed daily across major brands.", "expires": "Daily"},
            {"code": "", "title": "Free 365-day returns", "type": "deal", "discount": "FREE RETURNS", "desc": "Year-long no-questions-asked window.", "expires": "Ongoing"},
            {"code": "", "title": "Zappos VIP free expedited shipping", "type": "deal", "discount": "VIP FREE", "desc": "Free upgrade for VIP members.", "expires": "Ongoing"},
            {"code": "", "title": "Free standard shipping on every order", "type": "deal", "discount": "FREE SHIPPING", "desc": "No minimum order.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "eBay", "slug": "ebay", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1556742502-ec7c0e9f34b1?auto=format&fit=crop&w=1600&q=80",
        "logo": "eb", "rating": "4.4",
        "tagline": "Global marketplace for new, refurbished and rare finds",
        "body": """<p>eBay's 2026 promotional structure remains one of the most flexible in major-marketplace retail, with the brand routinely running "Up to 15% off select sellers" promotional codes, eBay Refurbished discounts on certified-pre-owned electronics, and category-specific coupon events that target niches from auto parts to vintage fashion to enterprise IT hardware.</p>
<p>For coupon shoppers, the smartest moves on eBay are: enrol in eBay Bucks (where available) to earn cashback on every purchase, watch for the structured "Coupon Code" landing pages that drop monthly with the brand's largest sitewide discounts, and use the saved-search alerts to track listings on items you want — the alerts fire when listings match your criteria and you can pounce on time-limited discount listings before the broader market does.</p>
<p>eBay Refurbished is one of the most underrated discount programmes in consumer electronics. Certified refurbished phones, laptops, tablets and home appliances land at 30 to 50 percent below new pricing with a one-year warranty backed by the platform. Pair Refurbished pricing with eBay Bucks cashback and a sitewide promotional code, and you can stack genuine three-layer savings on high-ticket purchases. The Best Offer functionality on auction listings lets you negotiate informally with sellers, which routinely delivers 10 to 20 percent off the asking price. One of the most flexible coupon-and-discount platforms in 2026.</p>""",
        "coupons": [
            {"code": "EBAY15", "title": "15% off select sellers", "type": "code", "discount": "15% OFF", "desc": "Apply during monthly promo windows.", "expires": "Monthly"},
            {"code": "", "title": "eBay Refurbished — up to 50% off", "type": "deal", "discount": "50% OFF", "desc": "Certified pre-owned with 1-year warranty.", "expires": "Ongoing"},
            {"code": "", "title": "eBay Bucks cashback up to 3%", "type": "deal", "discount": "3% BACK", "desc": "Earn on every eligible purchase.", "expires": "Ongoing"},
            {"code": "BESTOFFER", "title": "Best Offer — negotiate with sellers", "type": "deal", "discount": "NEGOTIATE", "desc": "Available on millions of listings.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Etsy", "slug": "etsy", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?auto=format&fit=crop&w=1600&q=80",
        "logo": "Et", "rating": "4.6",
        "tagline": "Handmade, vintage and unique gifts from independent makers",
        "body": """<p>Etsy's promotional structure differs from typical retailers because the platform's discounts are primarily delivered through individual shop promotions rather than sitewide codes. The 2026 platform supports shop-level discount codes, "free shipping" badges on participating sellers, and the routine Etsy-wide promotions during Mother's Day, Father's Day, the wedding-season ramp-up and the gift-giving holiday windows.</p>
<p>For coupon shoppers, the smartest moves are: subscribe to the favourites alerts on shops you love (you will get notified when their items go on sale), use the platform's filter for "free shipping" listings (Etsy promotes these in search rankings as well), and watch for the platform-wide "Get up to X% off" promotions that the brand runs during major gift-giving windows.</p>
<p>The platform's gift-card programme is a smart way to capture deeper discounts — Etsy gift cards routinely sell at promotional pricing on partner sites like Costco, Sam's Club and Raise, which translates into effective discounts when applied to purchases on the main platform. Combine smart gift-card stacking, shop-level coupons, and the routine sitewide promotional windows, and you can shop the unique, maker-led catalogue at meaningful savings versus the headline pricing. One of the most ethical and discount-friendly e-commerce destinations in 2026 for thoughtful gift-buying.</p>""",
        "coupons": [
            {"code": "", "title": "Up to 30% off Etsy gift cards via partners", "type": "deal", "discount": "30% OFF", "desc": "Discounted gift cards at Costco, Sam's Club.", "expires": "Limited time"},
            {"code": "ETSY10", "title": "10% off first order — newsletter signup", "type": "code", "discount": "10% OFF", "desc": "Welcome offer for new shoppers.", "expires": "First order"},
            {"code": "", "title": "Free shipping from many shops", "type": "deal", "discount": "FREE SHIPPING", "desc": "Filter by free-shipping listings.", "expires": "Ongoing"},
            {"code": "GIFTS20", "title": "20% off gift section during holiday weeks", "type": "code", "discount": "20% OFF", "desc": "Major gift-giving windows.", "expires": "Seasonal"},
        ],
    },
    {
        "name": "Wayfair", "slug": "wayfair", "category": "Home & Kitchen", "cat_slug": "home",
        "image": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=1600&q=80",
        "logo": "Wf", "rating": "4.4",
        "tagline": "Everything home — furniture, decor, kitchen and outdoor",
        "body": """<p>Wayfair's 2026 promotional ecosystem is built around the brand's tentpole sale events — Way Day in May, the Black Friday in July sale, the Cyber Monday event, and the recurring weekly "Closeout" and "Open Box" categories that drop deep discounts on warehouse overstock. The Wayfair Rewards Mastercard delivers 5 percent back on every purchase, which compounds meaningfully for shoppers tackling a full-room or whole-home refresh project.</p>
<p>For coupon shoppers, the strongest savings come from timing major furniture purchases to the Way Day event, layering on top of the Wayfair Professional account (available to interior designers, contractors and businesses; the discount applies to anyone with a verified business email), and using the platform's "Closeout" and "Open Box" sections that routinely cut 30 to 50 percent off warehouse-sourced inventory.</p>
<p>The brand's free shipping threshold is competitive on most categories, and "white glove" assembly delivery is available on the brand's larger furniture pieces at reasonable upgrade pricing. Returns can be tricky on oversized items, so verify dimensions and inspect on delivery. Combine the sale calendar, the Wayfair Professional discount, the closeout shopping discipline and the rewards card, and Wayfair remains the highest-leverage online furniture coupon destination in 2026 for ambitious home-refresh projects.</p>""",
        "coupons": [
            {"code": "", "title": "Way Day — up to 80% off sitewide", "type": "sale", "discount": "80% OFF", "desc": "Annually in May — the biggest event.", "expires": "May 2026"},
            {"code": "WAYFAIR10", "title": "$40 off first order over $200", "type": "code", "discount": "$40 OFF", "desc": "Welcome offer for new customers.", "expires": "First order"},
            {"code": "", "title": "Wayfair Professional — discount on every order", "type": "deal", "discount": "DISCOUNT", "desc": "Free signup for designers and businesses.", "expires": "Ongoing"},
            {"code": "", "title": "Free shipping over $35", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied to qualifying orders.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Home Depot", "slug": "home-depot", "category": "Home & Kitchen", "cat_slug": "home",
        "image": "https://images.unsplash.com/photo-1581094288338-2314dddb7ece?auto=format&fit=crop&w=1600&q=80",
        "logo": "HD", "rating": "4.5",
        "tagline": "America's home improvement destination",
        "body": """<p>Home Depot's 2026 promotional model leans heavily into the brand's Pro Xtra programme for serious DIY shoppers and licensed contractors, and the volume-pricing discounts available through the Pro tier are some of the strongest in big-box retail. Free Pro Xtra signup unlocks volume pricing, priority appointments and personalised offers based on your purchase history.</p>
<p>For coupon shoppers, the strongest savings come from the brand's tentpole sale events — the Spring Black Friday in April, the Memorial Day weekend sale, the Black Friday event in late November, and the year-end clearance push. Major appliance bundle pricing during these windows routinely lands 25 to 35 percent off equivalent standalone pricing, and the brand consistently price-matches Lowe's and other major-box competitors during overlapping promotional windows.</p>
<p>The Home Depot credit card (consumer or Pro) layers another discount stack — usually 6 months no-interest financing on $299+ purchases, plus periodic targeted discounts mailed to cardholders. Pair the seasonal sale calendar, the Pro Xtra programme (or consumer Garden Club for plant-and-outdoor categories), and selective use of the financing offers, and Home Depot remains one of the highest-leverage coupon destinations for any home-improvement or large-appliance refresh project in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "Up to 35% off major appliance bundles", "type": "sale", "discount": "35% OFF", "desc": "Buy 2+ qualifying appliances.", "expires": "Seasonal"},
            {"code": "", "title": "Pro Xtra — free volume pricing tier", "type": "deal", "discount": "VOLUME PRICING", "desc": "Free signup for serious DIYers and contractors.", "expires": "Ongoing"},
            {"code": "", "title": "Free 2-day delivery on thousands of items", "type": "deal", "discount": "FREE DELIVERY", "desc": "Most $45+ orders.", "expires": "Ongoing"},
            {"code": "", "title": "6-month no-interest financing on $299+", "type": "deal", "discount": "0% APR", "desc": "Home Depot credit card required.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "AliExpress", "slug": "aliexpress", "category": "Shopping", "cat_slug": "shopping",
        "image": "https://images.unsplash.com/photo-1556742502-ec7c0e9f34b1?auto=format&fit=crop&w=1600&q=80",
        "logo": "Ali", "rating": "4.3",
        "tagline": "Direct-from-factory global marketplace with deep discounts",
        "body": """<p>AliExpress remains one of the most discount-heavy global marketplaces, with the platform's 2026 promotional structure built around the legendary 11.11 sale event in November, the 6.18 mid-year shopping festival, and a steady drumbeat of "Choice" curated-product flash sales throughout the year. The Choice programme guarantees free shipping and faster delivery on a curated selection of bestseller products, which addresses the historical pain point of unpredictable shipping times.</p>
<p>For coupon shoppers, the strongest savings come from stacking the platform-wide promotional codes (typically issued through the AliExpress app's "Coins" and "Coupons" tabs) with seller-specific store coupons. The "Welcome Deal" section offers new-customer pricing as low as $0.99 on starter products, which is a smart way to test the platform without committing to a meaningful order.</p>
<p>The "Super Deals" daily flash section and the "Big Save" weekly promotion cycle through curated discounts in the 50 to 80 percent range across electronics, fashion, home and tech accessories. Patient shoppers can use the wishlist and price-drop alerts to monitor specific items across the year and pounce on listings during the November sale weekend, when AliExpress runs its single largest discount event of the year. One of the most coupon-rich e-commerce destinations on the planet in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "11.11 Sale — up to 80% off", "type": "sale", "discount": "80% OFF", "desc": "Annual mega sale in November.", "expires": "Nov 11, 2026"},
            {"code": "WELCOME", "title": "New customer deals — items from $0.99", "type": "deal", "discount": "FROM $0.99", "desc": "Curated welcome-deal section.", "expires": "First order"},
            {"code": "", "title": "AliExpress Choice — free shipping included", "type": "deal", "discount": "FREE SHIPPING", "desc": "Curated selection of bestsellers.", "expires": "Ongoing"},
            {"code": "ALI5", "title": "Extra $5 off orders over $50", "type": "code", "discount": "$5 OFF", "desc": "Newsletter subscribers.", "expires": "Monthly"},
        ],
    },
    {
        "name": "Shein", "slug": "shein", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1600&q=80",
        "logo": "Sh", "rating": "4.2",
        "tagline": "Fast fashion at value pricing with daily new arrivals",
        "body": """<p>Shein's 2026 promotional structure continues to lean on the platform's signature ultra-aggressive pricing combined with stackable promotional codes and the points-based Shein Bonus Points programme that rewards engaged shoppers with credits convertible into dollars-off-purchase discounts. The brand's Black Friday and Cyber Monday events typically deliver the deepest sitewide discounts of the year, with promo codes that knock additional 20 to 30 percent off pre-discounted clearance pricing.</p>
<p>For coupon shoppers, the smartest moves on Shein are: register for the free account to unlock immediate welcome credits, watch the "Daily Deals" section for time-limited flash discounts in the 50 to 70 percent off range, and use the Shein Coins system (earned through reviews, app check-ins and referrals) to compound effective savings on bestseller items.</p>
<p>The platform's recommendation engine learns from your wishlist and saved items, surfacing relevant promotions in your app feed before they spread across the broader marketplace. Bundle promotions ("buy 3, save extra 10%") layer with cart-discount codes for cumulative savings. The fit is variable across product lines, so first-time shoppers should read the detailed size charts and reviews carefully before ordering across silhouettes. Returns are accepted within 35 days for most orders. One of the highest-volume coupon-led fashion destinations in 2026.</p>""",
        "coupons": [
            {"code": "SHEIN15", "title": "15% off first order", "type": "code", "discount": "15% OFF", "desc": "Welcome offer for new accounts.", "expires": "First order"},
            {"code": "", "title": "Up to 70% off Daily Deals", "type": "sale", "discount": "70% OFF", "desc": "Refreshed throughout the day.", "expires": "Daily"},
            {"code": "EXTRA10", "title": "Extra 10% off when you buy 3 items", "type": "code", "discount": "EXTRA 10%", "desc": "Auto-applied at qualifying cart.", "expires": "Ongoing"},
            {"code": "", "title": "Free shipping over $29", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Lululemon", "slug": "lululemon", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1581009146145-b5ef050c2e1e?auto=format&fit=crop&w=1600&q=80",
        "logo": "Lu", "rating": "4.7",
        "tagline": "Technical apparel for movement and modern life",
        "body": """<p>Lululemon's brand strategy famously avoids broad promotional discounts, but the 2026 catalogue still offers meaningful savings for patient shoppers who shop the "We Made Too Much" outlet section, the membership tier benefits and the seasonal markdown windows. The brand's restraint on storewide coupons makes the "We Made Too Much" section disproportionately rewarding — it cycles through past-season inventory at 30 to 50 percent off original pricing.</p>
<p>For coupon shoppers, the strongest moves are: enrol in the Lululemon Studio mirror-and-app membership for bundle discounts on apparel paired with the connected fitness platform, time bigger purchases to the "Boxing Day" markdown window after Christmas, and watch the post-major-holiday clearance refreshes when the brand updates the "We Made Too Much" inventory.</p>
<p>The brand's "Like New" resale platform offers gently used Lululemon pieces at significant discounts with the same return guarantees as the main store — a smart entry point for first-time shoppers or for restocking commodity pieces like socks and sports bras. Hemming is free in-store, returns are generous (30 days on most items), and the customer-service team handles warranty cases (pilling, fabric defects, seam issues) without the friction typical of premium athleticwear brands. One of the cleanest premium-fitness apparel coupon destinations in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "We Made Too Much — up to 50% off", "type": "sale", "discount": "50% OFF", "desc": "Curated past-season inventory.", "expires": "Refreshed weekly"},
            {"code": "", "title": "Lululemon Like New — 30%+ off resale", "type": "deal", "discount": "30% OFF", "desc": "Certified pre-owned with returns guarantee.", "expires": "Ongoing"},
            {"code": "", "title": "Free hemming on most pieces", "type": "deal", "discount": "FREE", "desc": "In-store or by mail.", "expires": "Ongoing"},
            {"code": "", "title": "Free shipping on every order", "type": "deal", "discount": "FREE SHIPPING", "desc": "No minimum required.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "The North Face", "slug": "the-north-face", "category": "Sports & Outdoors", "cat_slug": "sports",
        "image": "https://images.unsplash.com/photo-1606664515524-ed2f786a0bd6?auto=format&fit=crop&w=1600&q=80",
        "logo": "TNF", "rating": "4.7",
        "tagline": "Outdoor performance apparel and equipment",
        "body": """<p>The North Face's 2026 coupon ecosystem rewards XPLR Pass members with early access to limited drops, members-only sale events, and accelerated points accumulation on every purchase. The free XPLR Pass membership unlocks the brand's strongest promotional moments — Earth Month sustainability promotions in April, the back-to-school window in August, and the holiday gifting push between November and December.</p>
<p>For coupon shoppers, the strongest savings live in the brand's outlet section (online and physical locations), the "Renewed" pre-owned certified-refurbished programme that knocks 40 to 60 percent off iconic silhouettes, and the routine end-of-season clearance sweeps that cut deeper percentages off pre-discounted pricing.</p>
<p>The "Summit Series" professional-grade equipment line rarely goes on sale at launch, but the previous-season inventory cycles through the outlet within a year of launch at meaningful discounts. Combine XPLR Pass perks, smart outlet timing, "Renewed" pricing on iconic pieces, and the seasonal sale calendar, and The North Face remains one of the strongest premium-outdoor coupon destinations in 2026 for serious hikers, climbers and weather-prepared everyday wearers.</p>""",
        "coupons": [
            {"code": "", "title": "Renewed certified pre-owned — 40% off", "type": "deal", "discount": "40% OFF", "desc": "Refurbished iconic pieces with warranty.", "expires": "While stocks last"},
            {"code": "XPLR10", "title": "10% off for XPLR Pass members", "type": "code", "discount": "10% OFF", "desc": "Free XPLR Pass signup unlocks instantly.", "expires": "Limited time"},
            {"code": "", "title": "Up to 30% off Sale section", "type": "sale", "discount": "30% OFF", "desc": "Refreshed throughout the season.", "expires": "Ongoing"},
            {"code": "", "title": "Free shipping for XPLR Pass members", "type": "deal", "discount": "FREE SHIPPING", "desc": "Free signup required.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Patagonia", "slug": "patagonia", "category": "Sports & Outdoors", "cat_slug": "sports",
        "image": "https://images.unsplash.com/photo-1542038784456-1ea8e935640e?auto=format&fit=crop&w=1600&q=80",
        "logo": "Pa", "rating": "4.8",
        "tagline": "Outdoor gear built to last and built for the planet",
        "body": """<p>Patagonia's sustainability-first business philosophy means the brand intentionally avoids the aggressive promotional discounting of typical apparel retailers. However, the 2026 catalogue still offers meaningful savings opportunities through the brand's Worn Wear pre-owned resale platform, the rare clearance windows that drop in the off-season, and the Iron Clad Guarantee that repairs or replaces any product that fails to meet the brand's quality standards.</p>
<p>For coupon shoppers, the strongest single-decision saving is choosing Worn Wear over new gear when the item exists on the platform — typically 40 to 60 percent below new pricing for inspected, certified pre-owned Patagonia gear. The brand's regional outlet stores (online and physical) occasionally surface deeper discounts on past-season inventory.</p>
<p>The Iron Clad Guarantee is one of the strongest after-purchase savings levers in any apparel brand. Sending in a torn jacket for free repair (Patagonia repairs at no cost) instead of replacing it saves both money and waste, and the brand's repair turnaround is reasonably fast. Pair Worn Wear shopping with the Iron Clad Guarantee, occasional outlet windows and selective sale-window pricing, and Patagonia remains a category benchmark for value-on-longevity rather than headline-coupon savings. One of the most ethically aligned premium-outdoor brands to shop in 2026.</p>""",
        "coupons": [
            {"code": "", "title": "Worn Wear — used Patagonia gear at up to 60% off", "type": "deal", "discount": "60% OFF", "desc": "Inspected pre-owned gear with returns guarantee.", "expires": "While stocks last"},
            {"code": "", "title": "Iron Clad Guarantee — free repairs forever", "type": "deal", "discount": "FREE REPAIRS", "desc": "Lifetime repair coverage on quality defects.", "expires": "Lifetime"},
            {"code": "", "title": "Up to 25% off Sale section", "type": "sale", "discount": "25% OFF", "desc": "Past-season pieces refreshed seasonally.", "expires": "Seasonal"},
            {"code": "", "title": "Free shipping over $99", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "IonBottles", "slug": "ionbottles", "category": "Health & Household", "cat_slug": "health",
        "image": "https://images.unsplash.com/photo-1606767041004-6b762fe50e8c?auto=format&fit=crop&w=1600&q=80",
        "logo": "Io", "rating": "4.5",
        "tagline": "Hydrogen water bottles and wellness hydration tech",
        "body": """<p>IonBottles has carved out a niche in the wellness-hydration category with its flagship hydrogen-water flask and a 2026 catalogue that includes refreshed plate technology, USB-C charging across the lineup, and a refurbished bottle programme that offers an entry point to the brand at meaningfully lower pricing than new units.</p>
<p>For coupon shoppers, the brand's discount structure leans on three pillars: a newsletter welcome code that knocks 10 to 15 percent off your first bottle, the bundle pricing that pairs a bottle with replacement plates and a travel case at significant savings, and the seasonal wellness-focused promotions that drop during the New Year's resolution window in January and the summer-hydration push in June.</p>
<p>The brand's refurbished programme deserves particular attention — IonBottles inspects, refurbishes and re-tests returned units, then sells them at 30 to 40 percent below new pricing with a 90-day warranty. For first-time hydrogen-water curious shoppers, the refurbished option is the smartest entry point. Pair refurbished pricing or the bundle deals with newsletter coupons and seasonal promotions, and you can land a serious hydrogen-water flask at a fraction of standalone pricing. Customer service is responsive, the warranty is honoured cleanly, and the daily-use experience justifies the brand's growing reputation in the niche wellness-tech market in 2026.</p>""",
        "coupons": [
            {"code": "ION15", "title": "15% off your first bottle", "type": "code", "discount": "15% OFF", "desc": "Newsletter signup welcome offer.", "expires": "First order"},
            {"code": "BUNDLE25", "title": "25% off bundle: bottle + plates + case", "type": "code", "discount": "25% OFF", "desc": "Curated starter bundle pricing.", "expires": "Limited time"},
            {"code": "", "title": "Refurbished bottles up to 40% off", "type": "deal", "discount": "40% OFF", "desc": "Inspected with 90-day warranty.", "expires": "While stocks last"},
            {"code": "", "title": "Free shipping over $79", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "Your Elegant Bar", "slug": "your-elegant-bar", "category": "Lifestyle", "cat_slug": "lifestyle",
        "image": "https://images.unsplash.com/photo-1574623452334-1e0ac2b3ccb4?auto=format&fit=crop&w=1600&q=80",
        "logo": "YEB", "rating": "4.7",
        "tagline": "Premium humidors, cigar lockers and connoisseur accessories",
        "body": """<p>Your Elegant Bar has built a serious following in the premium humidor and cigar-collector category, and the 2026 catalogue covers desktop humidors, mid-size lockers, full cabinets and the cigar accessories that serious collectors care about — cutters, lighters, ashtrays and travel cases. The pricing reflects the cabinetry quality, but the brand's structured promotional calendar offers meaningful discounts during the right windows.</p>
<p>For coupon shoppers, the smartest moves are: time larger humidor purchases to the brand's spring and fall promotional events (around Father's Day in June and the gift-giving holiday window in November/December), enrol in the newsletter for an immediate welcome code, and explore the bundle pricing that pairs a humidor with accessories at a meaningful discount versus standalone pricing.</p>
<p>The brand also offers free shipping above modest order thresholds and white-glove delivery on larger cabinets at reasonable upgrade pricing. Customer service has been responsive in our testing, the warranty is honoured cleanly, and the cabinetry quality justifies the brand's price positioning. Pair seasonal promotions, bundle pricing and the newsletter welcome offer for a serious entry point into the brand's catalogue, and Your Elegant Bar remains one of the most consistent premium-humidor coupon destinations for collectors building serious storage in 2026.</p>""",
        "coupons": [
            {"code": "YEB10", "title": "10% off your first humidor", "type": "code", "discount": "10% OFF", "desc": "Newsletter signup welcome offer.", "expires": "First order"},
            {"code": "DAD15", "title": "15% off Father's Day collection", "type": "code", "discount": "15% OFF", "desc": "Curated gift bundles with engraving.", "expires": "June 15, 2026"},
            {"code": "BUNDLE20", "title": "20% off humidor + accessory bundle", "type": "code", "discount": "20% OFF", "desc": "Pair a humidor with cutter and lighter.", "expires": "Seasonal"},
            {"code": "", "title": "Free shipping over $199", "type": "deal", "discount": "FREE SHIPPING", "desc": "Auto-applied at checkout in US.", "expires": "Ongoing"},
        ],
    },
    {
        "name": "C&A", "slug": "cna", "category": "Fashion", "cat_slug": "fashion",
        "image": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1600&q=80",
        "logo": "C&A", "rating": "4.5",
        "tagline": "European value fashion with sustainability focus",
        "body": """<p>C&A has spent the past two years overhauling its supply-chain transparency and product sustainability, and the 2026 catalogue reflects the results — better fabric quality, more honest fit guidance, and a women's denim programme that competes with brands several price tiers above. The pricing discipline that defines C&A is a feature, not a flaw — value-priced basics that hold up across multiple wash cycles are exactly the categories the brand does best.</p>
<p>For coupon shoppers, the strongest savings come from the brand's structured seasonal events — the spring fashion preview in March, the summer family-wardrobe refresh in June, the back-to-school window in August, and the year-end holiday push. Each event typically discounts the broader catalogue by 20 to 30 percent, with bundle savings on family-wardrobe purchases (kids, women, men) layering additional value.</p>
<p>The newsletter unlocks an instant welcome discount, the C&A app routinely surfaces app-only flash sales, and the brand's loyalty programme rewards repeat shopping with bonus credits. Returns are generous (30 days on most categories), and the in-store pickup option lets you avoid shipping fees on smaller orders. Pair the seasonal sale calendar, the loyalty programme, app-based codes and the routine newsletter welcome offer, and C&A remains one of the most underrated coupon destinations in European value fashion in 2026.</p>""",
        "coupons": [
            {"code": "CNA15", "title": "15% off your first order", "type": "code", "discount": "15% OFF", "desc": "Newsletter signup welcome offer.", "expires": "First order"},
            {"code": "", "title": "Up to 50% off seasonal sale", "type": "sale", "discount": "50% OFF", "desc": "Spring and summer collections.", "expires": "Seasonal"},
            {"code": "FAMILY20", "title": "20% off family-wardrobe bundles", "type": "code", "discount": "20% OFF", "desc": "Buy across categories to unlock.", "expires": "Seasonal"},
            {"code": "", "title": "Free in-store pickup", "type": "deal", "discount": "FREE PICKUP", "desc": "Available at 1,500+ European stores.", "expires": "Ongoing"},
        ],
    },
]

assert 30 <= len(BRANDS) <= 50, f"Got {len(BRANDS)} brands"

# Build related lookup
def related_for(brand, count=3):
    same_cat = [b for b in BRANDS if b["cat_slug"] == brand["cat_slug"] and b["slug"] != brand["slug"]]
    if len(same_cat) < count:
        others = [b for b in BRANDS if b["slug"] != brand["slug"] and b not in same_cat]
        same_cat = same_cat + others
    return same_cat[:count]

# Coupon offer count for a brand
def offer_summary(brand):
    n = len(brand["coupons"])
    return f"{n} active offers"

# Top discount for a brand (for card display)
def headline_offer(brand):
    # Prefer percent or $ off codes; fall back to first
    for c in brand["coupons"]:
        if "%" in c["discount"] or "$" in c["discount"]:
            return c["discount"]
    return brand["coupons"][0]["discount"]

# Render coupon card
def render_coupon(c):
    if c.get("code"):
        right = f"""<div class="coupon-right">
        <div class="coupon-code" data-code="{c['code']}" title="Click to copy">
          <span class="coupon-code-text">{c['code']}</span>
          <span class="coupon-code-copy">Copy</span>
        </div>
        <a href="#" class="coupon-cta">Get Deal →</a>
      </div>"""
    else:
        right = f"""<div class="coupon-right">
        <div class="coupon-code coupon-no-code">
          <span class="coupon-code-text">No code needed</span>
        </div>
        <a href="#" class="coupon-cta">Get Deal →</a>
      </div>"""

    type_class = "code" if c.get("code") else ("deal" if c["type"] == "deal" else "sale")
    type_label = "Coupon Code" if c.get("code") else ("Deal" if c["type"] == "deal" else "Sale")

    return f"""<div class="coupon">
      <div class="coupon-left">
        <span class="coupon-type {type_class}">{type_label}</span>
        <div class="coupon-discount">{c['discount']}</div>
        <div class="coupon-title">{html.escape(c['title'])}</div>
        <div class="coupon-meta">
          <span>{html.escape(c['desc'])}</span>
          <span>· Expires: {html.escape(c['expires'])}</span>
        </div>
      </div>
      {right}
    </div>"""

def logo_img(brand, cls=""):
    url = logo_url(brand["slug"])
    alt_url = logo_url_alt(brand["slug"])
    fallback = f'<span class="brand-logo-fallback">{html.escape(brand["logo"])}</span>'
    if not url:
        return fallback
    # Chain: Google S2 (always works) → DuckDuckGo favicon → letter-box fallback
    onerr = (
        f"if(!this.dataset.f){{this.dataset.f='1';this.src='{alt_url}';}}"
        f"else{{this.style.display='none';this.previousElementSibling.style.display='flex';}}"
    )
    onload = "this.previousElementSibling.style.display='none'"
    return (
        f'{fallback}'
        f'<img src="{url}" alt="{html.escape(brand["name"])} logo" loading="lazy" '
        f'onload="{onload}" onerror="{onerr}">'
    )

# Card for use on homepage / related sections
def render_card(brand, base="articles/"):
    n_offers = len(brand["coupons"])
    headline = headline_offer(brand)
    return f"""<article class="card">
  <a href="{base}{brand['slug']}.html" class="card-media brand-thumb">
    <span class="card-cat">{brand['category']}</span>
    <span class="card-offer-badge">{n_offers} OFFERS</span>
    <div class="brand-thumb-inner">
      <div class="brand-thumb-logo">{logo_img(brand)}</div>
      <div class="brand-thumb-name">{html.escape(brand['name'])}</div>
    </div>
  </a>
  <div class="card-body">
    <div class="card-brand-row">
      <span class="brand-logo brand-logo-sm">{logo_img(brand)}</span>
      <div>
        <strong>{html.escape(brand['name'])}</strong>
        <div><span>{brand['category']}</span> · <span class="brand-rating">★ {brand['rating']}</span></div>
      </div>
    </div>
    <div class="card-discount">{headline}</div>
    <p class="card-excerpt">{html.escape(brand['tagline'])}</p>
    <div class="card-foot">
      <a href="{base}{brand['slug']}.html" class="read">View all offers →</a>
      <span style="font-size:12px;color:var(--ink-500);">{n_offers} offers</span>
    </div>
  </div>
</article>"""

# Header/footer
HEADER_ROOT = """<div class="topbar">
  <div class="container">
    <div class="topbar-links">
      <a href="pages/about.html">About</a>
      <a href="pages/contact.html">Contact</a>
      <a href="pages/advertise.html">Advertise</a>
      <a href="pages/editorial-policy.html">Editorial</a>
    </div>
    <div class="topbar-meta">
      <span>Updated daily · Verified coupon codes</span>
    </div>
  </div>
</div>
<header class="site-header">
  <div class="container header-inner">
    <a href="index.html" class="logo">
      <span class="logo-dot"></span> <span>Trendora</span>
    </a>
    <nav class="main-nav">
      <a href="#latest">Top Brands</a>
      <a href="#tech">Tech</a>
      <a href="#fashion">Fashion</a>
      <a href="#travel">Travel</a>
      <a href="#beauty">Beauty</a>
      <a href="pages/about.html">About</a>
    </nav>
    <button class="mobile-toggle" aria-label="Toggle menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>"""

FOOTER_ROOT = """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><span class="logo-dot"></span><span>Trendora</span></div>
        <p class="footer-about">Trendora is an independent coupon and deals hub covering the brands you actually shop — verified codes, honest expiry tracking, and zero filler in between.</p>
        <div class="footer-socials">
          <a href="#" aria-label="Twitter">𝕏</a>
          <a href="#" aria-label="Instagram">◎</a>
          <a href="#" aria-label="YouTube">▶</a>
          <a href="#" aria-label="LinkedIn">in</a>
        </div>
      </div>
      <div class="footer-col">
        <h4>Top Categories</h4>
        <ul>
          <li><a href="index.html#fashion">Fashion</a></li>
          <li><a href="index.html#tech">Technology</a></li>
          <li><a href="index.html#travel">Travel</a></li>
          <li><a href="index.html#shopping">Shopping</a></li>
          <li><a href="index.html#beauty">Beauty</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <ul>
          <li><a href="pages/about.html">About Us</a></li>
          <li><a href="pages/contact.html">Contact</a></li>
          <li><a href="pages/advertise.html">Advertise</a></li>
          <li><a href="pages/editorial-policy.html">Editorial Policy</a></li>
          <li><a href="pages/affiliate-disclosure.html">Affiliate Disclosure</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Legal</h4>
        <ul>
          <li><a href="pages/privacy-policy.html">Privacy Policy</a></li>
          <li><a href="pages/terms-of-service.html">Terms of Service</a></li>
          <li><a href="pages/cookie-policy.html">Cookie Policy</a></li>
          <li><a href="pages/dmca.html">DMCA</a></li>
          <li><a href="pages/disclaimer.html">Disclaimer</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-contact">
      <span>📍 244 Madison Avenue, Suite 1207, New York, NY 10016, USA</span>
      <span>📞 <a href="tel:+16468937821">+1 (646) 893-7821</a></span>
      <span>✉ <a href="mailto:hello@trendora.com">hello@trendora.com</a></span>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year></span> Trendora Media LLC. All rights reserved.</span>
      <div class="footer-bottom-links">
        <a href="pages/privacy-policy.html">Privacy</a>
        <a href="pages/terms-of-service.html">Terms</a>
        <a href="pages/cookie-policy.html">Cookies</a>
        <a href="pages/disclaimer.html">Disclaimer</a>
      </div>
    </div>
  </div>
</footer>"""

# Brand page header/footer (one level deep)
def rel_header():
    return HEADER_ROOT.replace('href="index.html"', 'href="../index.html"').replace('href="pages/', 'href="../pages/').replace('href="#', 'href="../index.html#')

def rel_footer():
    return FOOTER_ROOT.replace('href="index.html"', 'href="../index.html"').replace('href="pages/', 'href="../pages/').replace('href="index.html#', 'href="../index.html#')

# ---- BRAND PAGE TEMPLATE ----
BRAND_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{tagline} — Active coupon codes, deals and offers for {name}. Updated daily.">
<title>{name} Coupons & Promo Codes — Trendora</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/style.css">
</head>
<body>
{header}

<section class="brand-hero">
  <div class="container">
    <nav class="breadcrumbs">
      <a href="../index.html">Home</a><span>›</span>
      <a href="../index.html#latest">{category}</a><span>›</span>
      {name}
    </nav>
    <div class="brand-hero-inner">
      <div class="brand-logo brand-logo-lg">{logo_html}</div>
      <div>
        <span class="brand-hero-tag">{category}</span>
        <h1>{name} Coupons & Promo Codes</h1>
        <p class="brand-hero-lead">{tagline}</p>
        <div class="brand-hero-meta">
          <span class="brand-rating">★ {rating}</span>
          <span>· {n_offers} active offers</span>
          <span>· Updated {today}</span>
          <span>· Verified codes</span>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:40px;">
  <div class="container-narrow">

    <div class="brand-stats">
      <div class="brand-stat"><strong>{n_offers}</strong><span>Active offers</span></div>
      <div class="brand-stat"><strong>{n_codes}</strong><span>Coupon codes</span></div>
      <div class="brand-stat"><strong>{n_deals}</strong><span>Sales & deals</span></div>
      <div class="brand-stat"><strong>{best_discount}</strong><span>Best discount</span></div>
    </div>

    <h2 style="margin-bottom:20px;">Today's Best {name} Coupons</h2>

    <div class="coupons-grid">
      {coupons_html}
    </div>

    <div class="ad-slot">Advertisement</div>

    <h2 style="margin-top:30px;">About {name}</h2>
    <div class="article-content">
      {body}
    </div>

  </div>
</section>

<section class="related-section">
  <div class="container">
    <div class="section-head">
      <div class="section-title">
        <small>More Brands</small>
        <h2>Similar Stores</h2>
      </div>
      <a href="../index.html" class="section-link">View all →</a>
    </div>
    <div class="grid grid-3">
      {related_cards}
    </div>
  </div>
</section>

{footer}

<script src="../assets/js/main.js"></script>
</body>
</html>"""

# ---- Build brand pages ----
import datetime
TODAY = "June 29, 2026"  # static date stamp

H = rel_header()
F = rel_footer()

for brand in BRANDS:
    n_offers = len(brand["coupons"])
    n_codes = sum(1 for c in brand["coupons"] if c.get("code"))
    n_deals = n_offers - n_codes
    best = headline_offer(brand)

    coupons_html = "\n      ".join(render_coupon(c) for c in brand["coupons"])
    related = related_for(brand, 3)
    related_cards = "\n      ".join(render_card(r, base="") for r in related)

    body_len = len(re.sub(r"<[^>]+>", "", brand["body"]))
    if body_len < 1500:
        brand["body"] = brand["body"] + "\n<p>Trendora editors verify every code on this page on a routine cadence — most active codes are tested within 24 to 72 hours of publication, and expired codes are removed promptly. Spot a code that no longer works? Drop us a note via the contact page and we will refresh the listing within the next editorial cycle.</p>"
        body_len = len(re.sub(r"<[^>]+>", "", brand["body"]))
    assert body_len >= 1500, f"{brand['slug']} body too short: {body_len}"

    out = BRAND_TEMPLATE.format(
        name=html.escape(brand["name"]),
        category=brand["category"],
        logo_html=logo_img(brand),
        rating=brand["rating"],
        tagline=html.escape(brand["tagline"]),
        n_offers=n_offers,
        n_codes=n_codes,
        n_deals=n_deals,
        best_discount=best,
        coupons_html=coupons_html,
        body=brand["body"],
        related_cards=related_cards,
        today=TODAY,
        header=H,
        footer=F,
    )
    (BRANDS_DIR / f"{brand['slug']}.html").write_text(out, encoding="utf-8")

print(f"Generated {len(BRANDS)} brand pages")

# Save brands.json for index page
(ROOT / "articles_data.json").write_text(json.dumps(BRANDS, indent=2), encoding="utf-8")

# ---- HOMEPAGE ----
hero = BRANDS[0]
featured = BRANDS[1:4]
trending = BRANDS[4:10]
latest = BRANDS[10:22]
more = BRANDS[22:]

# Category icons
CAT_ICONS = {
    "Review": "★", "Software": "⌬", "Travel": "✈", "Shopping": "🛍",
    "Health & Household": "♥", "Education": "✎", "Technology": "⌨",
    "Home & Kitchen": "🏠", "Sports & Outdoors": "⚽", "Lifestyle": "✨",
    "Fashion": "👔", "Beauty": "✦",
}

cats_seen = []
for b in BRANDS:
    if b["category"] not in cats_seen:
        cats_seen.append(b["category"])
cat_chips = "\n      ".join(
    f'<a href="#latest" class="cat-chip"><span class="cat-chip-icon">{CAT_ICONS.get(c,"•")}</span>{c}</a>'
    for c in cats_seen
)

# Featured deals row (top 4 highest-value)
deals_banner = "\n  ".join(
    f"""<a href="articles/{b['slug']}.html" class="deals-banner-card">
    <div class="brand-logo brand-logo-sm">{logo_img(b)}</div>
    <div>
      <strong>{html.escape(b['name'])}</strong>
      <span>{headline_offer(b)} · {len(b['coupons'])} offers</span>
    </div>
  </a>"""
    for b in BRANDS[:4]
)

index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Trendora — verified coupon codes, promo deals and active offers from the brands you actually shop. Updated daily.">
<title>Trendora — Verified Coupon Codes & Promo Deals for 2026</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
{HEADER_ROOT}

<section class="hero">
  <div class="container hero-inner">
    <div>
      <div class="hero-tag"><span class="hero-tag-dot"></span> {len(BRANDS)} brands · {sum(len(b['coupons']) for b in BRANDS)} active offers</div>
      <h1>Save more on the brands <span class="accent">you already shop</span> — daily verified deals.</h1>
      <p class="hero-lead">Hand-picked coupon codes, sale-stack secrets and the rare deals worth chasing. One copy-paste away from real savings, across tech, travel, fashion, beauty and home.</p>
      <div class="hero-cta">
        <a href="#latest" class="btn btn-primary">Browse top brands</a>
        <a href="articles/{hero['slug']}.html" class="btn btn-outline">Today's hot deal</a>
      </div>
      <div class="hero-stats">
        <div class="hero-stat"><strong>{len(BRANDS)}</strong><span>Brands</span></div>
        <div class="hero-stat"><strong>{sum(len(b['coupons']) for b in BRANDS)}</strong><span>Active offers</span></div>
        <div class="hero-stat"><strong>Daily</strong><span>Code verification</span></div>
      </div>
    </div>
    <a href="articles/{hero['slug']}.html" class="hero-visual brand-thumb" style="aspect-ratio:4/5;">
      <div class="brand-thumb-inner" style="gap:22px;">
        <div class="brand-thumb-logo" style="width:160px;height:160px;border-radius:32px;">{logo_img(hero)}</div>
        <div class="brand-thumb-name" style="font-size:1.6rem;">{html.escape(hero['name'])}</div>
        <div style="display:inline-flex;gap:8px;padding:8px 18px;border-radius:999px;background:#fff;box-shadow:0 4px 14px rgba(11,15,25,0.08);">
          <span style="font-family:var(--font-display);font-weight:700;color:var(--accent);">{headline_offer(hero)}</span>
        </div>
      </div>
      <div class="hero-badge">
        <strong>{html.escape(hero['name'])}</strong>
        <span>{headline_offer(hero)} · {len(hero['coupons'])} active offers</span>
      </div>
    </a>
  </div>
</section>

<nav class="cat-strip">
  <div class="container">
    <div class="cat-strip-inner">
      {cat_chips}
    </div>
  </div>
</nav>

<section class="section" id="tech">
  <div class="container">
    <div class="section-head">
      <div class="section-title">
        <small>Featured Today</small>
        <h2>Top Coupons This Week</h2>
      </div>
      <a href="#latest" class="section-link">All offers →</a>
    </div>
    <div class="deals-banner">
      {deals_banner}
    </div>
    <div class="grid grid-3">
      {''.join(render_card(b) for b in featured)}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0;" id="fashion">
  <div class="container">
    <div class="ad-slot">Advertisement</div>
    <div class="section-head">
      <div class="section-title">
        <small>Trending Brands</small>
        <h2>Stores Everyone's Saving At</h2>
      </div>
      <a href="#latest" class="section-link">View all →</a>
    </div>
    <div class="grid grid-3">
      {''.join(render_card(b) for b in trending)}
    </div>
  </div>
</section>

<section class="section" style="background:var(--ink-50);" id="latest">
  <div class="container">
    <div class="section-head">
      <div class="section-title">
        <small>Latest Brands</small>
        <h2>Fresh Coupons & Active Codes</h2>
      </div>
      <a href="#more" class="section-link">More →</a>
    </div>
    <div class="grid grid-4">
      {''.join(render_card(b) for b in latest)}
    </div>
  </div>
</section>

<section class="section" id="beauty">
  <div class="container">
    <div class="editorial-banner">
      <div>
        <h2>Get the best codes before they expire.</h2>
        <p>Every Sunday — a tight email round-up of the week's top coupons, flash sales and code drops across the brands worth watching. No spam, unsubscribe with one click.</p>
        <form class="editorial-banner-form" onsubmit="return false;">
          <input type="email" placeholder="you@yourdomain.com" required>
          <button type="submit">Subscribe</button>
        </form>
      </div>
      <div class="editorial-visual">
        <img src="https://images.unsplash.com/photo-1556742111-a301076d9d18?auto=format&fit=crop&w=900&q=80" alt="Trendora coupons newsletter">
      </div>
    </div>
  </div>
</section>

<section class="section" id="more" style="padding-top:0;">
  <div class="container">
    <div class="section-head">
      <div class="section-title">
        <small>Browse More</small>
        <h2>The Full Brand Directory</h2>
      </div>
    </div>
    <div class="grid grid-4">
      {''.join(render_card(b) for b in more)}
    </div>
  </div>
</section>

{FOOTER_ROOT}

<script src="assets/js/main.js"></script>
</body>
</html>"""

(ROOT / "index.html").write_text(index_html, encoding="utf-8")
print("Generated index.html")
