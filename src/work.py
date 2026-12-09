"""Websites we can show (9 Dec 2026). Only sites our own team built and runs for the Sisco group.
Every fact here was checked on the live site on 9 Dec 2026. Re-check before changing a number.
Client websites are added only once they are live and the owner has agreed in writing (see /results/)."""

WORK = [
    {"key": "siscoholidays.com", "url": "https://siscoholidays.com/", "kind": "Travel company", "ind": "Travel agency",
     "h": "A travel desk that takes trip enquiries on WhatsApp.",
     "p": "Built for Sisco Holidays, our group's travel company in Thillai Nagar.",
     "facts": ["100 holiday packages across 36 destinations, each with a day-by-day plan",
               "Flights, cabs, pilgrimage tours and medical travel on their own pages",
               "Every package has a WhatsApp button that opens with the trip details"]},
    {"key": "thillainagar.com", "url": "https://thillainagar.com/", "kind": "Local directory", "ind": "Local guide",
     "h": "A neighbourhood guide with search, a map and Tamil pages.",
     "p": "Published by the Sisco group for Thillai Nagar, Trichy 620018.",
     "facts": ["Over 150 hospitals, banks, shops, schools and offices, listed street by street",
               "Search box, a street map and a page for each main road and cross street",
               "A Tamil version of the guide"]},
    {"key": "siscodigital.com", "url": "/", "kind": "This website", "ind": "Agency",
     "h": "The site you are reading, built without a template.",
     "p": "Designed, written and built by us, and the place we test everything first.",
     "facts": ["More than sixty pages: services, industries, towns and guides",
               "Published prices on every service page",
               "Set up for Google and for AI assistants such as ChatGPT and Gemini"]},
]


def cards(I, service_link=True, n=None):
    """Portfolio cards. Each card links to the live site and, when service_link is set, to the website design service."""
    out = ""
    for k, w in enumerate(WORK[:n] if n else WORK):
        ext = "" if w["url"] == "/" else ' target="_blank" rel="noopener"'
        facts = "".join(f"<li>{f}</li>" for f in w["facts"])
        svc = '<a class="tlink" href="/services/website-design-trichy/">How we build sites like this</a>' if service_link else ""
        out += (f'<article class="work-card" data-reveal style="--i:{k}"><span class="pricetag"><b>{w["key"]}</b> {w["kind"]}</span>'
                f'<h3>{w["h"]}</h3><p>{w["p"]}</p><ul>{facts}</ul>'
                f'<p class="wc-links"><a class="tlink" href="{w["url"]}"{ext}>Open the site</a>{svc}</p></article>')
    return f'<div class="grid3">{out}</div>'
