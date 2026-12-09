"""WhatsApp automation service page, /services/whatsapp-automation/ (rebuilt 9 Dec 2026).
Same pattern as webdesign.py: what we use ourselves, what each plan includes, running costs in the open,
and a three-step enquiry. Prices, steps and FAQs come from extra.py/content.py and depth.py."""
import enquiry
from depth import DEPTH

BIZ = ["Clinic or hospital", "School or college", "Travel agency", "Shop or showroom", "Recruitment or staffing", "Other service business"]
VOL = ["Fewer than 10 a day", "10 to 50 a day", "More than 50 a day", "Not sure"]
GOAL = ["Answer after closing time", "Bookings and reminders", "Save every enquiry", "Follow up with leads"]
WHEN = ["As soon as possible", "Within a month", "In one to three months", "Just exploring"]


def build(B):
    I, page, phero, points, cta, faq_html, chart, SV, SITE, ORG = B.I, B.page, B.phero, B.points, B.cta, B.faq_html, B.chart, B.SV, B.SITE, B.ORG
    s, d = SV["wa"], DEPTH["wa"]
    path = f'/services/{s["slug"]}/'
    cr = [("Services", "/services/"), (s["name"], None)]
    ck = I["check"]

    form = enquiry.form(I, "Hello Sisco Digital, I would like a quote for WhatsApp automation.", [
        ("What kind of business is it?", enquiry.pick("biz", "Business type", BIZ, "Choose the closest type of business."), True),
        ("What should WhatsApp do for you?", enquiry.pick("vol", "Messages you get", VOL, "Choose roughly how many messages you get.") +
            enquiry.pick("goal", "Main goal", GOAL, "Choose what matters most.") +
            enquiry.pick("when", "Timeline", WHEN, "Choose when you need it."), False),
        ("Where shall we send the quote?", enquiry.text("name", "Your name", "Your name", req=True, auto="name", err="Please tell us your name.") +
            enquiry.text("town", "Town", value="Trichy", auto="address-level2"), False)])

    pr = s["prices"]
    plans = [
        (pr[0][0], pr[0][2], pr[0][3], True, [
            "Your number on Meta's official WhatsApp Business Platform", "Business verified with Meta",
            "A simple menu and instant replies in English and Tamil", "Timings, prices and location answered at once",
            "Every enquiry saved to a sheet or your CRM", "Staff alerted with the conversation so far",
            "Opt-in wording set up for you"]),
        (pr[1][0], pr[1][2], pr[1][3], False, [
            "Everything in Starter", "AI answers written from your own content", "Booking, with a reminder the day before",
            "Payment links", "Follow-up messages", "Connection to your CRM"])]
    deliv = '<div class="deliv">' + "".join(
        f'<article class="{"pick-plan" if pk else ""}" data-reveal style="--i:{n}"><h3>{nm}</h3><p class="amt">{p}</p><p class="when">{per}</p>'
        f'<ul>{"".join(f"<li>{ck}<span>{x}</span></li>" for x in items)}</ul></article>'
        for n, (nm, p, per, pk, items) in enumerate(plans)) + \
        f'<article data-reveal style="--i:2"><h3>{pr[2][0]}</h3><p class="amt">{pr[2][2]}</p><p class="when">{pr[2][3]}</p><p>{pr[2][1]}</p></article></div>'

    own = [("Sisco Holidays: trip enquiries on WhatsApp", 'Every holiday package on <a class="tlink" href="https://siscoholidays.com/" target="_blank" rel="noopener">siscoholidays.com</a> has a WhatsApp button that opens with the trip already written out, so the travel desk knows what the customer wants from the first message.'),
           ("Sisco Jobs: an assistant for candidate questions", "Built in-house for our recruitment firm and being tested on real enquiries. It answers common questions and passes serious enquiries to a recruiter."),
           ("This website", "Every enquiry form here, including the one on this page, opens WhatsApp with the details written out. Nothing is stored on the website.")]
    fit = [("It suits you if", "You get more than about ten messages a day, or you lose enquiries after closing time. Clinics, colleges, travel agents, showrooms and service businesses are the usual fit."),
           ("It is not for you yet if", "You get two messages a week. You do not need this yet, and we will tell you so."),
           ("What it will not do", "Send offers to people who have not agreed to hear from you. That risks your number being blocked, and we will not do it.")]

    steps = '<ol class="steps">' + "".join(f'<li data-reveal style="--i:{n}"><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(d["steps"])) + '</ol>'
    allfaq = s["faqs"] + d["faqs"]
    rel = "".join(f'<a class="tile" href="/services/{SV[k]["slug"]}/" data-reveal style="--i:{n}"><h3>{SV[k]["name"]}</h3><p>{SV[k]["short"]}</p></a>' for n, k in enumerate(s["rel"]))
    ind = {x["slug"]: x for x in B.INDUSTRIES}
    links = "".join(f'<a href="/industries/{k}/">{ind[k]["name"]}</a>' for k in d["ind"]) + f'<a href="/guides/{d["guide"]}/">How WhatsApp automation works</a><a href="/services/ai-chatbot-whatsapp-automation/">AI chat assistant</a>'
    tbl = [(n, dsc, p, per, i == 0) for i, (n, dsc, p, per) in enumerate(pr)]

    body = phero(cr, s["h1"], s["lede"], right=form,
                 tag=f'<p class="pricetag"><b>{pr[0][2]}</b> {pr[0][3]}</p>', kw="WhatsApp automation in Trichy",
                 btns=f'<a class="btn btn-pri" href="#quote">Get a quote in three steps</a><a class="btn btn-line" href="#deliverables">See what is included</a>') + f'''
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>Is it right for you?</h2><p class="lede" style="margin-top:20px">An honest answer before you spend anything.</p></div>{points(fit)}</div></section>
<section class="sec" id="deliverables"><div class="wrap"><div class="head" data-reveal><h2>Exactly what you get.</h2><p>Set-up is paid once. The monthly fee keeps the number, menus and alerts running. Meta's own message charges are passed on at cost.</p></div>{deliv}<p style="margin-top:24px" data-reveal><a class="btn btn-pri" href="#quote">Get a quote for my business</a></p></div></section>
<section class="sec mist" id="work"><div class="wrap split"><div class="sticky" data-reveal><h2>Where we use WhatsApp ourselves.</h2><p class="lede" style="margin-top:20px">We opened in 2026, so these are our own group businesses. Client work appears on <a class="tlink" href="/our-work/">Our work</a> once it is live and the owner agrees in writing.</p></div>{points(own)}</div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>How the work runs.</h2><p class="lede" style="margin-top:20px">Tested on staff phones before a single customer sees it.</p></div>{steps}</div></section>
<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>What it costs.</h2><p>Fixed prices. The number here is the number on your invoice.</p></div>{chart([(s["name"], "", tbl)])}<p style="margin-top:24px" data-reveal><a class="tlink" href="/pricing/">Compare with all plans</a></p></div></section>
<section class="sec"><div class="wrap split"><div class="sticky" data-reveal><h2>Questions about WhatsApp automation.</h2><p style="margin-top:24px"><a class="btn btn-pri" href="#quote">Get a quote in three steps</a></p></div>{faq_html(allfaq)}</div></section>
<section class="sec mist"><div class="wrap"><div class="head" data-reveal><h2>Works well with.</h2></div><div class="grid3">{rel}</div></div></section>
<section class="sec-tight"><div class="wrap"><h2 style="font-size:1.35rem;margin-bottom:18px">Related.</h2><div class="chips">{links}</div></div></section>
{cta("Three questions, then one WhatsApp message.", "Tell us your type of business, how many messages you get and what you want WhatsApp to do. We reply with a written scope and a fixed price within two working days.")}'''
    low = float("".join(c for c in pr[0][2] if c.isdigit()))
    sch = [{"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "provider": {"@id": SITE + "/#org"}, "areaServed": ORG["areaServed"], "url": SITE + path,
            "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": low, "offerCount": 2}}, B.faq_schema(allfaq)]
    page(path, s["title"], s["desc"], body, crumbs=cr, schema=sch, prio="0.9")
