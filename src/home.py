"""Homepage conversion layer, 30 Nov 2026: live search preview, quick quote, why-us grid, free audit banner, proof slots.
Called from build.py. Prices are read from build.CHART through experience._price, so the quote can never drift from the price list.
Nothing here invents clients, results or testimonials: the proof section ships hidden with bracketed slots until real ones exist."""
from experience import _price

PRESETS = [
 ("ent", "ENT clinic in Trichy", "ent clinic in trichy", "Your ENT clinic", "Thillai Nagar, open now", "Is the doctor available tomorrow at 6?",
  "For an ENT clinic in Trichy, <mark>your clinic</mark> is a good choice. It lists its doctors, consultation fee and timings, and takes bookings on WhatsApp."),
 ("cnc", "CNC workshop in Thuvakudi", "cnc workshop in thuvakudi", "Your CNC workshop", "Thuvakudi, open now", "Sending a drawing. Can you quote for 200 pieces?",
  "For CNC job work in Thuvakudi, <mark>your workshop</mark> lists its machines, tolerances and past work, and replies to drawings within a day."),
 ("hall", "Wedding hall in Srirangam", "wedding hall in srirangam", "Your wedding hall", "Srirangam, open now", "Is the hall free on 14 February?",
  "For a wedding hall in Srirangam, <mark>your hall</mark> seats 800 guests, has parking for 120 cars and shows its free dates online."),
]


def search_preview(B):
    """Interactive replacement for the auto-playing simulator. Works without JavaScript: the first preset is shown in its final state."""
    I = B.I
    first = PRESETS[0]
    TI = ' tabindex="-1"'
    low = first[3][0].lower() + first[3][1:]
    tabs = "".join(
        f'<button type="button" role="tab" id="lsp-t{n + 1}" aria-selected="{"true" if n == 0 else "false"}" aria-controls="lsp-panel"{"" if n == 0 else TI} '
        f'data-k="{k}" data-q="{q}" data-n="{name}" data-a="{area}" data-t="{B.esc(enq)}">{label}</button>'
        for n, (k, label, q, name, area, enq, _) in enumerate(PRESETS))
    answers = "".join(f'<p data-ai="{k}"{"" if n == 0 else " hidden"}>{ai}</p>' for n, (k, *_, ai) in enumerate(PRESETS))
    others = "".join(
        f'<div class="sim-row" style="transform:translateY({74 * (n + 1)}px)"><span class="rk">{n + 2}</span><span class="col"><span class="sk" style="width:{a}%"></span><span class="sk" style="width:{b}%"></span></span></div>'
        for n, (a, b) in enumerate([(62, 38), (74, 46)]))
    return f'''<div class="stage"><div class="lsp" data-lsp>
<p class="lsp-top"><b>Live search preview</b><span>Pick a business</span></p>
<div class="lsp-presets" role="tablist" aria-label="Choose a business to preview">{tabs}</div>
<div id="lsp-panel" role="tabpanel" aria-labelledby="lsp-t1">
<div class="sim-bar">{I["search"]}<span class="lsp-q">{first[2]}</span></div>
<p class="vh" data-sr aria-live="polite">For the search "{first[2]}", {low} is listed first on Google Maps and named in the AI answer.</p>
<p class="lsp-cap"><i></i>Google Maps</p>
<div class="lsp-list" aria-hidden="true">
<div class="sim-row you top" style="transform:translateY(0)"><span class="rk">1</span><span><b>{first[3]}</b><small>{first[4]}</small></span></div>{others}
</div>
<p class="lsp-cap"><i></i>AI answer <small>ChatGPT, Gemini</small></p>
<div class="lsp-ai">{answers}</div>
<p class="lsp-enq">{I["wa"]}<span><b>New enquiry</b><span data-enq>{first[5]}</span></span></p>
</div>
<p class="lsp-note">An illustration of the result we work towards, not a live ranking.</p>
</div></div>'''


def proof():
    return '''<!-- PROOF: placeholder section, hidden on the live site.
     Remove the "hidden" attribute only when every [bracketed] slot holds a real logo, a quote the client has approved, or a number from their reports. -->
<section class="sec-tight" id="proof" hidden><div class="wrap">
<div class="head" data-reveal><h2>Trusted by businesses across central Tamil Nadu.</h2><p>Real clients, in their own words, with the numbers from their monthly reports.</p></div>
<div class="proof">
<figure class="proof-q" data-reveal style="--i:0"><blockquote>[Client's own words, two or three sentences, approved by them.]</blockquote><figcaption>[Name], [role], [clinic name], Trichy</figcaption></figure>
<p class="proof-m" data-reveal style="--i:1"><b>[+00%]</b><span>[What was measured, e.g. calls from Google Maps, and over how many days]</span></p>
<p class="proof-m" data-reveal style="--i:0"><b>[00]</b><span>[What was measured, e.g. enquiries a month from the website]</span></p>
<figure class="proof-q" data-reveal style="--i:1"><blockquote>[Client's own words, two or three sentences, approved by them.]</blockquote><figcaption>[Name], [role], [manufacturer name], Karur</figcaption></figure>
<div class="proof-logos" data-reveal><span class="slot">Client logo</span><span class="slot">Client logo</span><span class="slot">Client logo</span><span class="slot">Client logo</span><span class="slot">Client logo</span></div>
</div>
</div></section>'''


def quote_block(B, intro="Hello Sisco Digital, here is the quote I built on your website."):
    """Quick quote estimator markup. One per page (fixed ids)."""
    I = B.I
    rs = lambda n: "₹" + format(n, ",")
    launch, biz, store = _price(B, "Launch website"), _price(B, "Business website"), _price(B, "Online store or custom site")
    starter, growth, ads = _price(B, "Local Starter SEO"), _price(B, "Growth SEO and AI search"), _price(B, "Ads management")

    def opt(name, value, n, title, sub, price, t="", typ="radio", checked=False, frm=False):
        dt = f' data-t="{t}"' if t else ""
        df = ' data-from="1"' if frm else ""
        return (f'<label class="opt"><input type="{typ}" name="{name}" value="{value}"{dt} data-n="{n}"'
                f'{df}{" checked" if checked else ""}><b>{title}{f"<em>{sub}</em>" if sub else ""}</b><span>{price}</span></label>')
    site = (opt("q-site", launch, "Launch website", "Launch website", "Five pages, domain and hosting for the first year", rs(launch), "once", checked=True)
            + opt("q-site", biz, "Business website", "Business website", "Up to twelve pages with an AI chat assistant", rs(biz), "once")
            + opt("q-site", store, "Online store", "Online store", "Sell online with UPI and cards", "from " + rs(store), "once", frm=True)
            + opt("q-site", 0, "", "I already have a website", "", "₹0", "once"))
    month = (opt("q-seo", 0, "", "No monthly plan for now", "", "₹0", checked=True)
             + opt("q-seo", starter, "Local Starter SEO", "Local Starter SEO", "Google and Google Maps in your area", rs(starter) + " a month")
             + opt("q-seo", growth, "Growth SEO and AI search", "Growth SEO and AI search", "More searches, monthly content, AI answers", rs(growth) + " a month")
             + opt("q-ads", ads, "Ads management", "Add ads management", "Google, Instagram and Facebook ads in your own account", rs(ads) + " a month", typ="checkbox"))
    default = B.wa(f"{intro}\nWebsite: Launch website ({rs(launch)})\nPlease confirm this quote.")
    return f'''<div class="est" data-quote data-intro="{B.esc(intro)}">
<div>
<fieldset><legend>1. Your website<small>you pay once</small></legend>{site}</fieldset>
<fieldset><legend>2. Monthly marketing<small>optional, stop any time</small></legend>{month}</fieldset>
</div>
<aside class="bill" aria-live="polite" aria-label="Your quote">
<dl><div><dt>You pay once</dt><dd><span id="q-once">{rs(launch)}</span></dd></div><div><dt>Then each month</dt><dd><span id="q-month">₹0</span> <small>a month</small></dd></div></dl>
<a class="btn btn-tur" id="q-send" href="{default}">{I["wa"]}Send quote via WhatsApp</a>
<p>The number here is the number on your invoice. Ad budget is paid by you to Google or Meta, and ads management is 15% of ad spend if that is higher than {rs(ads)}.</p>
</aside>
</div>'''


def pricing_tabs(B, chart_html):
    """Price chart and quick quote estimator as two tabs. Without JavaScript both panels simply show."""
    return f'''<div class="tabs" role="tablist" aria-label="Pricing view">
<button type="button" role="tab" id="tab-chart" aria-selected="true" aria-controls="panel-chart">Price chart</button>
<button type="button" role="tab" id="tab-quote" aria-selected="false" aria-controls="panel-quote" tabindex="-1">Quick quote estimator</button>
</div>
<div role="tabpanel" id="panel-chart" aria-labelledby="tab-chart">{chart_html}</div>
<div role="tabpanel" id="panel-quote" aria-labelledby="tab-quote">
{quote_block(B)}
</div>'''


def quote_section(B, intro, heading="Work out your price in a minute.", lede="Choose a website and, if you want more customers from it, a monthly plan. The total is the number on your invoice."):
    return f'''<section class="sec" id="quick-quote"><div class="wrap">
<div class="head" data-reveal><h2>{heading}</h2><p>{lede}</p></div>
{quote_block(B, intro)}
</div></section>'''


def why_grid():
    return '''<div class="why-grid">
<article class="bx bx-a" data-reveal style="--i:0"><span class="big">15+</span><h3>Years in Thillai Nagar</h3><p>Sisco Jobs has worked from NBA Tower since long before Sisco Digital had a name. We are not going anywhere, and you are welcome to walk in.</p><a class="tlink" href="/about/">Read our story</a></article>
<article class="bx bx-b" data-reveal style="--i:1"><span class="big">100%</span><h3>Yours</h3><p>Your domain, website, Google listing and ad accounts are registered in your name, not ours.</p></article>
<article class="bx bx-c" data-reveal style="--i:2"><span class="tag">No lock-in</span><h3>Month to month</h3><p>Stop whenever you like and keep everything we built.</p></article>
<article class="bx" data-reveal style="--i:3"><span class="tag">Published</span><h3>Fixed prices</h3><p>The number in the chart is the number on your invoice.</p></article>
<article class="bx bx-e" data-reveal style="--i:0"><h3>One person to call</h3><p>You deal with one person who knows your business, not a ticket queue.</p></article>
<article class="bx bx-f" data-reveal style="--i:1"><h3>Reports you can read</h3><p>Once a month: where you rank, how many visited, how many called or messaged, and what we do next.</p></article>
</div>'''


def audit_banner(context=""):
    """Two-field lead capture. Uses the site's existing form[data-wa] handler, which opens WhatsApp with the details written out."""
    return f'''<section class="sec-tight" id="free-audit"><div class="wrap">
<div class="audit" data-reveal>
<div><h2>Get a free <em>5-minute</em> website and Google Maps audit.</h2><p>Not ready to chat yet? Leave two details. We look at how your business shows up on Google today and send you what to fix first, in plain words.</p></div>
<form class="audit-form" data-wa="Hello Sisco Digital, please send me the free website and Google Maps audit.{(" (" + context + ")") if context else ""}">
<label>Business name or website<input type="text" name="business" data-label="Business or website" autocomplete="organization" placeholder="Your shop or www.yoursite.com" required></label>
<label>Your WhatsApp number<input type="tel" name="whatsapp" data-label="My WhatsApp number" autocomplete="tel" inputmode="tel" pattern="[0-9+ ]{{10,15}}" placeholder="e.g. 98765 43210" required></label>
<button class="btn btn-tur" type="submit">Get my free audit</button>
<small>This opens WhatsApp with your details filled in, so the audit reaches you there. No charge and no obligation. See our <a href="/privacy-policy/">Privacy Policy</a>.</small>
</form>
</div>
</div></section>'''
