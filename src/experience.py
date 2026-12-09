"""Experience layer, Dec 2026: hero stage, bento services, before/after, website estimate wizard, design gallery.
Called from build.py. Prices are read from build.CHART so the estimate can never drift from the published price list.
Nothing here invents clients, results or testimonials: every design in the gallery is labelled as a demonstration concept."""
import json, re, html


def _price(B, name):
    for _, _, items in B.CHART:
        for n, d, p, per, _ in items:
            if n == name:
                return int(re.sub(r"[^\d]", "", p))
    raise KeyError(name)


def hero_stage(B, sim):
    I = B.I
    return f'''<div class="stage">{sim}
<span class="chip-f a" aria-hidden="true">{I["search"]}Google Search</span>
<span class="chip-f b" aria-hidden="true">{I["home"]}Google Maps</span>
<span class="chip-f c" aria-hidden="true">{I["plus"]}ChatGPT and Gemini</span></div>'''


def bento(B):
    I, SV, mock = B.I, B.SV, B.mock
    def card(k, cls, m=None):
        s = SV[k]
        return f'<a class="bcard {cls}" href="/services/{s["slug"]}/" data-reveal><h3>{s["name"]}</h3><p>{s["short"]}</p>{mock(m) if m else ""}<span class="from">{s["frm"]}{I["arrow"]}</span></a>'
    return ('<div class="bento">' + card("web", "b-3 wide", "site") + card("ai", "b-3 wide dark beam", "ai")
            + card("dm", "b-3") + card("app", "b-3") + card("seo", "b-2") + card("local", "b-2") + card("ads", "b-2") + card("bot", "b-4 wide", "chat")
            + f'<a class="bcard b-2 dark" href="/services/" data-reveal><h3>All services</h3><p>Online stores, branding, social media, CRM set-up, custom software and website care.</p><span class="from">See the full list{I["arrow"]}</span></a></div>')


def before_after():
    return '''<div class="ba" data-reveal>
<div class="side"><div class="bar"><i></i><i></i><i></i><span>Before: a typical older website</span></div><div class="old" aria-hidden="true"><div class="ob">WELCOME TO OUR CLINIC WEBSITE !!!</div><div class="on"><span>HOME</span><span>ABOUT US</span><span>SERVICES</span><span>GALLERY</span><span>CONTACT US</span></div><div class="ot">We are one of the leading clinics established with the aim of providing quality services to all our valued patients with utmost care and dedication since inception. Our mission is to provide best in class services. Our vision is to become most trusted. Please contact us for more details regarding timings and fees and other details by filling the contact form given in the contact us page of this website.</div><div class="og"><i></i><i></i><i></i></div><div class="om">Best viewed in desktop. Site under updation.</div></div></div>
<div class="side after"><div class="bar"><i></i><i></i><i></i><span>After: the same clinic, redesigned</span></div><div class="new" aria-hidden="true"><div class="nh"><span>Your Clinic</span><b>Call now</b></div><div class="nt">Family dentist in Thillai Nagar. Open till 8 pm.</div><p class="np">Fees listed. Same-day appointments on WhatsApp. Parking in front.</p><div class="nb"><span>Book on WhatsApp</span><span>See fees</span></div><div class="ng"><i></i><i></i><i></i></div></div></div>
<span class="tagx l" aria-hidden="true">Before</span><span class="tagx r" aria-hidden="true">After</span>
<span class="hnd" aria-hidden="true"></span>
<input type="range" min="4" max="96" value="50" aria-label="Drag to compare the old design with the redesign">
</div>'''


def tools_section(B):
    I = B.I
    t = [("01", "Website estimate", "Answer five short questions and see an indicative price from our published list.", "/estimate/", "Start the estimate"),
         ("02", "Free website audit", "Send us your address. A person checks speed, design, mobile and search, and replies with what to fix.", "/free-website-audit/", "Request an audit"),
         ("03", "Design gallery", "Ten demonstration concepts for clinics, schools, shops, travel and more.", "/design-gallery/", "Browse the concepts")]
    cards = "".join(f'<a class="tool" href="{u}" data-reveal style="--i:{n}"><span class="n">{k}</span><h3>{h}</h3><p>{p}</p><span class="go">{g}{I["arrow"]}</span></a>' for n, (k, h, p, u, g) in enumerate(t))
    return f'''<section class="slab on-dark sec sd-scale"><div class="wrap">
<div class="split even" style="align-items:center;margin-bottom:clamp(36px,5vw,64px)"><div data-reveal><h2>See the difference before you spend a rupee.</h2><p class="lede" style="color:#C9DAD1;margin-top:18px">Drag the handle. The left side is the kind of website many local businesses still have. The right side is how we would rebuild it: one clear message, fees and hours up front, and a button that starts a WhatsApp chat.</p><p style="margin-top:14px;color:#C9DAD1;font-size:.92rem">This is a demonstration we drew, not a client project.</p></div>{before_after()}</div>
<div class="tools">{cards}</div></div></section>'''


DEMOS = [
 ("health", "Healthcare", "Your Clinic", "#0B6E6E", "#F5B700", "#F6FBFA", "#0E2A2A", "Family dentist in Thillai Nagar. <em>Open till 8 pm.</em>", "Fees listed, doctors introduced, appointments on WhatsApp.", ["Book on WhatsApp", "See fees"], ["Doctor profiles", "Fee list", "Appointment by WhatsApp", "Google Maps directions"]),
 ("edu", "Education", "Your School", "#1E3A8A", "#FBBF24", "#F8FAFF", "#111B3A", "Admissions open for 2027. <em>Visit the campus this week.</em>", "Fee structure, bus routes and results, answered before parents call.", ["Book a campus visit", "Fee structure"], ["Admission enquiry form", "Fee structure page", "Bus routes", "Photo gallery"]),
 ("recruit", "Recruitment", "Your Staffing Firm", "#0A2540", "#E11D48", "#F7F9FC", "#0A1A2B", "Hire trained staff in <em>seven working days.</em>", "Open roles, employer enquiry and candidate registration in one place.", ["Hire staff", "Find a job"], ["Job listings", "Employer enquiry", "Candidate registration", "WhatsApp alerts"]),
 ("travel", "Travel and tourism", "Your Travel Company", "#0F766E", "#FB923C", "#FFFBF5", "#1C1917", "Kodaikanal for the weekend. <em>Everything arranged.</em>", "Packages with dates and prices, and a quote on WhatsApp in minutes.", ["Get a quote", "See packages"], ["Package pages", "Price by group size", "Quote on WhatsApp", "Itinerary PDF"]),
 ("realty", "Real estate", "Your Layouts", "#3F3A2F", "#C9A227", "#FAF8F3", "#1F1B14", "DTCP approved plots <em>near the airport.</em>", "Approval numbers, plot sizes and a price sheet buyers can check.", ["Book a site visit", "Price sheet"], ["Layout map", "Approval documents", "Site visit booking", "Loan partner list"]),
 ("mfg", "Manufacturing", "Your Works", "#1F2937", "#F59E0B", "#F5F6F7", "#111827", "CNC job work, <em>quoted in 24 hours.</em>", "Machine list, tolerances and certificates for purchase managers.", ["Send a drawing", "Machine list"], ["Capability list", "Certificates", "RFQ upload", "Catalogue download"]),
 ("pro", "Professional services", "Your Practice", "#312E81", "#34D399", "#F8F8FC", "#17153B", "GST, audit and company filings, <em>handled on time.</em>", "Services, fees and a calendar of due dates clients can follow.", ["Book a consultation", "Fees"], ["Service pages", "Due-date calendar", "Document checklist", "Client enquiry"]),
 ("food", "Restaurants", "Your Restaurant", "#7C2D12", "#FACC15", "#FFF9F0", "#2A150B", "Chettinad lunch, <em>served till 3.30.</em>", "Menu with prices, table booking and party orders by WhatsApp.", ["See the menu", "Book a table"], ["Menu with prices", "Table booking", "Party orders", "Reviews"]),
 ("shop", "E-commerce", "Your Store", "#831843", "#FDE68A", "#FFF7FA", "#2B0A1A", "Kanchipuram silks, <em>delivered across India.</em>", "A catalogue that takes UPI and cards and updates stock itself.", ["Shop sarees", "Track order"], ["UPI and cards", "Stock tracking", "Order updates on WhatsApp", "Returns page"]),
 ("local", "Local businesses", "Your Service", "#14532D", "#F97316", "#F7FBF7", "#10240F", "AC service in Trichy. <em>At your door in two hours.</em>", "Areas covered, fixed visit charges and one-tap calling.", ["Call now", "Visit charges"], ["Service area list", "Fixed charges", "One-tap call", "Reviews"]),
]


def demo_card(d, n):
    k, ind, name, c1, c2, bg, fg, h, p, btns, feats = d
    return f'''<article class="demo" data-k="{k}" data-reveal style="--i:{n % 2};--c1:{c1};--c2:{c2};--bg:{bg};--fg:{fg}">
<div class="fr" aria-hidden="true"><div class="bar"><i></i><i></i><i></i><span>demonstration concept</span></div><div class="pg"><div class="dn">{name}<span>{btns[0]}</span></div><div class="dh">{h}</div><p class="dp">{p}</p><div class="db"><span>{btns[0]}</span><span>{btns[1]}</span></div><div class="dg"><i></i><i></i><i></i></div></div></div>
<div class="meta"><span class="lab">Demo concept · {ind}</span><h2>{re.sub("<[^>]+>", "", h)}</h2><p>{p}</p><ul class="feat">{"".join(f"<li>{f}</li>" for f in feats)}</ul></div></article>'''


def build(B):
    I, page, phero, cta, wa = B.I, B.page, B.phero, B.cta, B.wa
    P = lambda n: _price(B, n)

    # ---- Website estimate wizard
    rules = {
        "plans": {"launch": {"name": "Launch website (up to 5 pages)", "price": P("Launch website")},
                  "business": {"name": "Business website (up to 12 pages)", "price": P("Business website")},
                  "store": {"name": "Online store", "price": P("Online store or custom site"), "from": True},
                  "custom": {"name": "Custom or larger website", "price": P("Online store or custom site"), "from": True}},
        "extras": {"gbp": {"name": "Google Business Profile set-up", "price": P("Google Business Profile set-up")},
                   "bot": {"name": "AI chat assistant", "price": P("AI chat assistant"), "month": 1999},
                   "logo": {"name": "Logo", "price": P("Logo")},
                   "book": {"name": "Online booking or appointments"}, "tamil": {"name": "Tamil and English versions"},
                   "pay": {"name": "Online payments on a non-store site"}, "motion": {"name": "Custom animation or 3D"}},
        "monthly": {"seo": {"name": "Local Starter SEO", "price": P("Local Starter SEO")}, "ads": {"name": "Ads management", "price": P("Ads management")},
                    "social": {"name": "Social Starter", "price": P("Social Starter")}, "care": {"name": "Care Plus", "price": P("Care Plus")}}}
    inr = lambda n: "₹" + f"{n:,}"
    def opt(name, value, title, sub, price="", typ="radio", checked=False):
        return f'<label class="opt"><input type="{typ}" name="{name}" value="{value}"{" checked" if checked else ""}><span class="tx"><b>{title}</b><small>{sub}</small></span>{f"<span>{price}</span>" if price else ""}</label>'
    nav = lambda back=True, nxt="Next": f'<div class="wnav">{"<button class=\'btn btn-line\' type=\'button\' data-go=\'back\' style=\'color:var(--forest);border-color:var(--line)\'>Back</button>" if back else ""}<button class="btn btn-pri" type="button" data-go="next">{nxt}{I["arrow"]}</button></div>'
    ex, mo, pl = rules["extras"], rules["monthly"], rules["plans"]
    steps = f'''<fieldset class="wstep"><legend>What do you need?</legend><p>Pick the closest one. You can change it later.</p>
{opt("type", "new", "A new website", "You have no website, or want to start again.", checked=True)}
{opt("type", "redesign", "A redesign", "You have a website and want it rebuilt properly.")}
{opt("type", "store", "An online store", "Sell products with UPI and cards.", "from " + inr(pl["store"]["price"]))}
{opt("type", "custom", "Something custom", "A portal, booking system or a larger site.", "from " + inr(pl["custom"]["price"]))}{nav(False)}</fieldset>
<fieldset class="wstep" hidden><legend>How big is it?</legend><p>Count the pages you would show a customer: home, about, each service, contact.</p>
{opt("size", "s", "Up to 5 pages", "Enough for most shops, clinics and consultants.", inr(pl["launch"]["price"]), checked=True)}
{opt("size", "m", "6 to 12 pages", "A page for each service, plus an AI chat assistant.", inr(pl["business"]["price"]))}
{opt("size", "l", "More than 12 pages", "Many services, branches or a catalogue.", "from " + inr(pl["custom"]["price"]))}
<p style="font-size:.92rem">For online stores and custom sites the size is settled in the quote.</p>{nav()}</fieldset>
<fieldset class="wstep" hidden><legend>Anything extra?</legend><p>Tick what applies. Items without a price are quoted after a short call.</p>
{opt("extra", "gbp", ex["gbp"]["name"], "Your Google Maps listing claimed and completed.", inr(ex["gbp"]["price"]), "checkbox")}
{opt("extra", "bot", ex["bot"]["name"], "Answers questions on your site or WhatsApp at any hour.", inr(ex["bot"]["price"]) + " + " + inr(1999) + "/mo", "checkbox")}
{opt("extra", "logo", ex["logo"]["name"], "Three ideas to choose from, and all the files.", inr(ex["logo"]["price"]), "checkbox")}
{opt("extra", "book", ex["book"]["name"], "Customers pick a time themselves.", "Quoted", "checkbox")}
{opt("extra", "tamil", ex["tamil"]["name"], "Every page in both languages.", "Quoted", "checkbox")}
{opt("extra", "pay", ex["pay"]["name"], "Take advance payments or fees.", "Quoted", "checkbox")}
{opt("extra", "motion", ex["motion"]["name"], "Beyond our standard motion.", "Quoted", "checkbox")}{nav()}</fieldset>
<fieldset class="wstep" hidden><legend>Do you want customers from it every month?</legend><p>Optional. Monthly plans run month to month and can be stopped at any time.</p>
{opt("grow", "seo", mo["seo"]["name"], "Rank on Google and Maps in your area.", inr(mo["seo"]["price"]) + "/mo", "checkbox")}
{opt("grow", "ads", mo["ads"]["name"], "Google, Instagram and Facebook ads in your account. Ad budget is separate.", inr(mo["ads"]["price"]) + "/mo", "checkbox")}
{opt("grow", "social", mo["social"]["name"], "12 designed posts and 2 reels a month.", inr(mo["social"]["price"]) + "/mo", "checkbox")}
{opt("grow", "care", mo["care"]["name"], "Content edits within two working days.", inr(mo["care"]["price"]) + "/mo", "checkbox")}{nav()}</fieldset>
<fieldset class="wstep" hidden><legend>Where should we send the plan?</legend><p>This opens WhatsApp with your estimate written out. Nothing is stored on this website.</p>
<label class="field">Business name<input name="biz" required autocomplete="organization" placeholder="For example, Sri Lakshmi Dental"></label>
<label class="field">Your name<input name="who" required autocomplete="name"></label>
<label class="field">Current website, if you have one<input name="site" inputmode="url" placeholder="yourbusiness.in"></label>
<label class="field">When do you want it live?<select name="when"><option>Within a month</option><option>In one to three months</option><option>No fixed date</option></select></label>
<label class="field">Budget you have in mind<select name="budget"><option>Under ₹25,000</option><option>₹25,000 to ₹60,000</option><option>₹60,000 to ₹1,50,000</option><option>Above ₹1,50,000</option><option>Not sure yet</option></select></label>
<label class="field">What matters most?<select name="goal"><option>More calls and WhatsApp enquiries</option><option>Look more professional</option><option>Sell online</option><option>Show up on Google and Maps</option><option>Save staff time with automation</option></select></label>
<div class="wnav"><button class="btn btn-line" type="button" data-go="back" style="color:var(--forest);border-color:var(--line)">Back</button><button class="btn btn-tur" type="submit">{I["wa"]}Send my estimate on WhatsApp</button></div></fieldset>'''
    body = phero([("Website estimate", None)], "What will your website cost? Find out in a minute.", "Five short questions. The figures come straight from our published price list, so the number you see is the number we start from.", btns=f'<a class="btn btn-pri" href="#estimate">Start the estimate{I["arrow"]}</a><a class="btn btn-line" href="/pricing/">See the full price list</a>') + f'''
<section class="sec" id="estimate" style="padding-top:0"><div class="wrap"><form class="wiz" data-wiz data-rules="{html.escape(json.dumps(rules, ensure_ascii=False), quote=True)}">
<div><div class="wiz-steps" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>{steps}</div>
<aside class="bill sticky" aria-live="polite"><p class="bt">Your indicative estimate</p><ul id="w-list"></ul>
<dl><div><dt>You pay once</dt><dd id="w-once">{inr(pl["launch"]["price"])}</dd></div><div><dt>Then each month</dt><dd id="w-month">Nothing</dd></div></dl>
<p id="w-qbox" hidden><b style="color:#fff">Quoted after a call:</b> <span id="w-quote"></span></p>
<p>Indicative only. The final price is confirmed in writing after a short conversation about your business. Domain, hosting and security certificate are included for the first year; renewal is {inr(P("Yearly renewal"))} a year after that.</p></aside>
</form></div></section>
<section class="sec mist"><div class="wrap split"><div class="sticky" data-reveal><h2>What happens after you send it.</h2><p class="lede" style="margin-top:20px">No sales script. One person reads your answers and replies.</p></div>
<ol class="rail"><li><div><h3>We reply on WhatsApp</h3><p>From our Thillai Nagar office, Monday to Saturday, 9:30 am to 6:30 pm.</p><small>Step 1</small></div></li>
<li><div><h3>A short call or a visit</h3><p>Fifteen minutes to understand what you sell and who buys it.</p><small>Step 2</small></div></li>
<li><div><h3>A fixed price in writing</h3><p>What is included, what is not, and the date it goes live.</p><small>Step 3</small></div></li>
<li><div><h3>Work starts when you say so</h3><p>You approve the written price before any work begins.</p><small>Your decision</small></div></li></ol></div></section>
{cta()}'''
    page("/estimate/", "Website Cost Estimator for Trichy Businesses | Sisco Digital", "Answer five questions and see an indicative website price from our published price list. Websites in Trichy from ₹14,999, monthly plans shown separately.", body, crumbs=[("Website estimate", None)], prio="0.8")

    # ---- Design gallery
    chips = '<div class="dchips" role="group" aria-label="Filter by industry"><button type="button" data-k="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-k="{d[0]}" aria-pressed="false">{d[1]}</button>' for d in DEMOS) + '</div>'
    body = phero([("Design gallery", None)], "Ten ways your website could look.", "These are demonstration concepts we designed to show our thinking for each kind of business. They are not client projects. Real client work appears on Our work once it is live and the owner has agreed.", btns=f'<a class="btn btn-pri" href="/estimate/">Estimate my website{I["arrow"]}</a><a class="btn btn-line" href="/our-work/">See our real work</a>') + f'''
<section class="sec" style="padding-top:0"><div class="wrap">{chips}<div class="dgrid">{"".join(demo_card(d, n) for n, d in enumerate(DEMOS))}</div></div></section>
<section class="sec mist"><div class="wrap split even" style="align-items:center"><div data-reveal><h2>Old website? See what changes.</h2><p class="lede" style="margin-top:18px">Drag the handle to compare. The redesign leads with what a customer wants to know: what you do, where, when you are open and how to reach you.</p><p style="margin-top:14px;color:var(--mute);font-size:.92rem">A demonstration we drew, not a client project.</p></div>{before_after()}</div></section>
{cta("Like one of these? We will design yours.", "Tell us which concept is closest, and we will talk through what your own website needs.")}'''
    page("/design-gallery/", "Website Design Ideas by Industry in Trichy | Sisco Digital", "Ten demonstration website concepts for clinics, schools, shops, travel and real estate, by Sisco Digital in Trichy. Browse them for your trade.", body, crumbs=[("Design gallery", None)], prio="0.7")
