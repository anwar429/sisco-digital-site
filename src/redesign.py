"""Website redesign landing page (added 9 Dec 2026). Called from build.py as redesign.build(build_module).
Everything here comes from pages already on the site: prices and FAQs from content.py, steps from depth.py,
and only our own group websites as examples. No client is named: client work appears after written consent (see /our-work/)."""
from depth import DEPTH

ZOHO = "https://forms.zohopublic.com/siscojobs/form/SiscoDigitalEnquiry/formperma/T2BBSqdFwAe5igKwl7QbdaUx4BQqWco9MJTlLeOM2MM"
PATH = "/services/website-redesign-trichy/"

def build(B):
    I, page, phero, points, cta, faq_html, chart, SV, SITE, ORG = B.I, B.page, B.phero, B.points, B.cta, B.faq_html, B.chart, B.SV, B.SITE, B.ORG
    web, d = SV["web"], DEPTH["web"]
    signs = [("It is hard to read on a phone", "Text is small, buttons are close together, or the page has to be pinched and dragged. Most visitors arrive on a phone."),
             ("It loads slowly", "A visitor on mobile data leaves before the first picture appears."),
             ("Calling you takes effort", "The phone number is on the contact page only, and there is no WhatsApp button."),
             ("The details are out of date", "Old prices, old photographs, services you no longer offer, or an address you have left.")]
    # Examples: the group's own websites only. Each fact below can be checked by opening the site.
    work = [("siscoholidays.com", "Travel company", "100 holiday package pages with day-by-day plans, and an enquiry on every page that opens WhatsApp with the trip details filled in.", "https://siscoholidays.com/"),
            ("thillainagar.com", "Local guide and directory", "More than 160 business listings for Thillai Nagar with search, a map, street pages and Tamil pages.", "https://thillainagar.com/"),
            ("siscodigital.com", "This website", "Designed, written and built by us with no template. More than forty pages, built to load fast and to be readable by Google and by AI assistants.", "/")]
    tiles = "".join(f'<a class="tile" href="{u}"{"" if u == "/" else " target=\"_blank\" rel=\"noopener\""} data-reveal style="--i:{n}"><span class="pricetag" style="margin-bottom:14px"><b>{k}</b></span><h3>{h}</h3><p>{p}</p><span class="tlink" style="display:inline-block;margin-top:14px">Open the site</span></a>' for n, (k, h, p, u) in enumerate(work))
    get = [("Your home page designed first", "You see the new home page on a phone and a laptop before anything else is built. Changes at this stage are quick and free."),
           ("The same address, with old pages redirected", "We keep your address, redirect every old page to its new one and resubmit the site to Google."),
           web["inc"][1], web["inc"][2], web["inc"][3], web["inc"][4],
           ("The website is yours", "The domain is registered in your name and the website files are yours. If you ever move to another company, we hand everything over.")]
    pr = [(n, dsc, p, per, i == 0) for i, (n, dsc, p, per) in enumerate(web["prices"])]
    steps = '<ol class="steps">' + "".join(f'<li data-reveal style="--i:{n}"><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(d["steps"])) + '</ol>'
    faqs = [("What does a redesign cost?", f'The same as a new website of the same size: {web["prices"][0][2]} for up to five pages and {web["prices"][1][2]} for up to twelve. Larger sites are quoted after a conversation, {web["prices"][2][2]}.'),
            d["faqs"][1], web["faqs"][1], web["faqs"][0], d["faqs"][0], web["faqs"][2]]
    opts = ["A redesign of my current website", "A new website", "An online store", "Not sure yet"]
    chips = "".join(f'<button type="button" class="opt" data-opt="{o}" aria-pressed="false">{o}</button>' for o in opts)
    when = "".join(f"<option>{o}</option>" for o in ["As soon as possible", "Within a month", "In one to three months", "Just exploring"])
    form = f'''<form class="form" data-steps data-wa="Hello Sisco Digital, I would like a quote for my website.">
<div class="stp-top"><span class="stp-n">Step 1 of 3</span><span class="stp-bar"><b></b></span></div>
<input type="hidden" name="need" data-label="I need">
<fieldset class="stp"><legend>What do you need?</legend><div class="opts">{chips}</div></fieldset>
<fieldset class="stp" hidden><legend>About the website</legend>
<label>Current website address, if you have one<input type="text" name="site" data-label="Current website" placeholder="www." inputmode="url" autocomplete="url"></label>
<label>Your business<input type="text" name="biz" data-label="Business" placeholder="Dental clinic, Thillai Nagar"></label>
<label>When do you need it?<select name="when" data-label="Needed">{when}</select></label>
<div class="stp-nav"><button type="button" class="btn btn-line" data-back>Back</button><button type="button" class="btn btn-pri" data-next>Next</button></div></fieldset>
<fieldset class="stp" hidden><legend>Where shall we send the quote?</legend>
<label>Your name<input type="text" name="name" data-label="Name" required autocomplete="name"></label>
<label>Town<input type="text" name="city" data-label="Town" value="Trichy" autocomplete="address-level2"></label>
<div class="stp-prev"><b>Your WhatsApp message</b><p data-prev></p></div>
<div class="stp-nav"><button type="button" class="btn btn-line" data-back>Back</button><button class="btn btn-pri" type="submit">{I["wa"]}Send on WhatsApp</button></div>
<small>This opens WhatsApp with your message written out. You press send there. Nothing is stored on this website.</small></fieldset>
</form><p class="alt-form">Not on WhatsApp? <a href="{ZOHO}" target="_blank" rel="noopener">Use our enquiry form instead</a>. It opens on Zoho Forms, and your answers are saved there so we can reply.</p>'''
    body = phero([("Services", "/services/"), ("Website redesign", None)], "A dated website, rebuilt to bring enquiries.",
                 "If your website is slow, hard to use on a phone or no longer says what you do, we rebuild it on the same address. You see the new home page before the rest is built, and the price is fixed before we start.",
                 right=f'<div id="quote" class="quote-top">{form}</div>', tag=f'<p class="pricetag"><b>{web["prices"][0][2]}</b> {web["prices"][0][3]}</p>', kw="Website redesign in Trichy",
                 btns=f'<a class="btn btn-pri" href="#quote">Get a quote in three steps</a><a class="btn btn-line" href="#work">See sites we built</a>') + f'''
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>Four signs a website needs rebuilding.</h2><p class="lede" style="margin-top:20px">Not sure about yours? The <a class="tlink" href="/free-website-audit/">free website audit</a> checks it in about five minutes.</p></div>{points(signs)}</div></section>
<section class="sec" id="work"><div class="wrap"><div class="head" data-reveal><h2>Websites you can open and check.</h2><p>We opened in 2026, so these are sites we built and run for our own group companies. Client websites are shown on <a class="tlink" href="/our-work/">Our work</a> once they are live and the owner has agreed in writing.</p></div><div class="grid3">{tiles}</div></div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>What you get.</h2><p class="lede" style="margin-top:20px">The same for a redesign and for a first website.</p></div>{points(get)}</div></section>
<section class="sec"><div class="wrap"><div class="head" data-reveal><h2>What it costs.</h2><p>Fixed prices. The number here is the number on your invoice.</p></div>{chart([("Website design and redesign", "", pr)])}<p style="margin-top:24px" data-reveal><a class="tlink" href="/pricing/">Compare with all plans</a></p></div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>How the work runs.</h2><p class="lede" style="margin-top:20px">The same four steps for every client, so you always know what happens next.</p></div>{steps}</div></section>
<section class="sec" id="enquiry"><div class="wrap split"><div class="sticky" data-reveal><h2>What you get back.</h2><p class="lede" style="margin-top:20px">Three questions, then one WhatsApp message. We reply with questions or a written quotation within two working days.</p><p style="margin-top:24px"><a class="btn btn-pri" href="#quote">Get a quote in three steps</a></p></div>{points([("A written scope", "What is included, what is not, and how many rounds of changes."), ("A fixed price from our public list", "The number on the quotation is the number on the invoice."), ("A date", "When you will see the first design and when it goes live.")])}</div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>Questions about a redesign.</h2></div>{faq_html(faqs)}</div></section>
<section class="sec-tight"><div class="wrap"><h2 style="font-size:1.35rem;margin-bottom:18px">Related.</h2><div class="chips"><a href="/services/website-design-trichy/">Website design</a><a href="/services/website-maintenance/">Website care</a><a href="/services/seo-company-trichy/">SEO</a><a href="/design-gallery/">Design ideas by industry</a><a href="/guides/website-cost-in-trichy/">Website cost in Trichy</a></div></div></section>
{cta()}'''
    low = float("".join(c for c in web["prices"][0][2] if c.isdigit()))
    sch = [{"@type": "Service", "name": "Website redesign", "serviceType": "Website redesign", "description": "Rebuilding an existing business website on the same address: mobile-first design, new wording, redirects from old pages and set-up for Google.",
            "provider": {"@id": SITE + "/#org"}, "areaServed": ORG["areaServed"], "url": SITE + PATH,
            "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": low, "offerCount": len(web["prices"])}}, B.faq_schema(faqs)]
    page(PATH, "Website Redesign in Trichy from ₹14,999 | Sisco Digital",
         "Old website slow or dated? We rebuild it mobile-first on the same address at a fixed price from ₹14,999. See three websites we built and run ourselves.",
         body, crumbs=[("Services", "/services/"), ("Website redesign", None)], schema=sch, prio="0.9")
