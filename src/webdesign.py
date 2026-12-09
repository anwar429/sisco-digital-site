"""Website design service page, /services/website-design-trichy/ (rebuilt 9 Dec 2026).
Replaces the generic service template for this one page, so that a business owner can go from seeing our work
to asking for a quote without leaving it. Prices, steps and FAQs are read from content.py and depth.py,
the portfolio from work.py, and the enquiry from enquiry.py."""
import enquiry
from work import cards
from depth import DEPTH

BIZ = ["Clinic or hospital", "School or college", "Shop or showroom", "Builder or real estate", "Manufacturer or exporter", "Restaurant or hotel", "Other service business"]
GOAL = ["A first website", "Replace my old website", "More enquiries from my site", "An online store"]
WHEN = ["As soon as possible", "Within a month", "In one to three months", "Just exploring"]


def build(B):
    I, page, phero, points, cta, faq_html, chart, SV, SITE, ORG = B.I, B.page, B.phero, B.points, B.cta, B.faq_html, B.chart, B.SV, B.SITE, B.ORG
    s, d = SV["web"], DEPTH["web"]
    path = f'/services/{s["slug"]}/'
    cr = [("Services", "/services/"), (s["name"], None)]

    form = enquiry.form(I, "Hello Sisco Digital, I would like a quote for a website.", [
        ("What kind of business is it?", enquiry.pick("biz", "Business type", BIZ, "Choose the closest type of business."), True),
        ("What should the website do?", enquiry.pick("goal", "Project goal", GOAL, "Choose what you want from the website.") +
            enquiry.pick("when", "Timeline", WHEN, "Choose when you need it."), False),
        ("Where shall we send the quote?", enquiry.text("name", "Your name", "Your name", req=True, auto="name", err="Please tell us your name.") +
            enquiry.text("site", "Current website, if any", "www.", auto="url", mode="url") +
            enquiry.text("town", "Town", value="Trichy", auto="address-level2"), False)])

    # Specific deliverables by plan. Every line is taken from the published plan descriptions and FAQs.
    web = s["prices"]
    plans = [
        (web[0][0], web[0][2], "Live about 7 working days after we receive your content", True, [
            "Up to five pages, designed for phones first", "Home page designed and approved by you before the rest is built",
            "Every page written for you in plain English", "Your .com or .in domain, hosting and security certificate for the first year",
            "Call and WhatsApp buttons on every page", "Page titles, descriptions and business details set up for Google",
            "Site added to Google Search Console at launch"]),
        (web[1][0], web[1][2], "Live about 15 working days after we receive your content", False, [
            "Everything in the Launch website", "Up to twelve pages", "AI chat assistant trained on your services",
            "Enquiry form", "Google Business Profile set up", "Basic SEO"]),
        (web[2][0], web[2][2], "Timeline agreed in writing before we start", False, [
            "Larger sites, booking systems, portals and catalogues", "Online store with UPI and card payments",
            "Scope, price and dates fixed in a written quotation"])]
    ck = I["check"]
    deliv = '<div class="deliv">' + "".join(
        f'<article class="{"pick-plan" if pk else ""}" data-reveal style="--i:{n}"><h3>{nm}</h3><p class="amt">{pr}</p><p class="when">{wh}</p>'
        f'<ul>{"".join(f"<li>{ck}<span>{x}</span></li>" for x in items)}</ul></article>'
        for n, (nm, pr, wh, pk, items) in enumerate(plans)) + '</div>'

    handover = [("The domain, in your name", "Registered to you, not to us."),
                ("The website files", "Yours once the final payment is made. If you move to another company, we hand everything over."),
                ("A tested site", "We test every call button, WhatsApp button and form on a phone before launch."),
                ("A simple way to ask for changes", "Send the change on WhatsApp. On a care plan, small edits are done within two working days."),
                ("Renewal at a published price", "₹4,999 a year from the second year, for the domain, hosting, security certificate and updates.")]
    need = [("Thirty minutes of your time", "One conversation about what you sell, who buys it and what a good enquiry looks like."),
            ("Your logo and photographs", "Phone photos are fine. If you have neither, we can arrange both."),
            ("A list of services or products", "With prices, if you want them shown. Whatever you already hand to customers.")]

    pr = [(n, dsc, p, per, i == 0) for i, (n, dsc, p, per) in enumerate(s["prices"])]
    steps = '<ol class="steps">' + "".join(f'<li data-reveal style="--i:{n}"><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(d["steps"])) + '</ol>'
    allfaq = s["faqs"] + d["faqs"]
    rel = "".join(f'<a class="tile" href="/services/{SV[k]["slug"]}/" data-reveal style="--i:{n}"><h3>{SV[k]["name"]}</h3><p>{SV[k]["short"]}</p></a>' for n, k in enumerate(s["rel"]))
    ind = {x["slug"]: x for x in B.INDUSTRIES}
    links = "".join(f'<a href="/industries/{k}/">{ind[k]["name"]}</a>' for k in d["ind"]) + '<a href="/services/website-redesign-trichy/">Website redesign</a><a href="/design-gallery/">Design ideas by industry</a><a href="/guides/website-cost-in-trichy/">Website cost in Trichy</a>'

    body = phero(cr, s["h1"], s["lede"], right=form,
                 tag=f'<p class="pricetag"><b>{s["prices"][0][2]}</b> {s["prices"][0][3]}</p>', kw="Website design in Trichy",
                 btns=f'<a class="btn btn-pri" href="#quote">Get a quote in three steps</a><a class="btn btn-line" href="#work">See sites we built</a>') + f'''
<section class="sec" id="work"><div class="wrap"><div class="head" data-reveal><h2>Websites you can open and check.</h2><p>We opened in 2026, so these are sites our team built and runs for our own group companies. Client websites appear on <a class="tlink" href="/our-work/">Our work</a> once they are live and the owner has agreed in writing.</p></div>{cards(I, service_link=False)}</div></section>
<section class="sec mist" id="deliverables"><div class="wrap"><div class="head" data-reveal><h2>Exactly what you get.</h2><p>{s["fit"]}</p></div>{deliv}<p style="margin-top:24px" data-reveal><a class="btn btn-pri" href="#quote">Get a quote for my website</a></p></div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>What you own at launch.</h2><p class="lede" style="margin-top:20px">No lock-in. You can leave at any time and take everything with you.</p></div>{points(handover)}</div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>How the work runs.</h2><p class="lede" style="margin-top:20px">The same four steps for every client, so you always know what happens next.</p></div>{steps}</div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>What we need from you.</h2><p class="lede" style="margin-top:20px">That is all it takes to start.</p></div>{points(need)}</div></section>
<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>What it costs.</h2><p>Fixed prices. The number here is the number on your invoice.</p></div>{chart([(s["name"], "", pr)])}<p style="margin-top:24px" data-reveal><a class="tlink" href="/pricing/">Compare with all plans</a> <a class="tlink" href="/estimate/" style="margin-left:18px">Estimate my website</a></p></div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>Questions about website design.</h2><p style="margin-top:24px"><a class="btn btn-pri" href="#quote">Get a quote in three steps</a></p></div>{faq_html(allfaq)}</div></section>
<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>Works well with.</h2></div><div class="grid3">{rel}</div></div></section>
<section class="sec-tight"><div class="wrap"><h2 style="font-size:1.35rem;margin-bottom:18px">Related.</h2><div class="chips">{links}</div></div></section>
{cta("Three questions, then one WhatsApp message.", "Tell us your type of business, what the website should do and when you need it. We reply with a written scope, a fixed price from our public list and a date, within two working days.")}'''
    low = float("".join(c for c in s["prices"][0][2] if c.isdigit()))
    sch = [{"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "provider": {"@id": SITE + "/#org"}, "areaServed": ORG["areaServed"], "url": SITE + path,
            "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": low, "offerCount": len(s["prices"])}}, B.faq_schema(allfaq)]
    page(path, s["title"], s["desc"], body, crumbs=cr, schema=sch, prio="0.9")
