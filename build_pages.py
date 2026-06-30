#!/usr/bin/env python3
"""Generate homepage + 9 compliance/info pages."""
import json, html
from pathlib import Path

ROOT = Path(__file__).parent
ARTICLES = json.loads((ROOT / "articles_data.json").read_text())

# ---- Reusable header / footer (root-level paths) ----
HEADER = """<div class="topbar">
  <div class="container">
    <div class="topbar-links">
      <a href="pages/about.html">About</a>
      <a href="pages/contact.html">Contact</a>
      <a href="pages/advertise.html">Advertise</a>
      <a href="pages/editorial-policy.html">Editorial</a>
    </div>
    <div class="topbar-meta">
      <span>Trusted reviews since 2021</span>
    </div>
  </div>
</div>
<header class="site-header">
  <div class="container header-inner">
    <a href="index.html" class="logo">
      <span class="logo-dot"></span> <span>Trendora</span>
    </a>
    <nav class="main-nav">
      <a href="#latest">Latest</a>
      <a href="#reviews">Reviews</a>
      <a href="#tech">Technology</a>
      <a href="#lifestyle">Lifestyle</a>
      <a href="#travel">Travel</a>
      <a href="pages/about.html">About</a>
    </nav>
    <button class="mobile-toggle" aria-label="Toggle menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>"""

FOOTER = """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><span class="logo-dot"></span><span>Trendora</span></div>
        <p class="footer-about">Trendora is an independent reviews and lifestyle hub covering technology, travel, shopping and wellness — with editorial transparency and a refusal to mince our verdicts.</p>
        <div class="footer-socials">
          <a href="#" aria-label="Twitter">𝕏</a>
          <a href="#" aria-label="Instagram">◎</a>
          <a href="#" aria-label="YouTube">▶</a>
          <a href="#" aria-label="LinkedIn">in</a>
        </div>
      </div>
      <div class="footer-col">
        <h4>Sections</h4>
        <ul>
          <li><a href="index.html#reviews">Reviews</a></li>
          <li><a href="index.html#tech">Technology</a></li>
          <li><a href="index.html#travel">Travel</a></li>
          <li><a href="index.html#shopping">Shopping</a></li>
          <li><a href="index.html#health">Health</a></li>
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

# ---- LEGAL / INFO PAGE TEMPLATE ----
LEGAL_HEADER = HEADER.replace('href="index.html"', 'href="../index.html"').replace('href="pages/', 'href="').replace('href="#', 'href="../index.html#').replace('assets/', '../assets/')
LEGAL_FOOTER = FOOTER.replace('href="index.html"', 'href="../index.html"').replace('href="pages/', 'href="').replace('href="index.html#', 'href="../index.html#').replace('assets/', '../assets/')

LEGAL_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{meta}">
<title>{title} | Trendora</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/style.css">
</head>
<body>
{header}

<section class="legal-hero">
  <div class="container-narrow">
    <nav class="breadcrumbs"><a href="../index.html">Home</a><span>›</span>{title}</nav>
    <h1>{title}</h1>
    <p>{intro}</p>
    <p style="margin-top:8px;font-size:14px;color:var(--ink-500);"><strong>Last updated:</strong> {updated}</p>
  </div>
</section>

<section class="legal-content">
  <div class="container-narrow">
    {body}
  </div>
</section>

{footer}

<script src="../assets/js/main.js"></script>
</body>
</html>"""

def write_legal(slug, title, meta, intro, body, updated="June 15, 2026"):
    out = LEGAL_TEMPLATE.format(
        title=title, meta=meta, intro=intro, body=body, updated=updated,
        header=LEGAL_HEADER, footer=LEGAL_FOOTER,
    )
    (ROOT / "pages" / f"{slug}.html").write_text(out, encoding="utf-8")
    print(f"Generated pages/{slug}.html")

# ---- PRIVACY POLICY ----
write_legal("privacy-policy", "Privacy Policy",
    "How Trendora collects, uses and protects your personal information — written for clarity and compliance with GDPR, CCPA and Google's publisher policies.",
    "Your privacy is fundamental to how Trendora operates. This document explains, in plain language, what information we collect, how we use it, and the choices you have.",
    """<h2>1. Information We Collect</h2>
<p>When you visit Trendora, we may collect the following categories of information:</p>
<ul>
<li><strong>Information you provide directly</strong> — your name and email when you subscribe to our newsletter, comments you submit on articles, and any correspondence you send us through contact forms.</li>
<li><strong>Information collected automatically</strong> — IP address, browser type, device type, operating system, referring URL, pages visited, time spent on each page, and aggregate clickstream data.</li>
<li><strong>Cookies and similar technologies</strong> — see our <a href="cookie-policy.html">Cookie Policy</a> for full detail on the cookies we set and the third-party tools we permit.</li>
</ul>

<h2>2. How We Use Your Information</h2>
<p>We use the information we collect to:</p>
<ul>
<li>Deliver, maintain and improve our website and editorial offerings.</li>
<li>Send our weekly newsletter to subscribers who have explicitly opted in.</li>
<li>Personalize content and measure the effectiveness of our editorial.</li>
<li>Detect, prevent and address technical issues, abuse and fraud.</li>
<li>Comply with applicable legal obligations and respond to lawful requests.</li>
</ul>

<h2>3. Advertising and Google AdSense</h2>
<p>Trendora uses Google AdSense and other certified advertising partners to display advertisements. These third parties may use cookies, web beacons and similar technologies to collect information about your visits to this site and other websites in order to serve advertisements that are relevant to you.</p>
<p><strong>Google's use of advertising cookies</strong> enables it and its partners to serve ads to users based on their visit to our sites and other sites on the internet. You may opt out of personalized advertising by visiting <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener">Google's Ads Settings</a>. You can also opt out of third-party vendor use of cookies for personalized advertising by visiting <a href="https://www.aboutads.info/" target="_blank" rel="noopener">aboutads.info</a>.</p>
<p>We do not knowingly serve advertising in any category that violates Google's publisher policies, including but not limited to content that is dangerous, derogatory, sexually suggestive, violent, or related to weapons, recreational drugs or tobacco.</p>

<h2>4. Analytics</h2>
<p>We use Google Analytics and similar tools to understand how visitors engage with our site. These tools collect information sent by your browser as part of a web page request, including cookies and your IP address. You may prevent Google Analytics from recognizing you on return visits by disabling cookies in your browser or by installing the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics Opt-out Browser Add-on</a>.</p>

<h2>5. Sharing of Information</h2>
<p>We do not sell your personal information. We may share information with:</p>
<ul>
<li><strong>Service providers</strong> who help us operate the site (hosting, analytics, email delivery), under contracts that require confidentiality and limited-purpose use.</li>
<li><strong>Advertising partners</strong> as described in the Advertising section above.</li>
<li><strong>Legal authorities</strong> where required by law or to protect the rights, safety or property of Trendora, our users or the public.</li>
</ul>

<h2>6. Your Rights</h2>
<p>Depending on your location, you may have the following rights:</p>
<ul>
<li><strong>Access</strong> — request a copy of the personal data we hold about you.</li>
<li><strong>Correction</strong> — request correction of inaccurate or incomplete data.</li>
<li><strong>Deletion</strong> — request deletion of your data, subject to legal exceptions.</li>
<li><strong>Objection</strong> — object to certain processing, including direct marketing.</li>
<li><strong>Portability</strong> — receive a copy of your data in a structured, machine-readable format.</li>
<li><strong>Withdraw consent</strong> — for any processing based on your consent.</li>
</ul>
<p>To exercise any of these rights, email <a href="mailto:privacy@trendora.com">privacy@trendora.com</a>. We will respond within 30 days.</p>

<h2>7. Data Retention</h2>
<p>We retain personal information only as long as necessary to fulfil the purposes for which it was collected, comply with legal obligations, resolve disputes and enforce our agreements. Newsletter data is kept until you unsubscribe; analytics data is retained for up to 26 months in aggregated form.</p>

<h2>8. International Transfers</h2>
<p>Trendora is operated from the United States, with infrastructure hosted by providers in the United States and the European Union. Where personal information is transferred across borders, we rely on appropriate safeguards including Standard Contractual Clauses approved by the European Commission and applicable US frameworks.</p>

<h2>9. Children's Privacy</h2>
<p>Our content is intended for general audiences and is not directed to children under 13 (or 16 in the EU). We do not knowingly collect personal information from children. If you believe a child has provided us with personal information, please contact us and we will delete it.</p>

<h2>10. Changes to This Policy</h2>
<p>We may update this Privacy Policy from time to time to reflect changes in our practices or for legal, operational or regulatory reasons. We will post the updated policy on this page and revise the "Last updated" date above. Material changes will be communicated via a banner on the homepage for at least 30 days.</p>

<h2>11. Contact</h2>
<p>For privacy questions or to exercise your rights, contact us at <a href="mailto:privacy@trendora.com">privacy@trendora.com</a> or via our <a href="contact.html">contact page</a>.</p>"""
)

# ---- TERMS OF SERVICE ----
write_legal("terms-of-service", "Terms of Service",
    "The terms under which you access and use Trendora — your responsibilities, our responsibilities and the boundaries of liability.",
    "These Terms govern your use of Trendora. By accessing or using our website you agree to be bound by these Terms. If you do not agree, please discontinue use.",
    """<h2>1. Use of the Site</h2>
<p>Trendora grants you a limited, non-exclusive, non-transferable licence to access and use the site for personal, non-commercial purposes. You agree not to:</p>
<ul>
<li>Use the site for any unlawful purpose or in any way that violates these Terms.</li>
<li>Reproduce, modify, distribute or republish any content without our prior written consent.</li>
<li>Use automated scripts to scrape, harvest or otherwise extract content from the site.</li>
<li>Attempt to gain unauthorized access to any portion of the site, related systems or networks.</li>
<li>Interfere with or disrupt the integrity or performance of the site.</li>
</ul>

<h2>2. Intellectual Property</h2>
<p>All content on Trendora — articles, photographs, graphics, logos, design and code — is the property of Trendora Media or its licensors and is protected by copyright, trademark and other intellectual property laws. You may share excerpts with attribution; you may not republish full articles without permission.</p>

<h2>3. User Submissions</h2>
<p>When you submit content (comments, feedback, contact-form messages) you grant Trendora a non-exclusive, worldwide, royalty-free licence to use, edit, publish and distribute that content in connection with our services. You represent that your submission does not infringe any third party's rights and that you have authority to grant this licence.</p>

<h2>4. Affiliate Relationships and Editorial Independence</h2>
<p>Trendora participates in affiliate programmes including Amazon Associates and others. When you click certain links and complete a qualifying purchase, we may earn a commission at no additional cost to you. Affiliate relationships never determine our editorial verdicts. For more, see our <a href="affiliate-disclosure.html">Affiliate Disclosure</a> and <a href="editorial-policy.html">Editorial Policy</a>.</p>

<h2>5. Third-Party Links and Services</h2>
<p>Our site links to third-party websites and services. We do not control or endorse these third parties and are not responsible for their content, privacy practices or availability. Your interactions with third parties are solely between you and them.</p>

<h2>6. Disclaimers</h2>
<p>The information on Trendora is provided "as is" for general informational purposes only. We make reasonable efforts to ensure accuracy but make no representation that the content is complete, current or error-free. Reviews reflect the opinions of our editors at the time of publication. Product specifications, prices and availability change frequently — always verify with the seller before purchase.</p>
<p>Nothing on Trendora constitutes financial, legal, medical or professional advice. Always consult a qualified professional for advice specific to your situation. See our full <a href="disclaimer.html">Disclaimer</a>.</p>

<h2>7. Limitation of Liability</h2>
<p>To the maximum extent permitted by law, Trendora Media, its officers, employees and affiliates shall not be liable for any indirect, incidental, special, consequential or punitive damages arising out of or in connection with your use of the site, including lost profits, data loss or business interruption, even if advised of the possibility of such damages.</p>

<h2>8. Indemnification</h2>
<p>You agree to defend, indemnify and hold harmless Trendora Media from any claim, demand or damage arising out of your use of the site, your violation of these Terms, or your violation of any third-party rights.</p>

<h2>9. Termination</h2>
<p>We may suspend or terminate your access to the site at our discretion, with or without notice, for any reason including violation of these Terms. Upon termination, your right to use the site ceases immediately.</p>

<h2>10. Governing Law</h2>
<p>These Terms are governed by the laws of the State of Delaware, United States, without regard to its conflict of law principles. Any dispute shall be resolved exclusively in the state or federal courts located in New Castle County, Delaware.</p>

<h2>11. Changes to Terms</h2>
<p>We may revise these Terms from time to time. Continued use of the site after changes constitutes acceptance. The current version is always available on this page with the "Last updated" date.</p>

<h2>12. Contact</h2>
<p>Questions about these Terms? Email <a href="mailto:legal@trendora.com">legal@trendora.com</a>.</p>"""
)

# ---- COOKIE POLICY ----
write_legal("cookie-policy", "Cookie Policy",
    "What cookies Trendora uses, what each category does, and how you control them — written to satisfy ePrivacy and GDPR consent rules.",
    "Trendora uses cookies and similar technologies to operate, secure and improve our site. This policy explains what we set, why we set it, and how to control it.",
    """<h2>1. What Are Cookies?</h2>
<p>Cookies are small text files stored on your device by your browser when you visit a website. They allow the site to recognize your device on return visits and to remember information about your preferences and actions.</p>

<h2>2. Categories of Cookies We Use</h2>
<h3>Strictly Necessary Cookies</h3>
<p>These cookies are essential for the site to function. They include cookies that enable navigation, secure-area access and basic functionality. The site cannot operate properly without them, and they cannot be switched off in our systems.</p>

<h3>Performance and Analytics Cookies</h3>
<p>These cookies help us understand how visitors interact with our site by collecting anonymized information. We use Google Analytics for this purpose. The data collected includes pages visited, time on page, referring sources and approximate location.</p>

<h3>Functional Cookies</h3>
<p>These cookies remember choices you make (such as your language or region) and provide enhanced, personalized features.</p>

<h3>Advertising and Targeting Cookies</h3>
<p>These cookies are set by Google AdSense and our advertising partners. They collect information about your browsing habits to deliver advertising more relevant to you and to limit the number of times you see an ad. They may also be used to measure the effectiveness of advertising campaigns.</p>

<h2>3. Third-Party Cookies</h2>
<p>Some cookies are set by services that appear on our pages. These include:</p>
<ul>
<li><strong>Google AdSense</strong> — for serving and measuring advertisements.</li>
<li><strong>Google Analytics</strong> — for measuring site usage and improving content.</li>
<li><strong>Social media plugins</strong> — when present, for share buttons.</li>
<li><strong>YouTube / Vimeo</strong> — when we embed video content.</li>
</ul>

<h2>4. Managing Your Cookie Preferences</h2>
<p>You can control cookies through:</p>
<ul>
<li>Our cookie banner — accept all, reject non-essential, or customize per category.</li>
<li>Your browser settings — most browsers let you block or delete cookies. See instructions for <a href="https://support.google.com/chrome/answer/95647" target="_blank" rel="noopener">Chrome</a>, <a href="https://support.mozilla.org/en-US/kb/cookies-information-websites-store-on-your-computer" target="_blank" rel="noopener">Firefox</a>, <a href="https://support.apple.com/en-in/guide/safari/sfri11471/mac" target="_blank" rel="noopener">Safari</a> and <a href="https://support.microsoft.com/en-us/windows/microsoft-edge-browsing-data-and-privacy-bb8174ba-9d73-dcf2-9b4a-c582b4e640dd" target="_blank" rel="noopener">Edge</a>.</li>
<li>Industry opt-out pages — <a href="https://www.aboutads.info/" target="_blank" rel="noopener">aboutads.info</a> (US) and <a href="https://www.youronlinechoices.eu/" target="_blank" rel="noopener">youronlinechoices.eu</a> (EU).</li>
</ul>
<p>Note: blocking all cookies will impair site functionality, including comment posting and newsletter signup.</p>

<h2>5. Do Not Track</h2>
<p>Some browsers offer a "Do Not Track" signal. There is no universal standard for how sites should respond. Trendora currently does not respond differently to Do Not Track signals, but we honour opt-outs through our cookie banner and the industry opt-out pages above.</p>

<h2>6. Changes</h2>
<p>We may update this Cookie Policy as the tools we use evolve. The current version is always on this page with the "Last updated" date.</p>

<h2>7. Contact</h2>
<p>Questions? Email <a href="mailto:privacy@trendora.com">privacy@trendora.com</a>.</p>"""
)

# ---- DISCLAIMER ----
write_legal("disclaimer", "Disclaimer",
    "How to interpret the reviews, recommendations and information published on Trendora — what we stand behind, and what we don't.",
    "We work hard to make Trendora accurate, current and useful. We are also human, the world moves quickly, and reasonable people sometimes disagree with our conclusions.",
    """<h2>1. Editorial Opinion</h2>
<p>Articles on Trendora reflect the opinions of our editors at the time of publication. They are not statements of fact about the absolute merit of a product, service or experience, and they are not professional advice. Reasonable people may reach different conclusions; we encourage independent verification before making consequential purchases.</p>

<h2>2. No Professional Advice</h2>
<p>Trendora's content is provided for general informational and entertainment purposes only. Nothing on the site constitutes:</p>
<ul>
<li><strong>Financial advice.</strong> Consult a registered financial advisor for investment, tax or insurance decisions.</li>
<li><strong>Medical advice.</strong> Consult a qualified medical professional for diagnosis, treatment or wellness decisions.</li>
<li><strong>Legal advice.</strong> Consult a qualified attorney in your jurisdiction for legal questions.</li>
</ul>

<h2>3. Accuracy of Information</h2>
<p>We make reasonable efforts to confirm prices, specifications, availability and other factual claims at the time of publication. These details change frequently — sometimes within days. Always verify directly with the seller or service provider before relying on Trendora's reporting.</p>

<h2>4. Affiliate Links</h2>
<p>Trendora participates in affiliate programmes. We may earn a commission from qualifying purchases made via outbound links on the site, at no extra cost to you. Affiliate relationships do not affect our editorial judgment. For full disclosure, see our <a href="affiliate-disclosure.html">Affiliate Disclosure</a>.</p>

<h2>5. External Links</h2>
<p>We include outbound links to third-party websites for context, sources and shopping. We are not responsible for the content, accuracy, security or privacy practices of those websites. Visit them at your own risk.</p>

<h2>6. Sponsored Content</h2>
<p>Where content is sponsored, paid for or otherwise produced in collaboration with a brand, we clearly label it at the top of the article. Sponsored placements never determine the editorial verdict of organic reviews.</p>

<h2>7. User-Generated Content</h2>
<p>Comments, ratings and forum content represent the views of the individual contributors and do not represent the views of Trendora. We moderate user-generated content for compliance with our community rules but do not pre-screen every submission.</p>

<h2>8. Limitation of Liability</h2>
<p>To the fullest extent permitted by applicable law, Trendora and its editors disclaim all warranties, express or implied, in connection with the site and its content, and shall not be liable for any loss or damage arising from your use of, or reliance on, anything published here.</p>

<h2>9. Contact</h2>
<p>Spotted an inaccuracy? We genuinely want to know. Email <a href="mailto:editor@trendora.com">editor@trendora.com</a> and we will review and correct as needed.</p>"""
)

# ---- DMCA ----
write_legal("dmca", "DMCA Notice & Takedown Policy",
    "How copyright holders can submit a DMCA takedown notice — and how we respond.",
    "Trendora respects intellectual property rights and complies with the Digital Millennium Copyright Act (DMCA). This page explains how to submit a takedown notice.",
    """<h2>1. Notice of Copyright Infringement</h2>
<p>If you believe content on Trendora infringes your copyright, please send a written notice that includes:</p>
<ol>
<li>Your full legal name and contact details (email, phone, address).</li>
<li>A description of the copyrighted work you believe has been infringed.</li>
<li>The exact URL on Trendora where the allegedly infringing material appears.</li>
<li>A statement that you have a good-faith belief that the use is not authorized by the copyright owner, its agent or the law.</li>
<li>A statement, under penalty of perjury, that the information in your notice is accurate and that you are the copyright owner or are authorized to act on the owner's behalf.</li>
<li>A physical or electronic signature.</li>
</ol>

<h2>2. Where to Send the Notice</h2>
<p>Email: <a href="mailto:dmca@trendora.com">dmca@trendora.com</a><br>Subject line: "DMCA Takedown — Trendora"</p>

<h2>3. Counter-Notice</h2>
<p>If you believe material was removed in error, you may submit a counter-notice with the following:</p>
<ol>
<li>Your full legal name and contact details.</li>
<li>Identification of the material removed and the URL where it appeared.</li>
<li>A statement, under penalty of perjury, that you have a good-faith belief the material was removed as a result of mistake or misidentification.</li>
<li>Your consent to the jurisdiction of the federal courts in the district where you reside (or, if outside the US, of any judicial district in which Trendora may be found).</li>
<li>A physical or electronic signature.</li>
</ol>

<h2>4. Repeat Infringers</h2>
<p>Accounts of users who repeatedly infringe copyright may be terminated.</p>

<h2>5. False Claims</h2>
<p>Submitting a false DMCA notice or counter-notice may expose you to liability for damages. Please consult an attorney before submitting if you are uncertain.</p>"""
)

# ---- ABOUT US ----
write_legal("about", "About Trendora",
    "Who we are, how we operate, and the values that shape every story we publish.",
    "Trendora is an independent reviews and lifestyle hub. We exist to help you make better buying decisions, faster, and to celebrate the things worth celebrating in 2026.",
    """<h2>Our Story</h2>
<p>Trendora was founded in 2021 by a small group of writers and product enthusiasts who were tired of the affiliate-heavy, opinion-light review landscape that had taken over the early-2020s internet. We started with a simple thesis: if a review is written for the search engine, the reader can tell. And if a review is written for the reader, the search engine eventually rewards it anyway. Five years later, we are still operating on that bet.</p>

<h2>What We Cover</h2>
<p>Our team publishes across technology, travel, lifestyle, home and kitchen, health, education, software and fashion. We focus on the parts of each category that matter to readers shopping with limited time and finite budgets — the brands that punch above their price, the categories where the marketing has outrun the reality, and the recommendations that hold up across multiple seasons of testing.</p>

<h2>How We Work</h2>
<p>Every review on Trendora is written by a human editor with personal use experience of the product or, where personal testing is not possible, with declared sourcing from credible reference reviews. We disclose affiliate relationships clearly. We refuse content placements that try to pre-determine our verdict. We update reviews when products change — and we mark every update with a fresh date stamp.</p>

<h2>Editorial Independence</h2>
<p>Brand relationships of any kind — affiliate commissions, sponsored placements, brand events — do not influence our editorial conclusions. Sponsored content is labelled clearly. Affiliate links appear only where the product would have been recommended on its merits. Our editors are insulated from commercial conversations during the writing process.</p>

<h2>Our Team</h2>
<p>Trendora is a small editorial team headquartered in New York with contributors across the United States, the United Kingdom and Singapore. We are united by a love of well-designed products, well-told stories and the boring discipline of getting facts right. Our editors include former journalists, product reviewers, software engineers and travel writers. We are always open to collaborations with thoughtful freelance contributors who share our values.</p>

<h2>Get in Touch</h2>
<p>For story tips, corrections, feedback or partnerships, write to us via the <a href="contact.html">contact page</a> or email <a href="mailto:hello@trendora.com">hello@trendora.com</a>. We read every message and try to respond within two working days.</p>"""
)

# ---- CONTACT ----
write_legal("contact", "Contact Trendora",
    "Get in touch with our editorial team, partnerships team or support team — and how we route different kinds of messages.",
    "We love hearing from readers. Here is how to reach the right person, and what to expect on response times.",
    """<h2>Editorial Inquiries</h2>
<p>For story tips, corrections, factual errors and review requests, email <a href="mailto:editor@trendora.com">editor@trendora.com</a>. Please include the URL of the article in question for corrections.</p>

<h2>Partnerships and Advertising</h2>
<p>For sponsorships, native content, newsletter placements and brand partnerships, email <a href="mailto:partnerships@trendora.com">partnerships@trendora.com</a>. We respond to commercial inquiries within five working days. See our <a href="advertise.html">Advertise</a> page for what we offer and what we decline.</p>

<h2>Press</h2>
<p>For press inquiries, embargoed launches and product loan requests, email <a href="mailto:press@trendora.com">press@trendora.com</a>. We accept embargoes when relevant and consistent with our editorial standards.</p>

<h2>Legal</h2>
<p>For legal notices, including DMCA takedowns, email <a href="mailto:legal@trendora.com">legal@trendora.com</a>. See our <a href="dmca.html">DMCA</a> page for the takedown procedure.</p>

<h2>Privacy</h2>
<p>To exercise your data-protection rights or ask about our privacy practices, email <a href="mailto:privacy@trendora.com">privacy@trendora.com</a>. See our <a href="privacy-policy.html">Privacy Policy</a> for the full rights inventory.</p>

<h2>Postal Address</h2>
<p>Trendora Media LLC<br>244 Madison Avenue, Suite 1207<br>New York, NY 10016<br>United States</p>

<h2>Phone</h2>
<p>+1 (646) 893-7821<br>Monday–Friday, 9:00 AM – 6:00 PM ET</p>

<h2>General Email</h2>
<p><a href="mailto:hello@trendora.com">hello@trendora.com</a></p>

<h2>Response Times</h2>
<p>Editorial inquiries — two working days.<br>Partnership inquiries — five working days.<br>Legal and privacy — within 30 days as required by applicable law, and usually sooner.</p>"""
)

# ---- ADVERTISE ----
write_legal("advertise", "Advertise with Trendora",
    "Display, native and partnership opportunities at Trendora — our audience, our standards and what we do not accept.",
    "Trendora reaches a discerning audience of buyers, builders and travellers across the United States, Canada, the United Kingdom and a growing global readership. Here is how we partner with brands.",
    """<h2>Our Audience</h2>
<p>Trendora's readers are decision-stage buyers researching purchases in tech, lifestyle and travel. They skew 25 to 45, urban, and over-index on disposable-income spend in our coverage categories. Our largest geographies are the United States, Canada, the United Kingdom, Australia and India.</p>

<h2>Inventory We Offer</h2>
<ul>
<li><strong>Display advertising</strong> via Google AdSense and direct-sold standard formats including leaderboard, sticky sidebar and in-article units.</li>
<li><strong>Native sponsored content</strong> developed in collaboration with our editors, clearly labelled as sponsored at the top of the article.</li>
<li><strong>Newsletter placements</strong> in The Trendora Brief, our Sunday round-up.</li>
<li><strong>Affiliate partnerships</strong> via established networks and direct programmes.</li>
<li><strong>Brand events</strong> — limited annual quota, by invitation.</li>
</ul>

<h2>What We Decline</h2>
<p>To preserve reader trust and comply with Google AdSense and other publisher policies, we do not accept advertising in the following categories:</p>
<ul>
<li>Tobacco, recreational drugs and related paraphernalia.</li>
<li>Weapons, firearms or ammunition.</li>
<li>Adult content or services.</li>
<li>Gambling that is not legally and properly licensed in the user's jurisdiction.</li>
<li>Cryptocurrency offerings that lack clear regulatory standing.</li>
<li>Health products making medical claims without recognised regulatory clearance.</li>
<li>Misleading "miracle" diet or supplement claims.</li>
<li>Politically partisan campaign advertising.</li>
</ul>

<h2>Editorial Firewall</h2>
<p>Our commercial team is structurally separate from our editorial team. Commercial relationships do not influence organic editorial coverage. Sponsored content is labelled clearly and may be edited by our editorial team to meet quality standards. We retain final editorial control over all native content.</p>

<h2>Disclosure</h2>
<p>All paid placements are disclosed in accordance with FTC, ASCI and equivalent guidance. Affiliate relationships are disclosed in line with our <a href="affiliate-disclosure.html">Affiliate Disclosure</a>.</p>

<h2>Get a Media Kit</h2>
<p>Email <a href="mailto:partnerships@trendora.com">partnerships@trendora.com</a> with a short note about your brand and goals. We will send our current media kit, rate card and editorial calendar within five working days.</p>"""
)

# ---- EDITORIAL POLICY ----
write_legal("editorial-policy", "Editorial Policy",
    "How Trendora writes, fact-checks, updates and corrects its content — the standards behind every story.",
    "Editorial integrity is the only product Trendora actually sells. This page documents the standards we hold ourselves to and how we handle the moments when we fall short.",
    """<h2>Independence</h2>
<p>Trendora editors operate independently of our commercial team. Brands do not pre-approve coverage. Sponsored content is clearly labelled and reviewed for accuracy by editors before publication. We decline coverage agreements that require positive verdicts or copy approval.</p>

<h2>Sourcing</h2>
<p>We prefer first-hand testing wherever possible. Where first-hand testing is not feasible, we rely on credible secondary sources, properly attributed. We name our sources unless safety or legal reasons require otherwise.</p>

<h2>Fact-Checking</h2>
<p>Every published article passes through a second editor before going live. Numerical claims, product specifications, prices and dates are verified against primary sources. We do not publish numbers we cannot stand behind.</p>

<h2>Corrections</h2>
<p>When we get something wrong, we correct it visibly. Substantive corrections are noted at the bottom of the article with a date and a brief explanation. Minor typo fixes are made silently. We do not unpublish articles to hide mistakes.</p>

<h2>Updates</h2>
<p>Many of our reviews cover products that evolve over time. We update articles when meaningful changes occur — new firmware, new prices, new competitors, new field testing. Each update bears a fresh date and a short note explaining what changed.</p>

<h2>Conflicts of Interest</h2>
<p>Editors disclose any personal stake in companies they cover — investments, family ties, prior employment. Where a meaningful conflict exists, we either disclose prominently or reassign coverage.</p>

<h2>AI Assistance</h2>
<p>Our editors use AI assistants for research support, drafting and copy-editing. Final editorial judgment, fact-checking and the verdict in every review remain human responsibilities. We do not publish AI-generated content as the work of human bylines. AI-assisted reporting is identified where applicable.</p>

<h2>Comments and Community</h2>
<p>We welcome reader feedback and disagreement. We moderate comments for civility, relevance and compliance with applicable law. We do not censor honest disagreement with our verdicts.</p>

<h2>Get in Touch</h2>
<p>Concerns about a specific piece of coverage? Email <a href="mailto:editor@trendora.com">editor@trendora.com</a>. We take editorial concerns seriously and respond within two working days.</p>"""
)

# ---- AFFILIATE DISCLOSURE ----
write_legal("affiliate-disclosure", "Affiliate Disclosure",
    "How affiliate links work at Trendora, which programmes we participate in and how we keep editorial conclusions independent.",
    "Trendora participates in affiliate programmes. When you click certain links and make a qualifying purchase, we may earn a commission — at no additional cost to you.",
    """<h2>FTC, ASCI and Equivalent Compliance</h2>
<p>We disclose affiliate relationships in compliance with US Federal Trade Commission guidance, the Advertising Standards Council of India (ASCI), the UK Competition and Markets Authority and equivalent rules in other markets. This page is one of those disclosures; we also note affiliate relationships inline within articles where applicable.</p>

<h2>Programmes We Participate In</h2>
<ul>
<li>Amazon Associates (multiple regional storefronts).</li>
<li>Major affiliate networks including Impact, CJ Affiliate, Awin, Rakuten and Admitad.</li>
<li>Direct merchant programmes where they offer better tracking, attribution or commercial terms.</li>
</ul>

<h2>How It Works</h2>
<p>When you click an outbound link on Trendora and complete a qualifying purchase, the merchant pays Trendora a commission. The price you pay is the same as it would be without our link. Commission rates vary by merchant and category — we never disclose individual rates publicly, but we treat commission size as one of the least important inputs into our coverage decisions.</p>

<h2>Editorial Firewall</h2>
<p>Affiliate relationships do not influence our verdicts. We have published critical reviews of products from merchants whose programmes we participate in, and we have recommended products from merchants whose programmes we do not participate in. The reader is the customer; everything else is downstream.</p>

<h2>Amazon Associates Disclosure</h2>
<p>Trendora is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon and other regional Amazon storefronts. As an Amazon Associate we earn from qualifying purchases.</p>

<h2>Questions?</h2>
<p>If anything about how we disclose affiliate relationships is unclear, write to us at <a href="mailto:editor@trendora.com">editor@trendora.com</a>. We will explain and, if needed, improve the disclosure.</p>"""
)

print("All compliance / info pages generated.")
