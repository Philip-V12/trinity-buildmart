"""Build the town landing pages and keep the rest of the site's geo signals in sync.

Run from the repo root:  python seo/build_location_pages.py
Safe to re-run: it regenerates the town pages, the areas hub, the sitemap, and
rewrites only the marked blocks in the existing pages.
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from towns import PRODUCTS, TOWNS  # noqa: E402
from guides import CATEGORY_GUIDES, CATEGORY_SYNONYMS, GUIDES, value_section  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "main-site"
BASE = "https://trinitybuildmart.com"
TODAY = datetime.date.today().isoformat()
PHONE_WA = "917034911555"
BIZ = {"@id": f"{BASE}/#business"}
BY_SLUG = {t["slug"]: t for t in TOWNS}
NL = "\r\n" if b"\r\n" in (SITE / "index.html").read_bytes() else "\n"


def read(p):
    """Read text, remembering whether the file used Windows line endings."""
    raw = Path(p).read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n")


def write(p, text):
    """Write with CRLF if the repo's pages use it, so git diffs stay small."""
    Path(p).write_bytes(text.replace("\n", NL).encode("utf-8"))


CATEGORY_PAGES = ["vox-kerala.html", "quick-step-laminate.html", "decking.html", "glass-solutions.html"]
ALL_PAGES = ["index.html", "about.html", "contact.html", "projects.html"] + CATEGORY_PAGES

# Titles kept to 60 characters or fewer so the brand is not truncated in results.
TITLE_FIXES = {
    "index.html": "VOX, Quick-Step &amp; Decking in Kochi | Trinity Buildmart",
    "vox-kerala.html": "VOX SPC Flooring &amp; Wall Panels Kerala | Trinity Buildmart",
    "glass-solutions.html": "Saint-Gobain Glass Railings in Kochi | Trinity Buildmart",
    "quick-step-laminate.html": "Quick-Step Laminate Flooring in Kochi | Trinity Buildmart",
    "decking.html": "WPC &amp; Wood Decking in Kochi, Kerala | Trinity Buildmart",
    "projects.html": "Flooring &amp; Decking Projects in Kerala | Trinity Buildmart",
}

OUTSIDE_KOCHI_ANSWER = (
    "Yes. Trinity Buildmart supplies across Kerala, including Kochi, Ernakulam, Piravom, Vaikom, "
    "Ettumanoor, Kottayam, Changanacherry, Thengana, Karukachal, Thiruvalla and Kumbanad. Send your "
    "location and approximate area on WhatsApp to +91 7034911555 to check availability."
)
OLD_OUTSIDE_KOCHI = (
    "Yes. Trinity Buildmart supplies across Kerala, including Ernakulam, Thrissur, Kottayam, and Trivandrum. "
    "Send your location and approximate area on WhatsApp to +91 7034911555 to check availability."
)


def esc(s):
    return html.escape(s, quote=True)


def town_url(t):
    return f"{BASE}/building-materials-{t['slug']}"


def town_path(t):
    return f"/building-materials-{t['slug']}"


def place(t):
    return {
        "@type": "City",
        "name": t["name"],
        **({"alternateName": t["alt"]} if t["alt"] else {}),
        "containedInPlace": {"@type": "AdministrativeArea", "name": f"{t['district']} district, Kerala"},
    }


def area_served_list():
    return [{"@type": "State", "name": "Kerala"}] + [place(t) for t in TOWNS] + [
        {"@type": "City", "name": "Thrissur"},
        {"@type": "City", "name": "Thiruvananthapuram"},
    ]


def ld_script(graph):
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">' + body.replace("<", "\\u003c") + "</script>"


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


# ---------------------------------------------------------------- template parts
template = read(SITE / "decking.html")
HEADER = re.search(r"  <header class=\"navbar.*?</header>", template, re.S).group(0)
HEADER = HEADER.replace(' active-parent', '')
FOOTER = re.search(r"  <footer class=\"footer\">.*?</footer>", template, re.S).group(0)
HEAD_ASSETS = re.search(r"  <link rel=\"preconnect\".*?<link rel=\"stylesheet\" href=\"assets/css/styles.css\" />", template, re.S).group(0)
BUSINESS_NODE = None
for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', template, re.S):
    for node in json.loads(block).get("@graph", []):
        if node.get("@type") == "HomeAndConstructionBusiness":
            BUSINESS_NODE = node
BUSINESS_NODE["areaServed"] = area_served_list()
WEBSITE_NODE = {"@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/", "name": "Trinity Buildmart",
                "inLanguage": "en-IN", "publisher": BIZ}

FOOTER_LINKS = ['<li><a href="/areas-we-serve">Areas We Serve</a></li>',
                '<li><a href="/guides">Price &amp; Buying Guides</a></li>']
QUOTE_LI = '<li><a href="/contact#quote-hub-section">Request a Quote</a></li>'


def ensure_footer_links(s):
    """Add any missing footer links to the Company column, just above Request a Quote."""
    for link in FOOTER_LINKS:
        if link not in s:
            s = s.replace(QUOTE_LI, link + "\n            " + QUOTE_LI, 1)
    return s


def footer():
    return ensure_footer_links(FOOTER)


def head(title, desc, url, placename, og_image="home.jpg"):
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
  <meta name="geo.region" content="IN-KL" />
  <meta name="geo.placename" content="{placename}" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:locale" content="en_IN" />
  <meta property="og:image" content="{BASE}/assets/img/og/{og_image}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:site_name" content="Trinity Buildmart" />
  <meta name="twitter:card" content="summary_large_image" />
{HEAD_ASSETS}
"""


def faq_html(faqs):
    items = []
    for i, (q, a) in enumerate(faqs):
        cls = "faq-item open" if i == 0 else "faq-item"
        items.append(f'          <div class="{cls}"><button type="button" class="faq-q"><span>{esc(q)}</span><span>+</span></button><div class="faq-a"><p>{esc(a)}</p></div></div>')
    return "\n".join(items)


def faq_node(url, faqs):
    return {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


# ---------------------------------------------------------------- town pages
def town_faqs(t):
    if t["km"]:
        supply = (f"Do you supply building materials to {t['name']}?",
                  f"Yes. Trinity Buildmart supplies VOX, Quick-Step, decking and Saint-Gobain glass to {t['name']}, "
                  f"about {t['km']} km from our Palarivattom office. Send your location and approximate area on "
                  f"WhatsApp to +91 7034911555 to confirm availability and delivery.")
    else:
        supply = (f"Do you deliver building materials within {t['name']}?",
                  f"Yes. Our office is in Palarivattom, so {t['name']} is our home area. Send your location and "
                  f"approximate area on WhatsApp to +91 7034911555 to confirm availability and delivery.")
    branded = ("Why choose branded products over cheap imports?",
               "Cheap non-branded and Chinese products often begin warping, swelling or delaminating after 2 to 3 years. "
               "Branded products such as VOX, Quick-Step and Saint-Gobain come with manufacturer warranty and typically last 10 years or more.")
    return [supply] + t["faqs"] + [branded]


def build_town(t):
    name = t["name"]
    alt = f" ({', '.join(t['alt'])})" if t["alt"] else ""
    url = town_url(t)
    title = f"Flooring &amp; Decking in {esc(name)} | Trinity Buildmart"
    desc = (f"VOX SPC flooring, wall panels, Quick-Step laminate, WPC decking and Saint-Gobain glass for "
            f"{name}. Get a WhatsApp quote with GST billing.")
    placename = f"{name}, {t['district']}, Kerala"
    faqs = town_faqs(t)

    cards = []
    for key in t["order"]:
        p = PRODUCTS[key]
        h = p["h"].format(t=esc(name))
        cards.append(
            f'        <article class="sub-card"><div class="sub-card-body"><span class="section-kicker">{p["kicker"]}</span>'
            f'<h3>{h}</h3><p>{p["p"]}</p><a class="btn-primary" href="{p["href"]}">View {p["a"]}</a></div></article>')

    near = " &middot; ".join(
        f'<a href="{town_path(BY_SLUG[s])}">Building materials in {esc(BY_SLUG[s]["name"])}</a>' for s in t["near"])
    wa_text = f"Hi Trinity Buildmart, I need a quote for a project in {name}."
    wa = f"https://wa.me/{PHONE_WA}?text=" + re.sub(r" ", "%20", wa_text)
    distance = f"About {t['km']} km from our Palarivattom office" if t["km"] else "Served directly from our Palarivattom office"

    graph = [
        BUSINESS_NODE, WEBSITE_NODE,
        {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Areas We Serve", "item": f"{BASE}/areas-we-serve"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]},
        {"@type": "WebPage", "@id": f"{url}#webpage", "url": url, "name": strip_tags(title), "description": desc,
         "inLanguage": "en-IN", "dateModified": TODAY, "isPartOf": {"@id": f"{BASE}/#website"}, "about": BIZ,
         "breadcrumb": {"@id": f"{url}#breadcrumb"}},
        {"@type": "Service", "@id": f"{url}#service",
         "name": f"Flooring, wall panels, decking and glass supply in {name}",
         "serviceType": "Building materials supply", "provider": BIZ, "areaServed": place(t), "url": url,
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": f"Building materials for {name}", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Product", "name": strip_tags(PRODUCTS[k]["h"].format(t=name)),
                                                 "url": f"{BASE}{PRODUCTS[k]['href']}"}} for k in t["order"]]}},
        faq_node(url, faqs),
    ]
    context = "\n".join(f'        <p class="answer-text">{esc(p)}</p>' for p in t["context"])

    page = head(title, esc(desc), url, placename) + f"""  {ld_script(graph)}
</head>
<body>
{HEADER}
  <main>
    <div class="sub-hero"><div class="container"><span class="section-kicker" style="color:#F2C6AE;">{esc(t['district'])} district &bull; {distance}</span><h1>Flooring, Wall Panels, Decking &amp; Glass in {esc(name)}{esc(alt)}</h1><p>{esc(t['lead'])}</p></div></div>
    <section class="section answer-section" style="padding-top:4rem;padding-bottom:1rem;">
      <div class="container answer-wrap">
        <h2 class="section-title">Where can I buy branded flooring and building materials in {esc(name)}?</h2>
        <p class="answer-text">Trinity Buildmart, the official VOX reseller in Kerala, supplies {esc(name)} with VOX SPC flooring, wall panels and ceilings, Quick-Step laminate flooring, natural wood and WPC decking, and Saint-Gobain glass partitions and railings. Every product is a reputed brand with manufacturer warranty, and every bill is GST invoiced.</p>
{context}
      </div>
    </section>
    <div class="section" style="padding-top:2.5rem;"><div class="container">
      <h2 class="section-title">Products we supply in {esc(name)}</h2>
      <div class="grid-3">
{chr(10).join(cards)}
      </div>
    </div></div>
    <section class="section answer-section">
      <div class="container answer-wrap">
        <h2 class="section-title">How to order from {esc(name)}</h2>
        <p class="answer-text">Send your room sizes, drawings or site photos on WhatsApp to +91 7034911555, or email sales@trinitybuildmart.com. We reply with a written quote for branded options and GST billing. For glass, every size and hole is confirmed by measurement before the glass is toughened, because toughened glass cannot be cut afterwards.</p>
        <p class="answer-text"><a class="btn-primary" href="{wa}" target="_blank" rel="noopener">WhatsApp a quote request for {esc(name)}</a> &nbsp; <a href="/contact#quote-hub-section">or use the quote form</a></p>
        <h2 class="section-title faq-title">{esc(name)}: common questions</h2>
        <div class="faq-list">
{faq_html(faqs)}
        </div>
        <p class="answer-text" style="margin-top:2rem;"><strong>Nearby:</strong> {near} &middot; <a href="/areas-we-serve">All areas we serve</a></p>
        <p class="answer-text"><strong>Price guides:</strong> {town_guides()}</p>
      </div>
    </section>
  </main>
{footer()}
  <script src="assets/js/main.js"></script>
</body>
</html>
"""
    write(SITE / f"building-materials-{t['slug']}.html", page)
    return strip_tags(title), desc


def build_hub():
    url = f"{BASE}/areas-we-serve"
    title = "Areas We Serve in Central Kerala | Trinity Buildmart"
    desc = ("Trinity Buildmart supplies VOX, Quick-Step, WPC decking and Saint-Gobain glass to Kochi, Kottayam, "
            "Changanacherry, Thiruvalla, Vaikom, Piravom and more.")
    rows = []
    for t in TOWNS:
        dist = f"about {t['km']} km" if t["km"] else "our home area"
        rows.append(f'        <article class="sub-card"><div class="sub-card-body"><span class="section-kicker">{esc(t["district"])} district &bull; {dist}</span>'
                    f'<h3>{esc(t["name"])}</h3><p>{esc(t["lead"])}</p><a class="btn-primary" href="{town_path(t)}">Building materials in {esc(t["name"])}</a></div></article>')
    graph = [BUSINESS_NODE, WEBSITE_NODE,
             {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
                 {"@type": "ListItem", "position": 2, "name": "Areas We Serve", "item": url}]},
             {"@type": "CollectionPage", "@id": f"{url}#webpage", "url": url, "name": title, "description": desc,
              "inLanguage": "en-IN", "dateModified": TODAY, "isPartOf": {"@id": f"{BASE}/#website"}, "about": BIZ,
              "hasPart": [{"@type": "WebPage", "url": town_url(t), "name": f"Building materials in {t['name']}"} for t in TOWNS]}]
    page = head(esc(title), esc(desc), url, "Central Kerala") + f"""  {ld_script(graph)}
</head>
<body>
{HEADER}
  <main>
    <div class="sub-hero"><div class="container"><span class="section-kicker" style="color:#F2C6AE;">Ernakulam &bull; Kottayam &bull; Pathanamthitta</span><h1>Areas We Serve in Central Kerala</h1><p>From our Palarivattom office in Ernakulam, Trinity Buildmart supplies branded flooring, wall panels, ceilings, decking and glass to homes, offices, resorts and builders across central Kerala.</p></div></div>
    <section class="section answer-section" style="padding-top:4rem;padding-bottom:1rem;">
      <div class="container answer-wrap">
        <h2 class="section-title">Which areas does Trinity Buildmart supply?</h2>
        <p class="answer-text">Trinity Buildmart supplies Kochi and all of Ernakulam district, Piravom, Vaikom, Ettumanoor, Kottayam, Changanacherry, Thengana, Karukachal, Thiruvalla and Kumbanad, and takes orders from elsewhere in Kerala, including Thrissur and Thiruvananthapuram. Send your location on WhatsApp to +91 7034911555 to confirm availability and delivery.</p>
      </div>
    </section>
    <div class="section" style="padding-top:2.5rem;"><div class="container">
      <div class="grid-3">
{chr(10).join(rows)}
      </div>
    </div></div>
  </main>
{footer()}
  <script src="assets/js/main.js"></script>
</body>
</html>
"""
    write(SITE / "areas-we-serve.html", page)


# ---------------------------------------------------------------- existing pages
AREAS_START, AREAS_END = "<!-- areas-served:start -->", "<!-- areas-served:end -->"
CATEGORY_LINKS = {
    "vox-kerala.html": ("VOX SPC flooring and wall panels", "spc"),
    "quick-step-laminate.html": ("Quick-Step laminate flooring", "laminate"),
    "decking.html": ("WPC and wood decking", "decking"),
    "glass-solutions.html": ("Saint-Gobain glass partitions and railings", "glass"),
}


def areas_block(fname):
    label, key = CATEGORY_LINKS[fname]
    links = "\n".join(
        f'          <li><a href="{town_path(t)}" style="text-decoration:underline;text-underline-offset:3px;">{PRODUCTS[key]["h"].format(t=esc(t["name"]))}</a></li>' for t in TOWNS)
    return f"""    {AREAS_START}
    <section class="section" style="padding-top:1rem;">
      <div class="container answer-wrap">
        <h2 class="section-title">{esc(label[0].upper() + label[1:])} across central Kerala</h2>
        <p class="answer-text">We supply {esc(label)} from our Palarivattom office to Kochi, Ernakulam district, Kottayam district and the Thiruvalla area. Choose your town for local advice and a quick WhatsApp quote.</p>
        <ul style="list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:0.6rem 1.5rem;max-width:820px;">
{links}
        </ul>
      </div>
    </section>
    {AREAS_END}
"""


def update_ld(s, fname):
    def fix(m):
        data = json.loads(m.group(1))
        for node in data.get("@graph", []):
            if node.get("@type") == "HomeAndConstructionBusiness":
                node["areaServed"] = area_served_list()
            if node.get("@type") == "Service":
                node["areaServed"] = area_served_list()
            if node.get("@type") in ("WebPage", "AboutPage", "ContactPage", "CollectionPage"):
                if fname in TITLE_FIXES:
                    node["name"] = html.unescape(TITLE_FIXES[fname])
                node["dateModified"] = TODAY
            if node.get("@type") == "FAQPage":
                for q in node["mainEntity"]:
                    if q["name"] == "Do you supply materials outside Kochi?":
                        q["acceptedAnswer"]["text"] = OUTSIDE_KOCHI_ANSWER
        return ld_script(data["@graph"])
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)


def update_existing():
    for fname in ALL_PAGES:
        p = SITE / fname
        s = read(p)
        s = update_ld(s, fname)
        if fname in TITLE_FIXES:
            new = TITLE_FIXES[fname]
            s = re.sub(r"<title>.*?</title>", f"<title>{new}</title>", s, count=1)
            s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{new}\2", s, count=1)
        s = s.replace(OLD_OUTSIDE_KOCHI, OUTSIDE_KOCHI_ANSWER)
        s = ensure_footer_links(s)
        if fname in CATEGORY_LINKS:
            for start, end in ((GUIDES_START, GUIDES_END), (AREAS_START, AREAS_END)):
                s = re.sub(re.escape("    " + start) + r".*?" + re.escape(end) + "\n", "", s, flags=re.S)
            s = s.replace("  </main>", guides_block(fname) + areas_block(fname) + "  </main>", 1)
        write(p, s)


# ---------------------------------------------------------------- guides
GUIDES_START, GUIDES_END = "<!-- guides:start -->", "<!-- guides:end -->"
GUIDE_BY_SLUG = {g["slug"]: g for g in GUIDES}
PRICE_GUIDES = [g for g in GUIDES if g["kind"] == "price"]


def town_guides():
    return " &middot; ".join(f'<a href="/{g["slug"]}">{g["h1"]}</a>' for g in PRICE_GUIDES)


def table_html(t):
    head = "".join(f'<th scope="col">{h}</th>' if h else "<td></td>" for h in t["head"])
    rows = "\n".join(
        "              <tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>"
        for r in t["rows"])
    return f"""        <div class="compare-scroll" tabindex="0" role="region" aria-label="{esc(t['caption'])}">
          <table class="compare-table">
            <caption>{t['caption']}</caption>
            <thead><tr>{head}</tr></thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>"""


def section_html(sec):
    out = [f'        <h2 class="section-title" style="margin-top:2.5rem;">{sec["h"]}</h2>']
    out += [f'        <p class="answer-text">{p}</p>' for p in sec.get("paras", [])]
    if sec.get("bullets"):
        items = "\n".join(f'          <li style="margin-bottom:0.6rem;">{b}</li>' for b in sec["bullets"])
        out.append(f'        <ul class="answer-text" style="padding-left:1.2rem;">\n{items}\n        </ul>')
    if sec.get("table"):
        out.append(table_html(sec["table"]))
    return "\n".join(out)


def build_guide(g):
    url = f"{BASE}/{g['slug']}"
    sections = list(g["sections"])
    if g.get("value"):
        sections.insert(len(sections) - 1, value_section(*g["value"]))
    body = "\n".join(section_html(sec) for sec in sections)
    related = " &middot; ".join(f'<a href="{h}">{esc(l)}</a>' for h, l in g["related"])
    d = datetime.date.fromisoformat(TODAY)
    pretty_date = f"{d.day} {d:%B %Y}"
    hub_name = "Price & Buying Guides"
    graph = [
        BUSINESS_NODE, WEBSITE_NODE,
        {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": hub_name, "item": f"{BASE}/guides"},
            {"@type": "ListItem", "position": 3, "name": strip_tags(g["h1"]), "item": url}]},
        {"@type": "Article", "@id": f"{url}#article", "headline": strip_tags(g["h1"]), "description": g["desc"],
         "url": url, "mainEntityOfPage": url, "inLanguage": "en-IN", "datePublished": TODAY, "dateModified": TODAY,
         "author": BIZ, "publisher": BIZ, "image": f"{BASE}/assets/img/og/home.jpg",
         "about": [{"@type": "Thing", "name": k} for k in g["keywords"][:3]],
         "isPartOf": {"@id": f"{BASE}/#website"}, "breadcrumb": {"@id": f"{url}#breadcrumb"}},
        faq_node(url, g["faqs"]),
    ]
    title = esc(g["title"])
    page = head(title, esc(g["desc"]), url, "Kerala") + f"""  {ld_script(graph)}
</head>
<body>
{HEADER}
  <main>
    <div class="sub-hero"><div class="container"><span class="section-kicker" style="color:#F2C6AE;">{g['kicker']}</span><h1>{g['h1']}</h1><p>Updated {pretty_date} &bull; Trinity Buildmart, official VOX reseller in Kerala</p></div></div>
    <section class="section answer-section" style="padding-top:4rem;">
      <div class="container answer-wrap">
{chr(10).join(f'        <p class="answer-text" style="font-size:1.08rem;">{p}</p>' for p in g['answer'])}
{body}
        <p class="answer-text" style="margin-top:2rem;"><a class="btn-primary" href="https://wa.me/917034911555" target="_blank" rel="noopener">Get a WhatsApp quote</a> &nbsp; <a href="/contact#quote-hub-section">or use the quote form</a></p>
        <h2 class="section-title faq-title" id="faq">Common questions</h2>
        <div class="faq-list">
{faq_html(g['faqs'])}
        </div>
        <p class="answer-text" style="margin-top:2rem;"><strong>Related:</strong> {related} &middot; <a href="/guides">All guides</a> &middot; <a href="/areas-we-serve">Areas we serve</a></p>
      </div>
    </section>
  </main>
{footer()}
  <script src="assets/js/main.js"></script>
</body>
</html>
"""
    write(SITE / f"{g['slug']}.html", page)


def build_guides_hub():
    url = f"{BASE}/guides"
    title = "Flooring, Decking &amp; Glass Price Guides | Trinity Buildmart"
    desc = ("Price and buying guides for SPC flooring, laminate, WPC decking, wall panels, glass railings and shower "
            "cubicles in Kerala, from the official VOX reseller.")
    def cards(kind):
        return "\n".join(
            f'        <article class="sub-card"><div class="sub-card-body"><span class="section-kicker">{g["kicker"]}</span>'
            f'<h3>{g["h1"]}</h3><p>{esc(g["desc"])}</p><a class="btn-primary" href="/{g["slug"]}">Read the guide</a></div></article>'
            for g in GUIDES if g["kind"] == kind)
    graph = [BUSINESS_NODE, WEBSITE_NODE,
             {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
                 {"@type": "ListItem", "position": 2, "name": "Price & Buying Guides", "item": url}]},
             {"@type": "CollectionPage", "@id": f"{url}#webpage", "url": url, "name": strip_tags(title),
              "description": desc, "inLanguage": "en-IN", "dateModified": TODAY,
              "isPartOf": {"@id": f"{BASE}/#website"}, "about": BIZ,
              "hasPart": [{"@type": "Article", "url": f"{BASE}/{g['slug']}", "name": strip_tags(g["h1"])} for g in GUIDES]}]
    page = head(title, esc(desc), url, "Kerala") + f"""  {ld_script(graph)}
</head>
<body>
{HEADER}
  <main>
    <div class="sub-hero"><div class="container"><span class="section-kicker" style="color:#F2C6AE;">Price &amp; buying guides</span><h1>Flooring, Decking &amp; Glass Price Guides for Kerala</h1><p>What sets the price per sq ft, how to compare quotes fairly, and which product suits which room, from the official VOX reseller in Kerala.</p></div></div>
    <div class="section" style="padding-top:4rem;padding-bottom:1rem;"><div class="container">
      <h2 class="section-title">Price guides</h2>
      <div class="grid-3">
{cards("price")}
      </div>
    </div></div>
    <div class="section" style="padding-top:2.5rem;"><div class="container">
      <h2 class="section-title">Buying guides</h2>
      <div class="grid-3">
{cards("guide")}
      </div>
    </div></div>
  </main>
{footer()}
  <script src="assets/js/main.js"></script>
</body>
</html>
"""
    write(SITE / "guides.html", page)


def guides_block(fname):
    links = "\n".join(
        f'          <li><a href="/{slug}" style="text-decoration:underline;text-underline-offset:3px;">{GUIDE_BY_SLUG[slug]["h1"]}</a></li>'
        for slug in CATEGORY_GUIDES[fname])
    return f"""    {GUIDES_START}
    <section class="section" style="padding-top:1rem;padding-bottom:1rem;">
      <div class="container answer-wrap">
        <h2 class="section-title">Prices and buying advice</h2>
        <p class="answer-text">{esc(CATEGORY_SYNONYMS[fname])} Trinity Buildmart offers the best price per sq ft on genuine branded products. Read how pricing works before you compare quotes.</p>
        <ul style="list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:0.6rem 1.5rem;max-width:820px;">
{links}
        </ul>
      </div>
    </section>
    {GUIDES_END}
"""


def build_sitemap():
    urls = ["/", "/about", "/vox-kerala", "/quick-step-laminate", "/decking", "/glass-solutions", "/projects",
            "/contact", "/areas-we-serve", "/guides"] + [f"/{g['slug']}" for g in GUIDES] + [town_path(t) for t in TOWNS]
    body = "\n".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    write(SITE / "sitemap.xml", 
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n')


def update_llms(meta):
    p = SITE / "llms.txt"
    s = read(p)
    s = re.sub(r"- Area served:[^\n]*",
               "- Area served: all Kerala, including Kochi, Ernakulam, Piravom, Vaikom, Ettumanoor, Kottayam, "
               "Changanacherry, Thengana, Karukachal, Thiruvalla and Kumbanad", s, count=1)
    s = s.replace(OLD_OUTSIDE_KOCHI, OUTSIDE_KOCHI_ANSWER)
    s = re.sub(r"\n## Areas served\n.*?(?=\n## |\Z)", "", s, flags=re.S)
    lines = [f"- [Areas We Serve]({BASE}/areas-we-serve): Towns in central Kerala that Trinity Buildmart supplies."]
    lines += [f"- [Building materials in {t['name']}]({town_url(t)}): {meta[t['slug']][1]}" for t in TOWNS]
    block = "\n## Areas served\n\n" + "\n".join(lines) + "\n"
    s = s.replace("\n## Common questions", block + "\n## Common questions", 1)
    s = re.sub(r"\n## Price and buying guides\n.*?(?=\n## |\Z)", "", s, flags=re.S)
    glines = [f"- [{strip_tags(g['h1'])}]({BASE}/{g['slug']}): {g['answer'][0]}" for g in GUIDES]
    s = s.replace("\n## Common questions", "\n## Price and buying guides\n\n" + "\n".join(glines) + "\n" + "\n## Common questions", 1)
    write(p, s)


if __name__ == "__main__":
    meta = {t["slug"]: build_town(t) for t in TOWNS}
    build_hub()
    for g in GUIDES:
        build_guide(g)
    build_guides_hub()
    update_existing()
    build_sitemap()
    update_llms(meta)
    print(f"Built {len(TOWNS)} town pages, {len(GUIDES)} guides, hubs and sitemap ({TODAY}).")
