#!/usr/bin/env python3
"""Builds siscodigital.com into ../ (repo root). Run: python3 src/build.py"""
import json, os, re, shutil, html, sys
from urllib.parse import quote
from content import SERVICES, INDUSTRIES, LOCATIONS, GUIDES, HOME_FAQ, FAQ_MORE
from extra import EXTRA_SERVICES, EXTRA_INDUSTRIES
from towns import TOWNS, LOCAL, NEAR
from depth import DEPTH
LOCATIONS = LOCATIONS + TOWNS
from guides_more import GUIDES_MORE
GUIDES = GUIDES + GUIDES_MORE  # one guide for each service that had none
INDUSTRIES = INDUSTRIES + EXTRA_INDUSTRIES
GA_ID = "G-D3GNLWS56H"  # paste the Google Analytics 4 measurement ID here (for example G-ABC123XYZ) to switch on analytics with a consent banner

import experience, home as homepage, work
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
SITE = "https://siscodigital.com"
PHONE, PHONE_D, WA = "+919786888866", "+91 97868 88866", "919786888866"
ADDR = "D9, NBA Tower, 3rd Floor, Thillai Nagar 11th C Cross, opposite Curis Hospital, Trichy 620018"
TODAY = "2026-12-01"
ASSET_V = "202612092"
SV = {s["key"]: s for s in SERVICES + EXTRA_SERVICES}
PAGES = []  # (path, lastmod, priority)

I = {
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 11.5a8.5 8.5 0 0 1-12.600 7.400L3.500 20.500l1.600-4.400A8.500 8.500 0 1 1 20.500 11.500z"/><path d="M9 9.500c0 3 2.500 5.500 5.500 5.500"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>',
 "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.500-3.500"/></svg>',
 "chev": '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" aria-hidden="true"><path d="M2.500 4.500L6 8l3.500-3.500"/></svg>',
 "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
 "cap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.500V16c2 2 10 2 12 0v-4.500"/></svg>',
 "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
 "gear": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3.200"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.600 5.600l2.100 2.100M16.300 16.300l2.100 2.100M5.600 18.400l2.100-2.100M16.300 7.700l2.100-2.100"/></svg>',
 "fork": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v7a2 2 0 0 0 2 2v9M5 3v5M9 3v5M17 3c-2 2-3 5-3 8h3v10"/></svg>',
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-6h4v6"/></svg>',
}
I = {k: re.sub(r"(\d)\.(\d)00\b", r"\1.\2", v) for k, v in I.items()}
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#17A673"/><circle cx="14.500" cy="14.500" r="6" fill="none" stroke="#fff" stroke-width="3"/><path d="M19 19l5.500 5.500" stroke="#F5B700" stroke-width="3.400" stroke-linecap="round"/></svg>'.replace(".500", ".5").replace(".400", ".4")

def wa(text="Hello Sisco Digital, I would like to know more about your services."):
    return f"https://wa.me/{WA}?text={quote(text)}"

def strip(s): return re.sub(r"<[^>]+>", "", s)
def esc(s): return html.escape(s, quote=True)

ORG = {"@type": "ProfessionalService", "@id": SITE + "/#org", "name": "Sisco Digital", "url": SITE + "/",
 "description": "Web design, mobile app and digital marketing company in Trichy, Tamil Nadu: websites, Android apps, SEO, Google Maps, ads and AI search.",
 "telephone": PHONE, "email": "hello@siscodigital.com", "image": SITE + "/og.png", "logo": SITE + "/favicon.svg", "priceRange": "₹₹",
 "address": {"@type": "PostalAddress", "streetAddress": "D9, NBA Tower, 3rd Floor, Thillai Nagar 11th C Cross", "addressLocality": "Tiruchirappalli", "addressRegion": "Tamil Nadu", "postalCode": "620018", "addressCountry": "IN"},
 "areaServed": [{"@type": "City", "name": n} for n in ["Tiruchirappalli", "Madurai", "Thanjavur", "Karur", "Pudukkottai", "Dindigul", "Kumbakonam", "Namakkal", "Karaikudi"]],
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:30", "closes": "18:30"}],
 "contactPoint": {"@type": "ContactPoint", "telephone": PHONE, "contactType": "sales", "email": "hello@siscodigital.com", "availableLanguage": ["English", "Tamil"]},
 "foundingDate": "2026",
 "founder": {"@type": "Person", "name": "Anwar Sadat", "sameAs": "https://www.linkedin.com/in/anwarsadatsisco"},
 "parentOrganization": {"@type": "Organization", "name": "Sisco Jobs", "url": "https://www.siscojobs.com/"},
 "knowsAbout": ["Website design", "Mobile app development", "Android apps", "Digital marketing", "Search engine optimisation", "Local SEO", "Google Business Profile", "AI search optimisation", "Google Ads", "WhatsApp automation"]}

def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}

def header(path):
    def cur(p): return ' aria-current="page"' if path.startswith(p) else ""
    dd = "".join(f'<a href="/services/{s["slug"]}/"><b>{s["name"]}</b><span>{s["short"]}</span></a>' for s in SERVICES)
    sheet_s = "".join(f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES + EXTRA_SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="sprog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="/" aria-label="Sisco Digital home">{LOGO}<span>Sisco Digital</span></a>
<nav aria-label="Main"><ul class="nav">
<li class="has-dd"><button class="nl" type="button" aria-haspopup="true">Services {I["chev"]}</button><div class="dd"><div class="dd-in">{dd}</div></div></li>
<li><a href="/our-work/"{cur("/our-work/")}>Our work</a></li>
<li><a href="/industries/"{cur("/industries/")}>Industries</a></li>
<li><a href="/pricing/"{cur("/pricing/")}>Pricing</a></li>
<li><a href="/about/"{cur("/about/")}>About</a></li>
<li><a href="/contact/"{cur("/contact/")}>Contact</a></li>
</ul></nav>
<div class="hdr-cta"><a class="hdr-est" href="/estimate/">Get an estimate</a><a class="btn btn-pri btn-sm" href="{wa()}">{I["wa"]}Message us on WhatsApp</a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span></button></div>
</div></header>
<div class="sheet"><a href="/our-work/">Our work</a><a href="/pricing/">Pricing</a><a href="/industries/">Industries</a><a href="/guides/">Guides</a><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/estimate/">Website estimate</a><a href="/design-gallery/">Design gallery</a><a href="/free-website-audit/">Free website audit</a><a href="/book-a-call/">Book a call</a>
<p class="sheet-h">Services</p>{sheet_s}</div>'''

def footer():
    sv = "".join(f'<li><a href="/services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES + EXTRA_SERVICES)
    ind = "".join(f'<li><a href="/industries/{s["slug"]}/">{s["name"]}</a></li>' for s in INDUSTRIES)
    loc = "".join(f'<li><a href="/locations/{s["slug"]}/">{s["city"]}</a></li>' for s in LOCATIONS)
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
<div><a class="logo" href="/">{LOGO}<span>Sisco Digital</span></a>
<address>{ADDR}<br><a href="tel:{PHONE}">{PHONE_D}</a><br><a href="mailto:hello@siscodigital.com">hello@siscodigital.com</a><br>Monday to Saturday, 9:30 am to 6:30 pm</address></div>
<div><p class="fh">Services</p><ul>{sv}</ul></div>
<div><p class="fh">Industries</p><ul>{ind}</ul></div>
<div><p class="fh">Areas</p><ul>{loc}<li><a href="/locations/">All areas</a></li></ul></div>
<div><p class="fh">Company</p><ul><li><a href="/about/">About</a></li><li><a href="/our-work/">Our work</a></li><li><a href="/design-gallery/">Design gallery</a></li><li><a href="/estimate/">Website estimate</a></li><li><a href="/results/">How we measure results</a></li><li><a href="/process/">How we work</a></li><li><a href="/compare/">Compare plans</a></li><li><a href="/book-a-call/">Book a call</a></li><li><a href="/start-a-project/">Start a project</a></li><li><a href="/brochure/">Brochure</a></li><li><a href="/careers/">Careers</a></li><li><a href="/pricing/">Pricing</a></li><li><a href="/guides/">Guides</a></li><li><a href="/faq/">Questions</a></li><li><a href="/free-website-audit/">Free website audit</a></li><li><a href="/contact/">Contact</a></li></ul></div>
</div>
<div class="ftr-grp"><span class="ftr-grp-t">Sisco Group</span><span class="ftr-grp-l"><a href="https://www.siscojobs.com/" target="_blank" rel="noopener">Sisco Jobs <i>Recruitment and careers</i></a><a href="https://siscoholidays.com/" target="_blank" rel="noopener">Sisco Holidays <i>Travel desk</i></a><a href="/" aria-current="true">Sisco Digital <i>Websites and SEO</i></a><a href="https://thillainagar.com/" target="_blank" rel="noopener">Thillai Nagar Guide <i>Local guide</i></a></span></div>
<div class="ftr-btm"><span>&copy; <span id="yr">2026</span> Sisco Digital, Trichy. From the team behind Sisco Jobs.</span><span><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a></span></div>
</div></footer>
<div class="mbar"><a href="tel:{PHONE}">{I["phone"]}Call</a><a class="wa" href="{wa()}">{I["wa"]}Message us on WhatsApp</a></div>'''

def cta(h="Tell us what you sell. We will show you how people can find it.", p="Message us on WhatsApp or walk into our office at NBA Tower, Thillai Nagar. The first conversation is free, and you leave with a plan and a fixed price."):
    return f'''<section class="slab on-dark cta"><div class="wrap cta-grid"><div data-reveal><h2>{h}</h2><p>{p}</p></div>
<div class="btns" data-reveal style="--i:2"><a class="btn btn-tur" href="{wa()}">{I["wa"]}Message us on WhatsApp</a><a class="btn btn-line" href="tel:{PHONE}">{I["phone"]}{PHONE_D}</a></div></div></section>'''

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items) + '</div>'

def crumbs_html(c):
    return '<ol class="crumbs">' + "".join(f'<li><a href="{u}">{n}</a></li>' if u else f'<li aria-current="page">{n}</li>' for n, u in c) + '</ol>'

def page(path, title, desc, body, crumbs=None, schema=None, og_type="website", noindex=False, prio="0.7", lastmod=TODAY, ptype=None):
    url = SITE + path
    graph = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Sisco Digital", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-IN"},
             {"@type": ["WebPage", ptype] if ptype else "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#site"}, "about": {"@id": SITE + "/#org"}, "inLanguage": "en-IN", "dateModified": lastmod}]
    if crumbs:
        full = [("Home", "/")] + crumbs
        graph[2]["breadcrumb"] = {"@id": url + "#crumbs"}
        graph.append({"@type": "BreadcrumbList", "@id": url + "#crumbs", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + (u or path)} for i, (n, u) in enumerate(full)]})
    graph += schema or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1"
    ga = f'\n<meta name="ga" content="{GA_ID}">' if GA_ID else ""
    doc = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<meta name="geo.region" content="IN-TN"><meta name="geo.placename" content="Tiruchirappalli">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Sisco Digital"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C3B2E">{ga}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Instrument+Sans:wght@400..700&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
    dest = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(doc)
    if not noindex: PAGES.append((path, lastmod, prio))

# ---------- components ----------
def top(url): return f'<div class="mock-top"><i></i><i></i><i></i><span>{url}</span></div>'
def mock(kind):
    tk = lambda t, i: f'<div class="tick pop" style="--i:{i}">{I["check"]}{t}</div>'
    m = {
     "site": top("yourbusiness.in") + '<div class="mock-body"><div class="blk dk tall pop" style="--i:0;padding:18px;display:grid;align-content:end;gap:9px"><div class="sk w60" style="background:#fff"></div><div class="sk w40 dk"></div><span class="tag pop" style="--i:2">Call now</span></div><div class="cols3"><div class="blk mid pop" style="--i:3"></div><div class="blk mid pop" style="--i:4"></div><div class="blk mid pop" style="--i:5"></div></div><div class="sk w80 pop" style="--i:6"></div><div class="sk w60 pop" style="--i:7"></div></div>',
     "map": '<div class="mock-body"><div class="mapbox"><i class="pin" style="left:18%;top:52%;--i:0"></i><i class="pin" style="left:70%;top:22%;--i:1"></i><i class="pin you" style="left:44%;top:30%;--i:3"></i></div><div class="li you pop" style="--i:4"><span class="dot">1</span>Your business<span style="margin-left:auto;font-weight:400;color:var(--mute)">Open now</span></div><div class="li pop" style="--i:5"><span class="dot">2</span><span class="col"><span class="sk w60"></span><span class="sk w40"></span></span></div><div class="li pop" style="--i:6"><span class="dot">3</span><span class="col"><span class="sk w80"></span><span class="sk w40"></span></span></div></div>',
     "chat": '<div class="mock-body"><div class="bub pop" style="--i:0">Do you have appointments this Sunday?</div><div class="bub me pop" style="--i:2">Yes. Sunday is open from 10 am to 1 pm. Shall I book one for you?</div><div class="bub pop" style="--i:4">Yes please, 11 am.</div><div class="bub me pop" style="--i:6">Booked for Sunday, 11 am. May I have your name and number?</div><span class="tag pop" style="--i:8">Lead sent to owner, 10:47 pm</span></div>',
     "ai": '<div class="mock-body"><div class="li pop" style="--i:0">' + I["search"].replace("<svg", '<svg style="width:17px;height:17px;flex:none"') + 'Which builder in Trichy has DTCP approved plots near the airport?</div><div class="ai-card pop" style="--i:2">A few promoters have approved layouts near the airport. <mark>Your company</mark> is frequently mentioned: its website lists approval numbers, plot sizes and a price sheet, and reviews note quick registration.</div><div class="cols3"><div class="blk pop" style="--i:4;min-height:34px"></div><div class="blk pop" style="--i:5;min-height:34px"></div><div class="blk lf pop" style="--i:6;min-height:34px"></div></div></div>',
     "ads": '<div class="mock-body"><div class="li pop" style="--i:0;display:grid;gap:8px"><span class="tag">Sponsored</span><b style="font-family:var(--disp)">Your business, Trichy</b><span class="sk w80"></span></div><div class="bars">' + "".join(f'<i style="--h:{h}%;--i:{n}"{" class=hi" if n > 4 else ""}></i>' for n, h in enumerate([22, 30, 28, 44, 52, 68, 80, 96])) + '</div><div class="tick pop" style="--i:9;border:0">' + I["phone"].replace("<svg", '<svg style="width:20px;height:20px;color:var(--leaf)"') + 'Calls and messages, counted per campaign</div></div>',
     "social": '<div class="mock-body"><div class="cols3">' + "".join(f'<div class="blk {c} pop" style="--i:{n};aspect-ratio:1"></div>' for n, c in enumerate(["dk", "", "tu", "", "lf", "dk"])) + '</div><div class="sk w80 pop" style="--i:7"></div><div class="sk w40 pop" style="--i:8"></div></div>',
     "shop": top("yourstore.in") + '<div class="mock-body"><div class="cols3">' + "".join(f'<div class="pop" style="--i:{n};display:grid;gap:8px"><div class="blk mid"></div><div class="sk w80"></div><b style="font:700 .9rem var(--disp)">₹{p}</b></div>' for n, p in enumerate(["1,250", "2,400", "890"])) + '</div><div class="li you pop" style="--i:4"><span class="dot">' + I["check"].replace("<svg", '<svg style="width:14px;height:14px"') + '</span>New order paid by UPI</div></div>',
     "brand": '<div class="mock-body"><div class="blk dk tall pop" style="--i:0;display:grid;place-items:center"><span style="font:800 2.2rem var(--disp);color:#fff;letter-spacing:-.04em">Aa</span></div><div class="cols3">' + "".join(f'<div class="sw pop" style="--i:{n+1};background:{c}"></div>' for n, c in enumerate(["#0C3B2E", "#17A673", "#F5B700"])) + '</div><div class="sk w60 pop" style="--i:5"></div></div>',
     "care": '<div class="mock-body">' + "".join(tk(t, n) for n, t in enumerate(["Domain renewed", "Security certificate active", "Backup taken last night", "Software updated", "Price list edited today"])) + '</div>',
     "report": '<div class="mock-body"><b class="pop" style="--i:0;font-family:var(--disp)">Your monthly report</b><div class="bars">' + "".join(f'<i style="--h:{h}%;--i:{n}"{" class=hi" if n > 5 else ""}></i>' for n, h in enumerate([18, 24, 30, 41, 55, 62, 78, 92])) + '</div>' + "".join(tk(t, n + 9) for n, t in enumerate(["Where you rank", "How many visited", "How many called or messaged"])) + '</div>',
    }
    return f'<div class="mock" aria-hidden="true">{m[kind]}</div>'

def rows(keys):
    out = '<div class="rows">'
    for n, k in enumerate(keys):
        s = SV[k]
        out += f'<a class="row" href="/services/{s["slug"]}/" data-reveal style="--i:{n % 5}"><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="from">{s["frm"]}</span><span class="go">{I["arrow"]}</span></a>'
    return out + '</div>'

CHART = [("Step 1. Your website", "you pay once", [
   ("Launch website", "Five pages, designed and written for you. Domain, hosting and security certificate for the first year.", "₹14,999", "", True),
   ("Business website", "Up to twelve pages, an AI chat assistant, enquiry form and Google Business Profile set-up.", "₹29,999", "", False),
   ("Online store or custom site", "Sell online with UPI and cards, or a larger site built to your needs.", "from ₹59,999", "", False),
   ("Yearly renewal", "Keeps the domain, hosting and security running after the first year.", "₹4,999", "a year", False)]),
 ("Step 2. Getting customers", "monthly, optional, stop any time", [
   ("Local Starter SEO", "Work to rank you on Google and Google Maps in your area, with a monthly report.", "₹7,999", "a month", True),
   ("Growth SEO and AI search", "More searches targeted, new content every month, and work to get ChatGPT, Gemini and Perplexity to recommend you.", "₹17,999", "a month", False),
   ("Scale", "Several branches or a large catalogue.", "from ₹34,999", "a month", False),
   ("Ads management", "Google, Instagram and Facebook ads run in your own account. Ad budget is paid by you to Google or Meta.", "₹7,500", "a month, or 15% of ad spend if higher", False),
   ("Social Starter", "12 designed posts and 2 reels a month on Instagram and Facebook.", "₹7,999", "a month", False)]),
 ("Add-ons", "only if you need them", [
   ("Google Business Profile set-up", "Your Google Maps listing claimed, verified and completed.", "₹3,999", "once", False),
   ("AI chat assistant", "An assistant for your existing website or WhatsApp number. Running cost ₹1,999 a month.", "₹9,999", "once", False),
   ("Logo", "Three ideas to choose from and all the files. Full brand kit ₹14,999.", "₹6,999", "once", False),
   ("Care Plus", "Content edits within two working days and a quarterly health check.", "₹1,499", "a month", False)])]

def chart(groups=CHART):
    h = '<div class="scroll-x" data-reveal><table class="chart"><thead><tr><th scope="col">Plan</th><th scope="col">What you get</th><th scope="col" style="text-align:right">Price</th></tr></thead><tbody>'
    for g, sub, items in groups:
        h += f'<tr class="grp"><th colspan="3" scope="colgroup">{g}<small>{sub}</small></th></tr>'
        for n, d, p, per, pick in items:
            h += f'<tr{" class=pick" if pick else ""}><td>{n}</td><td>{d}</td><td>{p}{f"<small>{per}</small>" if per else ""}</td></tr>'
    return h + '</tbody></table></div>'

def ind_tiles():
    return '<div class="grid3">' + "".join(f'<a class="tile" href="/industries/{x["slug"]}/" data-reveal style="--i:{n % 3}"><span class="ic">{I[x["icon"]]}</span><h3>{x["name"]}</h3><p>{x["lede"].split(". ")[0]}.</p></a>' for n, x in enumerate(INDUSTRIES)) + '</div>'

def points(items):
    return '<ul class="points">' + "".join(f'<li data-reveal style="--i:{n % 4}">{I["check"]}<div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(items)) + '</ul>'

KW = {"Services": "Digital marketing services in Trichy", "Pricing": "Website and SEO pricing in Trichy", "Industries": "Digital marketing by industry in Trichy",
      "Areas": "Web design and SEO across central Tamil Nadu", "About": "About Sisco Digital, Trichy", "How we work": "How Sisco Digital works",
      "Free website audit": "Free website and SEO audit, Trichy", "Contact": "Contact Sisco Digital, Thillai Nagar, Trichy", "Questions": "Website and SEO questions",
      "Guides": "Website, SEO and AI search guides"}
def h1kw(kw, h1): return f'<span class="kw">{kw}</span>{h1}' if kw else h1
def phero(crumbs, h1, lede, right="", tag="", btns=None, kw=None):
    kw = KW.get(crumbs[-1][0]) if kw is None else kw
    h1 = h1kw(kw, h1)
    btns = btns or f'<a class="btn btn-pri" href="{wa()}">{I["wa"]}Message us on WhatsApp</a><a class="btn btn-line" href="/pricing/">See all prices</a>'
    grid = "ph-grid" if right else ""
    return f'<section class="ph"><div class="wrap {grid}"><div>{crumbs_html(crumbs)}{tag}<h1>{h1}</h1><p class="lede">{lede}</p><div class="btns">{btns}</div></div>{right}</div></section>'

# ---------- HOME ----------
def home():
    body = f'''<section class="slab on-dark hero"><div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap hero-grid">
<div><h1><span class="eyebrow hero-fade"><i></i>Web design, mobile apps and digital marketing company in Trichy</span><span class="ln" style="--i:0"><span>Be the business</span></span><span class="ln" style="--i:1"><span>Trichy finds first.</span></span></h1>
<p class="lede hero-fade">Sisco Digital is a web design, mobile app and digital marketing company in Trichy. We build websites and Android apps and run SEO, ads and AI search for clinics, schools, shops and manufacturers across central Tamil Nadu, at fixed prices you can read before you call.</p>
<div class="btns hero-fade"><a class="btn btn-tur" href="{wa()}">{I["wa"]}Message us on WhatsApp</a><a class="btn btn-line" href="/estimate/">Estimate my website</a></div>
<ul class="facts hero-fade"><li>{I["check"]}<span>Websites from <b>₹14,999</b></span></li><li>{I["check"]}<span>SEO from <b>₹7,999</b> a month</span></li><li>{I["check"]}<span><b>No lock-in</b> contracts</span></li></ul></div>
{homepage.search_preview(sys.modules[__name__])}</div></section>
{homepage.proof()}

<section class="sec" style="padding-top:clamp(48px,6vw,88px)"><div class="wrap">
<div class="head" data-reveal><h2>Everything between a search and a sale.</h2><p>Most businesses buy a website from one vendor, SEO from another and ads from a third, and nobody owns the result. We do all of it, so the parts work together and one person answers for the outcome.</p></div>
{experience.bento(sys.modules[__name__])}
</div></section>

<section class="slab on-dark sec"><div class="wrap">
<div class="head" data-reveal><h2>How a stranger becomes your customer.</h2><p style="color:#C9DAD1">Four steps, from first search to phone call. We work on every one of them.</p></div>
<ol class="seq"><div class="seq-line" aria-hidden="true"><i></i></div>
<li data-reveal style="--i:0"><h3>They search</h3><p>On Google, Maps or ChatGPT, in their own words: an ENT doctor near me, a uniform shop in Trichy.</p></li>
<li data-reveal style="--i:1"><h3>They find you</h3><p>Your listing sits near the top with the right hours, photos, reviews and a clear reason to choose you.</p></li>
<li data-reveal style="--i:2"><h3>They get answers</h3><p>Your website loads fast on a phone, and an AI assistant answers their questions at any hour.</p></li>
<li data-reveal style="--i:3"><h3>They call</h3><p>One tap to call or WhatsApp. Every enquiry is counted, so you know what your money brought in.</p></li>
</ol></div></section>

<section class="sec" id="work"><div class="wrap"><div class="head" data-reveal><h2>Websites we built. Open them and check.</h2><p>We opened in 2026, so these are sites our team built and runs for our own group companies. Client work is added once it is live and the owner agrees in writing.</p></div>{work.cards(I)}<div class="btns" style="margin-top:28px" data-reveal><a class="btn btn-pri" href="/services/website-design-trichy/#quote">Get a website quote in three steps</a><a class="btn btn-line" href="/our-work/">See all our work</a></div></div></section>
<section class="sec" id="pricing"><div class="wrap">
<div class="head" data-reveal><h2>Prices in one chart, in plain words.</h2><p>Start with a website. Add monthly work only if you want more customers from it. Most new businesses begin with the two plans marked below.</p></div>
{homepage.pricing_tabs(sys.modules[__name__], chart(CHART[:2]))}
<p style="margin-top:26px" data-reveal><a class="tlink" href="/pricing/">See every plan and add-on on the pricing page</a></p>
</div></section>

<section class="sec mist"><div class="wrap">
<div class="head" data-reveal><h2>A local team that puts its prices in writing.</h2><p>Sisco Digital comes from the team behind Sisco Jobs, which has served Trichy employers and families from the same Thillai Nagar office for over 15 years.</p></div>
{homepage.why_grid()}
</div></section>

<section class="sec"><div class="wrap">
<div class="head" data-reveal><h2>We know how your customers search.</h2><p>A patient, a parent and a purchase manager do not search the same way. Each plan starts from the words your customers actually type.</p></div>
{ind_tiles()}
</div></section>

{experience.tools_section(sys.modules[__name__])}

<section class="sec-tight mist"><div class="wrap split even">
<div data-reveal><h2>Based in Trichy. Working across central Tamil Nadu.</h2></div>
<div data-reveal style="--i:1"><p class="lede">One office, one price list, and a team close enough to visit.</p><div class="chips" style="margin-top:22px">{"".join(f'<a href="/locations/{l["slug"]}/">{l["city"]}</a>' for l in LOCATIONS)}</div></div>
</div></section>

{homepage.audit_banner()}

<section class="sec" style="padding-top:clamp(32px,4vw,56px)"><div class="wrap split">
<div class="sticky" data-reveal><h2>Questions owners ask us first.</h2><p style="margin-top:20px"><a class="tlink" href="/faq/">All questions and answers</a></p></div>
{faq_html(HOME_FAQ)}
</div></section>
{cta()}'''
    page("/", "Web Design, Apps & Digital Marketing, Trichy | Sisco Digital",
         "Sisco Digital builds websites and Android apps and runs digital marketing, SEO, ads and AI search for businesses in Trichy. Fixed prices from ₹14,999.",
         body, schema=[faq_schema(HOME_FAQ)], prio="1.0")

# ---------- SERVICES ----------
def services():
    body = phero([("Services", None)], "Ten services. One team that owns the result.", "Take one or take several. Every service has a published price, and they are built to work together: the website feeds the SEO, the SEO feeds the assistant, and the report shows what it all produced.") + \
        f'<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="vh">Our ten core services</h2>{rows([s["key"] for s in SERVICES])}</div></section>' + \
        f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="head" data-reveal><h2>More that we do.</h2><p>For businesses that are ready for the next step.</p></div>{rows([s["key"] for s in EXTRA_SERVICES])}<p style="margin-top:28px" data-reveal><a class="tlink" href="/compare/">Compare plans side by side</a></p></div></section>' + \
        f'<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>Not sure where to start?</h2><p>Most businesses we meet need the same first three things, in this order.</p></div>{points([("A website that loads fast and makes calling easy","Without it, every other rupee you spend on marketing leaks away."),("A complete Google Business Profile","It is free visibility on Google Maps and the fastest win for a local business."),("Steady monthly SEO","So that enquiries arrive every week without paying for each click.")])}</div></section>' + cta()
    page("/services/", "Digital Marketing Services in Trichy | Sisco Digital", "Website design, SEO, Google Maps, AI search, ads, social media, AI chatbots, online stores, branding and website care in Trichy. Every price is published.", body, crumbs=[("Services", None)],
         schema=[{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["name"], "url": f'{SITE}/services/{s["slug"]}/'} for i, s in enumerate(SERVICES + EXTRA_SERVICES)]}], prio="0.9")
    for s in SERVICES + EXTRA_SERVICES:
        if s["key"] in ("web", "wa"): continue  # built by webdesign.py and whatsapp_page.py
        path = f'/services/{s["slug"]}/'
        cr = [("Services", "/services/"), (s["name"], None)]
        pr = [(n, d, p, per, i == 0) for i, (n, d, p, per) in enumerate(s["prices"])]
        rel = "".join(f'<a class="tile" href="/services/{SV[k]["slug"]}/" data-reveal style="--i:{n}"><h3>{SV[k]["name"]}</h3><p>{SV[k]["short"]}</p></a>' for n, k in enumerate(s["rel"]))
        d = DEPTH[s["key"]]
        allfaq = s["faqs"] + d["faqs"]
        skw = "" if "Trichy" in s["h1"] else s["title"].split(" | ")[0]
        steps = '<ol class="steps">' + "".join(f'<li data-reveal style="--i:{n}"><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(d["steps"])) + '</ol>'
        IND = {x["slug"]: x for x in INDUSTRIES}
        GD = {g["slug"]: g for g in GUIDES}
        links = "".join(f'<a href="/industries/{k}/">{IND[k]["name"]}</a>' for k in d["ind"]) + "".join(f'<a href="/locations/{l["slug"]}/">{l["city"]}</a>' for l in LOCATIONS)
        gl = f'<p style="margin-top:22px"><a class="tlink" href="/guides/{d["guide"]}/">Read the guide: {GD[d["guide"]]["h1"]}</a></p>' if d["guide"] else '<p style="margin-top:22px"><a class="tlink" href="/guides/">Read our guides on websites, SEO and AI search</a></p>'
        body = phero(cr, s["h1"], s["lede"], mock(s["mock"]), f'<p class="pricetag"><b>{s["prices"][0][2]}</b> {s["prices"][0][3]}</p>', kw=skw) + f'''
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>What is included.</h2><p class="lede" style="margin-top:20px">{s["fit"]}</p></div>{points(s["inc"])}</div></section>
<section class="sec"><div class="wrap"><div class="head" data-reveal><h2>What it costs.</h2><p>Fixed prices. The number here is the number on your invoice.</p></div>{chart([(s["name"], "", pr)])}<p style="margin-top:24px" data-reveal><a class="tlink" href="/pricing/">Compare with all plans</a></p></div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>How the work runs.</h2><p class="lede" style="margin-top:20px">The same four steps for every client, so you always know what happens next.</p></div>{steps}</div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>Questions about {s["name"][0].lower() + s["name"][1:] if s["key"] not in ("seo","ai") else s["name"]}.</h2></div>{faq_html(allfaq)}</div></section>
<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>Works well with.</h2></div><div class="grid3">{rel}</div></div></section>
<section class="sec-tight"><div class="wrap"><h2 style="font-size:1.35rem;margin-bottom:18px">Who we do this for, and where.</h2><div class="chips">{links}</div>{gl}</div></section>
{homepage.quote_section(sys.modules[__name__], f"Hello Sisco Digital, I was reading about {s['name']} on your website. Here is the quote I built.")}
{homepage.audit_banner(s["name"])}{cta()}'''
        low = float(re.sub(r"[^\d]", "", s["prices"][0][2]) or 0)
        sch = [{"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "provider": {"@id": SITE + "/#org"}, "areaServed": ORG["areaServed"], "url": SITE + path,
                "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": low, "offerCount": len(s["prices"])}}, faq_schema(allfaq)]
        page(path, s["title"], s["desc"], body, crumbs=cr, schema=sch, prio="0.9")

# ---------- PRICING ----------
def pricing():
    def opts(name, t, items):
        return "".join(f'<label class="opt"><input type="radio" name="{name}" value="{v}" data-t="{t}" data-n="{n}"{" checked" if c else ""}><b>{n}</b><span>{lab}</span></label>' for n, v, lab, c in items)
    gl = [("SEO", "Search engine optimisation. The work that moves your website and Google listing higher in search results without paying for each click."),
          ("AI search (GEO)", "Getting assistants such as ChatGPT, Gemini and Perplexity to mention your business when people ask them for a recommendation."),
          ("Google Business Profile", "Your free listing on Google Search and Maps, with your photos, hours, reviews and directions."),
          ("Domain", "Your address on the internet, such as yourbusiness.com."),
          ("Hosting and SSL", "Hosting is the computer that keeps your website online. SSL is the padlock in the address bar that keeps it secure."),
          ("Ad spend", "The money paid to Google or Meta to show your ads. It is separate from our management fee and always paid by you directly.")]
    qs = [FAQ_MORE[0], HOME_FAQ[5], ("Are there any hidden charges?", "No. The only costs outside this chart are ones paid to someone else: ad spend to Google or Meta, payment gateway fees for online stores, and printing."), ("Can I start small and upgrade later?", "Yes. Many clients start with a Launch website and add SEO once the site is live. What you have already paid is adjusted when you upgrade a website plan within six months.")]
    body = phero([("Pricing", None)], "One chart. Every price.", "Web design and SEO pricing in Trichy is usually a phone call and a guess. Ours is here, in plain words. Pay once for the website, then add monthly work only if you want more customers from it.", btns=f'<a class="btn btn-pri" href="#estimator">Build your plan</a><a class="btn btn-line" href="{wa()}">{I["wa"]}Ask a question</a>') + f'''
<section class="sec" style="padding-top:0"><div class="wrap"><div class="plans">{"".join(f'<article class="plan{" pick" if pk else ""}" data-reveal style="--i:{n}">{"<span class=badge>A good first step</span>" if pk else ""}<h2>{nm}</h2><p class="amt">{pr}<small>once</small></p><p>{ds}</p><a class="btn {"btn-tur" if pk else "btn-pri"}" href="/estimate/">Estimate mine{I["arrow"]}</a></article>' for n, (nm, ds, pr, per, pk) in enumerate(CHART[0][2][:3]))}</div>
<div class="head" data-reveal style="margin-top:clamp(40px,6vw,72px)"><h2>The full price list.</h2><p>Websites, monthly plans and add-ons in one chart.</p></div>{chart()}<div class="note" data-reveal><strong>Where most new businesses start:</strong> Launch website (₹14,999 once) with Local Starter SEO (₹7,999 a month). You can stop the monthly plan at any time.</div></div></section>
<section class="sec mist" id="estimator"><div class="wrap"><div class="head" data-reveal><h2>Build your plan.</h2><p>Choose what you need and see the total before you speak to anyone.</p></div>
<div class="est" data-est><div>
<fieldset><legend>Your website</legend>{opts("w","once",[("Launch website",14999,"₹14,999",True),("Business website",29999,"₹29,999",False),("Online store",59999,"from ₹59,999",False),("I already have a website",0,"₹0",False)])}</fieldset>
<fieldset><legend>Getting found on Google</legend>{opts("s","month",[("Local Starter SEO",7999,"₹7,999 a month",True),("Growth SEO and AI search",17999,"₹17,999 a month",False),("Not now",0,"₹0",False)])}</fieldset>
<fieldset><legend>Ads</legend>{opts("a","month",[("No ads for now",0,"₹0",True),("Ads management",7500,"₹7,500 a month",False)])}</fieldset>
<fieldset><legend>Social media</legend>{opts("m","month",[("I will manage it myself",0,"₹0",True),("Social Starter",7999,"₹7,999 a month",False)])}</fieldset>
</div><div class="bill sticky"><dl><div><dt>You pay once</dt><dd id="est-once">₹14,999</dd></div><div><dt>Then each month</dt><dd id="est-month">₹7,999 <small>a month</small></dd></div><div><dt>Total for the first year</dt><dd id="est-year">₹1,10,987</dd></div></dl>
<a class="btn btn-tur" id="est-send" href="{wa()}">{I["wa"]}Send this plan on WhatsApp</a><p>Monthly plans can be stopped at any time. Ad spend is separate and paid to Google or Meta.</p></div></div></div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>The words, explained.</h2><p class="lede" style="margin-top:20px">You should not need a dictionary to buy a website.</p></div>{points(gl)}</div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>Questions about price.</h2></div>{faq_html(qs)}</div></section>{cta()}'''
    offers = [{"@type": "Offer", "name": n, "description": d, "priceCurrency": "INR", "price": re.sub(r"[^\d]", "", p)} for _, _, its in CHART for n, d, p, per, _ in its]
    page("/pricing/", "Fixed Website and SEO Pricing in Trichy | Sisco Digital", "Every Sisco Digital price in one chart: websites from ₹14,999, SEO from ₹7,999 a month, ads management ₹7,500 a month. No lock-in. Build your plan online.", body, crumbs=[("Pricing", None)],
         schema=[{"@type": "OfferCatalog", "name": "Sisco Digital price list", "itemListElement": offers}, faq_schema(qs)], prio="0.9")

# ---------- INDUSTRIES ----------
# Which guide each industry page points to in its body (one contextual link per page).
IND_GUIDE = {"clinics-hospitals": "rank-on-google-maps-trichy", "schools-colleges": "rank-on-google-maps-trichy",
             "shops-showrooms": "rank-on-google-maps-trichy", "restaurants-hotels": "rank-on-google-maps-trichy",
             "manufacturers-exporters": "what-is-ai-search-geo", "travel-agencies": "what-is-ai-search-geo",
             "builders-real-estate": "website-cost-in-trichy", "recruitment-staffing": "website-cost-in-trichy"}
# City pages: Trichy gets the Trichy Maps guide; other cities get the price and AI search guides (prices are the same everywhere).
LOC_GUIDES = {"trichy": ["rank-on-google-maps-trichy", "website-cost-in-trichy", "what-is-ai-search-geo"]}
LOC_GUIDES_DEFAULT = ["website-cost-in-trichy", "what-is-ai-search-geo"]

def industries():
    body = phero([("Industries", None)], "Marketing that starts from your customer's search.", "We work mostly with six kinds of business in and around Trichy. For each one we already know the searches that matter, the questions customers ask and what makes them choose.") + f'<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="vh">Industries we work with</h2>{ind_tiles()}<div class="note" data-reveal style="margin-top:36px">Your trade is not listed? We work with coaching centres, salons, travel agents, event halls, professionals and many others. <a class="tlink" href="/contact/">Tell us about your business</a>.</div></div></section>' + cta()
    page("/industries/", "Industries We Serve in Trichy and Tamil Nadu | Sisco Digital", "Websites, SEO and digital marketing for clinics, schools, shops, manufacturers, restaurants and builders in Trichy. See how we work with your trade.", body, crumbs=[("Industries", None)], prio="0.8")
    for x in INDUSTRIES:
        path = f'/industries/{x["slug"]}/'
        cr = [("Industries", "/industries/"), (x["name"], None)]
        sr = '<div class="mock" aria-hidden="true"><div class="mock-body">' + "".join(f'<div class="li pop q" style="--i:{n*2}">{I["search"]}{q}</div>' for n, q in enumerate(x["searches"])) + '<span class="tag pop" style="--i:9">What your customers type</span></div></div>'
        others = "".join(f'<a href="/industries/{o["slug"]}/">{o["name"]}</a>' for o in INDUSTRIES if o is not x)
        GD = {g["slug"]: g for g in GUIDES}
        gslug = IND_GUIDE[x["slug"]]
        ig = f'<p style="margin-top:18px" data-reveal><a class="tlink" href="/guides/{gslug}/">Read the guide: {GD[gslug]["h1"]}</a></p>'
        body = phero(cr, x["h1"], x["lede"], sr, kw=x["title"].split(" | ")[0]) + f'''
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>What works for {x["name"].lower()}.</h2><p class="lede" style="margin-top:20px">{x["body"]}</p></div>{points(x["needs"])}</div></section>
<section class="sec"><div class="wrap split even"><div data-reveal><h2>Where to start.</h2></div><div data-reveal style="--i:1"><p class="lede">For most {x["name"].lower()}, we suggest: <strong style="color:var(--ink)">{x["start"]}</strong>.</p><p style="margin-top:18px">Every plan and price is in one chart, and you can stop monthly work at any time.</p><div class="btns" style="margin-top:26px"><a class="btn btn-pri" href="/pricing/">See all prices</a><a class="btn btn-line" href="/free-website-audit/">Get a free website audit</a></div>{ig}</div></div></section>
{homepage.quote_section(sys.modules[__name__], f"Hello Sisco Digital, I run a business in {x['name'].lower()}. Here is the quote I built on your website.")}
{homepage.audit_banner(x["name"])}
<section class="sec-tight mist"><div class="wrap"><h3 style="margin-bottom:18px">Other industries we work with</h3><div class="chips">{others}</div></div></section>{cta()}'''
        page(path, x["title"], x["desc"], body, crumbs=cr, prio="0.8",
             schema=[{"@type": "Service", "name": x["title"].split(" | ")[0], "serviceType": "Web design and digital marketing", "description": x["desc"], "provider": {"@id": SITE + "/#org"}, "audience": {"@type": "BusinessAudience", "name": x["name"]}, "areaServed": ORG["areaServed"], "url": SITE + path}])

# ---------- LOCATIONS ----------
def locations():
    LD = {l["slug"]: l for l in LOCATIONS}
    IND = {x["slug"]: x for x in INDUSTRIES}
    tiles = "".join(f'<a class="tile" href="/locations/{l["slug"]}/" data-reveal style="--i:{n % 3}"><h3>{l["city"]}</h3><p>{l["lede"].split(". ")[0]}.</p></a>' for n, l in enumerate(LOCATIONS))
    body = phero([("Areas", None)], "One Trichy office. Nine cities and towns, and the places between.", "We work with businesses across central Tamil Nadu on the same published prices. Our only office is in Thillai Nagar, Trichy. Everywhere else we work by phone, WhatsApp and video call, and visit when a project needs it.") + f'<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="vh">Cities and towns we serve</h2><div class="grid3" style="gap:24px">{tiles}</div></div></section>' + cta()
    page("/locations/", "Areas We Serve Across Tamil Nadu from Trichy | Sisco Digital", "Sisco Digital serves Trichy, Madurai, Thanjavur, Karur, Pudukkottai, Dindigul, Kumbakonam, Namakkal and Karaikudi from one office in Trichy.", body, crumbs=[("Areas", None)],
         schema=[{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": l["city"], "url": f'{SITE}/locations/{l["slug"]}/'} for i, l in enumerate(LOCATIONS)]}])
    for l in LOCATIONS:
        x = dict(LOCAL.get(l["slug"], {}), **l)
        path = f'/locations/{l["slug"]}/'
        cr = [("Areas", "/locations/"), (l["city"], None)]
        if l["slug"] == "trichy":
            served = f'Our office is at {ADDR}. Walk in Monday to Saturday, 9:30 am to 6:30 pm.'
        else:
            served = f'We do not have an office in {l["city"]}. The work is done from our Trichy office, {x["dist"]}, by phone, WhatsApp and video call, with visits when a project needs it.'
        near = "".join(f'<a href="/locations/{k}/">{LD[k]["city"]}</a>' for k in NEAR[l["slug"]])
        inds = "".join(f'<a href="/industries/{k}/">{IND[k]["name"]}</a>' for k in x["inds"])
        GD = {g["slug"]: g for g in GUIDES}
        lg = " &middot; ".join(f'<a class="tlink" href="/guides/{s}/">{GD[s]["h1"]}</a>' for s in LOC_GUIDES.get(l["slug"], LOC_GUIDES_DEFAULT))
        guide_line = f'<p style="margin-top:22px">Related guides: {lg}</p>'
        th = "Area by area." if l["slug"] == "trichy" else f'What works for {l["city"]} businesses.'
        body = phero(cr, l["h1"], l["lede"], kw=l["title"].split(" | ")[0]) + f'''
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>How {l["city"]} searches.</h2><div class="chips" style="margin-top:26px">{"".join(f"<span>{a}</span>" for a in l["areas"])}</div><p class="served">{served}</p></div><div class="prose" data-reveal style="--i:1">{"".join(f"<p>{p}</p>" for p in l["paras"])}</div></div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>{th}</h2><p class="lede" style="margin-top:20px">The plan changes with the trade. These are the ones we see most in {l["city"]}.</p></div>{points(x["trades"])}</div></section>
<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>What we do for {l["city"]} businesses.</h2><p>Every service has a fixed, published price, the same in {l["city"]} as anywhere else.</p></div>{rows(["web","seo","local","ads","bot"])}<p style="margin-top:26px" data-reveal><a class="tlink" href="/pricing/">See every price in one chart</a></p></div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>Questions from {l["city"]}.</h2></div>{faq_html(l["faqs"])}</div></section>
{homepage.quote_section(sys.modules[__name__], f"Hello Sisco Digital, my business is in {l['city']}. Here is the quote I built on your website.", lede=f"The same published prices in {l['city']} as in Trichy. Choose a website and, if you want more customers from it, a monthly plan.")}
{homepage.audit_banner(l["city"])}
<section class="sec-tight mist"><div class="wrap"><h2 style="font-size:1.35rem;margin-bottom:18px">Industries and nearby areas.</h2><div class="chips">{inds}{near}<a href="/locations/">All areas</a></div>{guide_line}</div></section>{cta()}'''
        sch = [{"@type": "Service", "name": l["title"].split(" | ")[0], "serviceType": "Web design, SEO and digital marketing", "description": l["desc"], "provider": {"@id": SITE + "/#org"}, "url": SITE + path,
                "areaServed": {"@type": "City", "name": "Tiruchirappalli" if l["slug"] == "trichy" else l["city"], "containedInPlace": {"@type": "State", "name": "Tamil Nadu"}}}, faq_schema(l["faqs"])]
        page(path, l["title"], l["desc"], body, crumbs=cr, schema=sch, prio="0.8")

# ---------- COMPANY PAGES ----------
def company():
    body = phero([("About", None)], "A new company with fifteen years behind it.", "Sisco Digital is the newest part of the Sisco group in Trichy. The name is new. The office, the people and the way we treat customers are not.") + f'''
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>Where we come from.</h2></div><div class="prose" data-reveal style="--i:1">
<p>For over 15 years, Sisco Jobs has worked from NBA Tower in Thillai Nagar, placing people in jobs across Tamil Nadu, the Gulf, Singapore and Malaysia. Thousands of Trichy families and hundreds of employers know the name.</p>
<p>Running that business taught us something. The employers who grew fastest were rarely the biggest. They were the ones customers could find. A clinic with a clear website and forty Google reviews was full. A better clinic two streets away, with no listing, was not.</p>
<p>We spent years building our own websites, ranking them on Google, automating our own WhatsApp enquiries and learning what actually brings a phone call. Business owners we knew began asking us to do the same for them. Sisco Digital is the answer to that request.</p>
<p>Sisco Digital was founded by Anwar Sadat, who has led Sisco Jobs since its early days.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="head" data-reveal><h2>How we got here.</h2></div><ol class="tl">
<li data-reveal style="--i:0"><b>2011</b><h3>An office at NBA Tower</h3><p>Sisco Jobs opens its office in Thillai Nagar. We have worked from the same building ever since.</p></li>
<li data-reveal style="--i:1"><b>2015 onwards</b><h3>Beyond Tamil Nadu</h3><p>Placements begin in the Gulf, Singapore and Malaysia, alongside work for Trichy employers.</p></li>
<li data-reveal style="--i:2"><b>2020</b><h3>Everything moves online</h3><p>We rebuild how we work: online services, our own websites, and enquiries handled on WhatsApp.</p></li>
<li data-reveal style="--i:3"><b>2026</b><h3>Sisco Digital</h3><p>What we learned doing this for ourselves becomes a service for other Trichy businesses.</p></li></ol></div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>What we believe.</h2></div>{points([("Prices belong in public","If a company cannot tell you what something costs, it is deciding the price by looking at you."),("The customer owns the work","Your domain, website and accounts are yours. A client who can leave at any time keeps us honest."),("Plain words","We explain what we are doing and why, without jargon. If we use a technical term, we define it."),("Enquiries are the only score","Rankings, traffic and likes are steps. The measure is whether your phone rang."),("We say no when we should","If a service will not pay for itself in your business, we will tell you before you buy it.")])}</div></section>
<section class="sec"><div class="wrap split even"><div data-reveal><h2>Come and see us.</h2></div><div data-reveal style="--i:1"><p class="lede">{ADDR}.</p><p style="margin-top:14px">Monday to Saturday, 9:30 am to 6:30 pm. No appointment needed, though a message first means the right person is free.</p><div class="btns" style="margin-top:24px"><a class="btn btn-pri" href="/contact/">Contact details</a><a class="btn btn-line" href="/process/">How we work</a></div></div></div></section>{cta()}'''
    page("/about/", "About Sisco Digital | Web and SEO Company in Trichy", "Sisco Digital is the web design and search marketing company from the team behind Sisco Jobs, working from Thillai Nagar, Trichy for over 15 years.", body, crumbs=[("About", None)], ptype="AboutPage")

    steps = [("We talk", "Thirty minutes at our office, at yours or on a call. We ask what you sell, who buys it and how they find you today."),
             ("You get a plan and a price", "Within two working days: what we suggest, what it costs and what you can expect. Nothing is hidden and nothing is padded."),
             ("We build", "You see the home page design first and approve it. Then we write and build the rest, and send you a private link to review."),
             ("We launch", "The site goes live on your domain. We set up Google Search Console, your Google listing and enquiry tracking, and show you how to read them."),
             ("We report every month", "If you take a monthly plan, you get a short report: where you rank, how many visited, how many called, and what comes next.")]
    body = phero([("How we work", None)], "From first call to first enquiry.", "Five steps, the same for every client. You always know what happens next, what it costs and who is responsible.") + \
        '<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>The five steps.</h2><p class="lede" style="margin-top:20px">Scroll and the line fills as you go. Each step ends with something you can hold us to.</p></div><ol class="rail track">' + "".join(f'<li><div><h3>{a}</h3><p>{b}</p><small>{w}</small></div></li>' for (a, b), w in zip(steps, ["You decide whether to go further", "You hold a written price", "You approve the design first", "You own the site and the accounts", "You can stop any month"])) + '</ol></div></section>' + \
        f'<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>What we need from you.</h2></div>{points([("Thirty minutes to begin","One conversation gives us most of what we need."),("Your logo and photographs","Phone photos are fine. If you have neither, we can help."),("A list of services and prices","Whatever you already hand to customers."),("Quick approvals","A reply within a day or two keeps your launch date on track.")])}</div></section>' + cta()
    page("/process/", "How Sisco Digital Works, Step by Step | Sisco Digital", "How Sisco Digital takes a Trichy business from first conversation to a live website and monthly enquiries, in five clear steps with fixed prices.", body, crumbs=[("How we work", None)])

    form = f'''<form class="form" data-wa="Hello Sisco Digital, please review my website."><label>Your website address<input name="site" data-label="Website" placeholder="www.yourbusiness.com" required></label>
<div class="two"><label>Your name<input name="name" data-label="Name" autocomplete="name" required></label><label>Business type<input name="biz" data-label="Business" placeholder="Dental clinic, school, showroom"></label></div>
<label>Area or town<input name="area" data-label="Area" placeholder="Thillai Nagar, Trichy"></label>
<label>What would you like more of?<select name="goal" data-label="Goal"><option>Phone calls and enquiries</option><option>Walk-in customers</option><option>Online orders</option><option>Admissions or bookings</option></select></label>
<button class="btn btn-pri" type="submit">{I["wa"]}Send for review on WhatsApp</button><small>This opens WhatsApp with your details filled in. Nothing is stored on this website.</small></form>'''
    body = phero([("Free website audit", None)], "Find out why your website is not bringing calls.", "Send us your website address. Within two working days we reply with a one-page review in plain words: what is working, what is not, and the three fixes that would matter most. No charge and no obligation.", btns='<a class="btn btn-pri" href="#check">Check my website now</a><a class="btn btn-line" href="#audit">Ask for a human review</a>') + \
        f'<section class="sec" id="check" style="padding-top:0"><div class="wrap"><div class="lcheck" data-audit><form class="lc-form"><label for="lc-url">Your website address</label><div class="lc-row"><input id="lc-url" name="url" inputmode="url" autocomplete="url" placeholder="yourbusiness.com" required><button class="btn btn-tur" type="submit">Check now{I["arrow"]}</button></div><p class="lc-note">Runs a live phone test with Google PageSpeed Insights. It takes up to a minute. We do not store the address.</p></form><div class="lc-out" aria-live="polite" hidden><p class="lc-msg"></p><div class="lc-scores"></div><dl class="lc-facts"></dl><p class="lc-read"></p><a class="btn btn-pri lc-wa" href="#">{I["wa"]}Send these results for a human review</a></div></div></div></section>' + \
        f'<section class="sec mist" id="audit"><div class="wrap split"><div class="sticky" data-reveal><h2>What we check.</h2><div style="margin-top:28px">{points([("Speed on a phone","How long a visitor waits on a mobile connection."),("What Google sees","Titles, descriptions, structure and errors."),("Your Google Maps listing","Category, completeness, reviews and activity."),("How easy it is to contact you","Whether a visitor can call or message in one tap."),("Whether AI assistants can read it","If ChatGPT and Gemini can understand what you offer.")])}</div></div><div data-reveal style="--i:1">{form}</div></div></section>'
    page("/free-website-audit/", "Free Website Audit for Trichy Businesses | Sisco Digital", "Get a free one-page review of your website and Google listing from Sisco Digital, Trichy: speed, SEO, Maps and AI readiness, plus three fixes that matter.", body, crumbs=[("Free website audit", None)], prio="0.8")

    form = f'''<form class="form" data-wa="Hello Sisco Digital, I have an enquiry from your website."><div class="two"><label>Your name<input name="name" data-label="Name" autocomplete="name" required></label><label>Business name<input name="biz" data-label="Business"></label></div>
<label>What do you need?<select name="need" data-label="Need"><option>A new website</option><option>SEO and Google Maps</option><option>Ads</option><option>Social media</option><option>AI chat assistant</option><option>Online store</option><option>Not sure, please advise</option></select></label>
<label>Anything we should know<textarea name="msg" data-label="Message" rows="4"></textarea></label>
<button class="btn btn-pri" type="submit">{I["wa"]}Send on WhatsApp</button><small>This opens WhatsApp with your message written out. Nothing is stored on this website.</small></form><p class="alt-form">Not on WhatsApp? <a href="https://forms.zohopublic.com/siscojobs/form/SiscoDigitalEnquiry/formperma/T2BBSqdFwAe5igKwl7QbdaUx4BQqWco9MJTlLeOM2MM" target="_blank" rel="noopener">Use our enquiry form instead</a>. It opens on Zoho Forms, and your answers are saved there so we can reply.</p>'''
    maps = "https://www.google.com/maps/search/?api=1&query=" + quote("NBA Tower, Thillai Nagar 11th Cross, Tiruchirappalli")
    body = phero([("Contact", None)], "Talk to a person in Trichy.", "Call, message or walk in. You will speak to someone who can answer your question, not a call centre.", btns=f'<a class="btn btn-pri" href="{wa()}">{I["wa"]}WhatsApp {PHONE_D}</a><a class="btn btn-line" href="tel:{PHONE}">{I["phone"]}Call us</a>') + \
        f'''<section class="sec mist"><div class="wrap split"><div class="nap" data-reveal><h2 class="vh">Phone, address and hours</h2>
<div><h3>Phone and WhatsApp</h3><p><a href="tel:{PHONE}">{PHONE_D}</a></p></div>
<div><h3>Office</h3><p>Sisco Digital<br>D9, NBA Tower, 3rd Floor<br>Thillai Nagar 11th C Cross<br>Opposite Curis Hospital<br>Trichy, Tamil Nadu 620018</p><p style="margin-top:10px"><a class="tlink" href="{maps}" rel="noopener">Open in Google Maps</a></p></div>
<div><h3>Hours</h3><p>Monday to Saturday, 9:30 am to 6:30 pm<br>Closed on Sunday</p></div>
<div><h3>Landmark</h3><p>Opposite Curis Hospital, near Karuppu Samy Kovil.</p></div></div>
<div data-reveal style="--i:1"><p class="alt-form" style="margin:0 0 14px">Need a website? <a href="/services/website-design-trichy/#quote">Get a website quote in three quick steps</a>.</p>{form}</div></div></section>'''
    page("/contact/", "Contact Sisco Digital in Thillai Nagar, Trichy, Tamil Nadu", "Call or WhatsApp Sisco Digital on +91 97868 88866, or visit D9, NBA Tower, Thillai Nagar 11th C Cross, Trichy 620018. Open Monday to Saturday.", body, crumbs=[("Contact", None)], ptype="ContactPage", prio="0.8")

    allq = HOME_FAQ + FAQ_MORE
    body = phero([("Questions", None)], "Questions, answered plainly.", "The things business owners in Trichy ask us most, about websites, SEO, prices and how we work. If yours is not here, ask us on WhatsApp.") + f'<section class="sec" style="padding-top:0"><div class="wrap" style="max-width:900px">{faq_html(allq)}</div></section>' + cta()
    page("/faq/", "Website and SEO Questions Answered | Sisco Digital", "Straight answers from Sisco Digital in Trichy about website cost, timelines, SEO, ownership, payment terms and AI search. Read them before you call.", body, crumbs=[("Questions", None)], schema=[faq_schema(allq)])

    legal = {"privacy-policy": ("Privacy Policy for Sisco Digital in Trichy", "How Sisco Digital handles information from visitors to siscodigital.com, including enquiries through our website forms and WhatsApp, and how we protect it.", """
<p>Last updated: 29 November 2026.</p>
<h2>What this website collects</h2>
<p>The enquiry forms on this website do not store your details. When you press send, your message opens in WhatsApp on your own device and is sent to us only if you choose to send it.</p>
<p>Our hosting provider records standard technical logs, such as the pages requested and the type of browser, to keep the site secure and running. With your permission, we use Google Analytics to count visits and see which pages are useful; it sets a cookie on your device only after you choose Yes on the banner. We do not use advertising cookies. You can refuse, and you can change your choice at any time by clearing this site's data in your browser. We do not sell or share visitor information.</p>
<h2>When you contact us</h2>
<p>If you call or message us, we keep your name, number and the details of your enquiry so that we can reply and, if you become a client, do the work. We use this information only for that purpose.</p>
<h2>Client accounts</h2>
<p>When we manage a website, Google Business Profile or advertising account for you, the account belongs to you. We access it only to do the agreed work and stop when you ask us to.</p>
<h2>Your choices</h2>
<p>You can ask us to correct or delete the information we hold about you at any time by messaging +91 97868 88866.</p>
<h2>Contact</h2>
<p>Sisco Digital, D9, NBA Tower, 3rd Floor, Thillai Nagar 11th C Cross, Trichy 620018.</p>"""),
     "terms": ("Terms of Service for Sisco Digital Clients", "The terms on which Sisco Digital provides websites, SEO and ads to clients in Trichy and across Tamil Nadu. Please read them before you start.", """
<p>Last updated: 29 November 2026.</p>
<h2>Prices and payment</h2>
<p>Prices are as published on our pricing page on the day you confirm your order. Website projects are paid 50% to begin and 50% before the site goes live. Monthly plans are billed at the start of each month.</p>
<h2>Monthly plans</h2>
<p>Monthly plans run month to month with no minimum term. You may stop a plan by telling us before the next billing date. Fees already paid for the current month are not refunded.</p>
<h2>Ownership</h2>
<p>Once paid for in full, the website, its content and design are yours. Domains, hosting, Google and advertising accounts are registered in your name wherever the provider allows.</p>
<h2>What we cannot promise</h2>
<p>Search engines and AI assistants decide their own results. We commit to the work described in your plan and to honest reporting. We do not guarantee a specific ranking, number of enquiries or sales.</p>
<h2>Third-party costs</h2>
<p>Advertising spend, payment gateway fees, premium software and printing are paid by you to the provider and are not included in our fees unless stated.</p>
<h2>Your content</h2>
<p>You confirm that the text, photographs and logos you give us are yours to use. We will not publish claims we know to be false or that break advertising rules for your profession.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of India, with jurisdiction in Tiruchirappalli, Tamil Nadu.</p>""")}
    for slug, (t, d, b) in legal.items():
        page(f"/{slug}/", f"{t} | Sisco Digital", d, f'<section class="ph"><div class="wrap">{crumbs_html([(t, None)])}<h1>{t}</h1></div></section><section class="sec" style="padding-top:0"><div class="wrap prose">{b}</div></section>', crumbs=[(t, None)], prio="0.3")

    page("/404.html", "Page not found | Sisco Digital", "This page does not exist.", f'<section class="ph"><div class="wrap"><h1>That page has moved or never existed.</h1><p class="lede">Try the home page, or tell us what you were looking for.</p><div class="btns"><a class="btn btn-pri" href="/">Go to the home page</a><a class="btn btn-line" href="/services/">See our services</a></div></div></section>', noindex=True)

# ---------- GUIDES ----------
def guides():
    tiles = "".join(f'<a class="tile" href="/guides/{g["slug"]}/" data-reveal style="--i:{n}"><h3>{g["h1"]}</h3><p>{g["desc"]}</p></a>' for n, g in enumerate(GUIDES))
    body = phero([("Guides", None)], "Plain guides for business owners.", "No jargon and no sales pitch. Written from what we see working, and not working, for businesses in Trichy.", btns=" ") + f'<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="vh">All guides</h2><div class="grid3">{tiles}</div></div></section>' + cta()
    page("/guides/", "Guides on Websites, SEO and AI Search | Sisco Digital", "Practical guides for Tamil Nadu business owners: what a website costs in Trichy, how to rank on Google Maps, and how AI search works, in plain words.", body, crumbs=[("Guides", None)],
         schema=[{"@type": "Blog", "url": SITE + "/guides/", "blogPost": [{"@type": "BlogPosting", "headline": g["title"], "url": f'{SITE}/guides/{g["slug"]}/'} for g in GUIDES]}])
    for g in GUIDES:
        path = f'/guides/{g["slug"]}/'
        cr = [("Guides", "/guides/"), (g["h1"], None)]
        more = "".join(f'<a href="/guides/{o["slug"]}/">{o["h1"]}</a>' for o in GUIDES if o is not g)
        body = f'<section class="ph"><div class="wrap" style="max-width:860px">{crumbs_html(cr)}<h1>{g["h1"]}</h1><p class="lede">{g["lede"]}</p><p style="color:var(--mute);font-size:.95rem">By the Sisco Digital team, Trichy. Updated 29 November 2026.</p></div></section><section class="sec" style="padding-top:0"><div class="wrap prose" style="max-width:860px">{g["body"]}</div></section><section class="sec-tight mist"><div class="wrap"><h3 style="margin-bottom:18px">More guides</h3><div class="chips">{more}</div></div></section>' + cta()
        page(path, g["title"] + " | Sisco Digital", g["desc"], body, crumbs=cr, og_type="article",
             schema=[{"@type": "Article", "headline": g["title"], "description": g["desc"], "datePublished": g["date"], "dateModified": g["date"], "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path, "image": SITE + "/og.png", "inLanguage": "en-IN"}])

def page_lastmod(path):
    """Real last-change date for a page: its last git commit date, or today if it has uncommitted edits."""
    import subprocess
    rel = "index.html" if path == "/" else path.lstrip("/") + ("" if path.endswith("/") or path.endswith(".html") else "/") + ("index.html" if not path.endswith(".html") else "")
    rel = rel.replace("//", "/")
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=OUT, capture_output=True, text=True, timeout=30).stdout.strip()
        if dirty:
            return TODAY
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=OUT, capture_output=True, text=True, timeout=30).stdout.strip()
        return d or TODAY
    except Exception:
        return TODAY

# ---------- STATIC FILES ----------
def statics():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for f, xs in (("site.css", ("experience.css", "home.css")), ("site.js", ("experience.js", "home.js"))): open(os.path.join(OUT, "assets", f), "w", encoding="utf-8").write("".join(open(os.path.join(SRC, n), encoding="utf-8").read() + "\n" for n in (f,) + xs))
    open(os.path.join(OUT, "favicon.svg"), "w").write(LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{page_lastmod(p)}</lastmod><priority>{pr}</priority></url>\n" for p, d, pr in PAGES) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    # Explicit allow for the search and answer crawlers, so none of them depends on the wildcard rule.
    bots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["*", "Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended"])
    open(os.path.join(OUT, "robots.txt"), "w").write(bots + f"Sitemap: {SITE}/sitemap.xml\n")
    ll = f"# Sisco Digital\n\n> Web design, SEO, Google Maps, ads and AI search company in Trichy (Tiruchirappalli), Tamil Nadu, India. From the team behind Sisco Jobs. Fixed, published prices and no lock-in contracts.\n\n- Office: {ADDR}\n- Phone and WhatsApp: {PHONE_D}\n- Hours: Monday to Saturday, 9:30 am to 6:30 pm IST\n- Areas served: " + ", ".join(l["city"] for l in LOCATIONS) + " (one office, in Trichy; other areas are served remotely)\n\n## Prices (INR)\n\n"
    for g, sub, its in CHART:
        ll += f"### {g} ({sub})\n" + "".join(f"- {n}: {p}{' ' + per if per else ''}. {d}\n" for n, d, p, per, _ in its) + "\n"
    ll += "## Services\n\n" + "".join(f"- [{s['name']}]({SITE}/services/{s['slug']}/): {s['short']}\n" for s in SERVICES)
    ll += "\n## Industries\n\n" + "".join(f"- [{s['name']}]({SITE}/industries/{s['slug']}/)\n" for s in INDUSTRIES)
    ll += "\n## Areas\n\n" + "".join(f"- [{l['city']}]({SITE}/locations/{l['slug']}/): {l['desc']}\n" for l in LOCATIONS)
    ll += "\n## Guides\n\n" + "".join(f"- [{g['title']}]({SITE}/guides/{g['slug']}/): {g['desc']}\n" for g in GUIDES)
    ll += "\n## More services\n\n" + "".join(f"- [{s['name']}]({SITE}/services/{s['slug']}/): {s['short']}\n" for s in EXTRA_SERVICES)
    ll += f"\n## Company\n\n- [Pricing]({SITE}/pricing/)\n- [About]({SITE}/about/)\n- [How we work]({SITE}/process/)\n- [Questions]({SITE}/faq/)\n- [Contact]({SITE}/contact/)\n"
    open(os.path.join(OUT, "llms.txt"), "w").write(ll)
    open(os.path.join(OUT, "_headers"), "w").write("/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n")

if __name__ == "__main__":
    home(); services(); pricing(); industries(); locations(); company(); guides()
    import more; more.build(sys.modules[__name__])
    experience.build(sys.modules[__name__])
    import webdesign; webdesign.build(sys.modules[__name__])
    import whatsapp_page; whatsapp_page.build(sys.modules[__name__])
    import redesign; redesign.build(sys.modules[__name__])
    statics()
    print(len(PAGES), "indexable pages")
    import check_meta
    check_meta.run(OUT)  # fails the build if any indexable page breaks the meta rules
