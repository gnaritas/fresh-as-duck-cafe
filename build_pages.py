#!/usr/bin/env python3
"""build_pages.py — Fresh as Duck Cafe (Yardley PA), template v2, card t_3e2424a5.
Custom identity: "morning light" — warm cream field, duck-egg teal glow behind the
wordmark, sunrise-gold CTAs, deep pond-green ink, duck line mark over a wave band.
No builder runtime, no third-party JS, system font stacks only.

Facts ONLY from card t_3e2424a5 verification (source per claim):
- Cafe, 25 S Main St (Yardley Town Center, former Crepeberry space), Yardley, PA
  19067 — phillyburbs.com 2026-10-23 report; cumberlink.com + Yahoo syndication;
  OSM building match "Yardley Town Center, 25 South Main Street, Yardley, 19067".
- Phone 267-392-5018 — phillyburbs.com "Details" line; re-read on the cafe's own
  Facebook Page (anonymous mobile render 2026-11-28).
- Owners Doug Phillips and Melanie Rivera, first-time operators — phillyburbs,
  cumberlink, whatnow.com interviews.
- Style: scratch kitchen; breakfast + lunch; Hispanic and Mediterranean
  influences; healthy, fresh, seasonally inspired; locally sourced ingredients;
  grab-and-go prepared meals; dine-in and takeout — bucksco.today (Bucks County
  Courier Times summary), hoodline.com, whatnow.com interview, the cafe's own
  Instagram (@freshasduckcafe, 2026-11-18 Yardley Borough feature reel).
- Hours: Sunday + Tuesday–Saturday, 8 a.m.–4 p.m., closed Mondays — bucksco.today
  (Courier Times) and hoodline.com, both October 2026.
- Announced dishes (press + cafe's own Instagram 2026-11-12 menu reveal): Island
  Grilled Cheese (guava paste + queso blanco on sourdough), pomegranate-glazed
  chicken sandwich, chorizo chickpea tostadas, chorizo polenta (optional egg,
  smoky chili pepper sauce), sweet potato hash, whipped ricotta and feta toast,
  avocado toast, sweet potato salad (dried cranberries, pumpkin seeds, mixed
  greens, maple-mustard dressing, choice of protein), mango-pineapple salmon
  tacos, arañitas (fried green plantain fritters), açaí bowls, smoothies,
  overnight oats, chia seed pudding, yogurt parfaits; vegan and gluten-free
  options across the menu. No prices published — none printed on this site.
- Drinks: specialty coffee and tea — espressos, cappuccinos, lattes, matcha —
  phillyburbs.com + bucksco.today.
- Name story: Phillips' toddler cousin said "Ducklas" instead of "Douglas", the
  family nickname "Duck" stuck, and the '90s "Dougie Fresh" connection completed
  the name — whatnow.com interview, October–November 2026.
- Mural: large Yardley tribute mural by local artist Jaileen Nieves, Phillips'
  lifelong friend and former middle/high-school classmate — whatnow.com,
  hoodline.com, bucksco.today.
- Timeline: press introduction October 2026; cafe Instagram menu reveal
  November 12, 2026; first-taste Small Business Saturday preview November 28,
  2026 (cafe's own Instagram post); grand opening targeted mid-to-late November
  2026 — whatnow.com + owners' posts.
- Contact: freshasduckcafe@gmail.com — self-published on the cafe's own Facebook
  Page intro, anonymous read 2026-11-28. Facebook
  https://www.facebook.com/profile.php?id=61594576254085 · Instagram
  https://www.instagram.com/freshasduckcafe/.
- Geo: 40.2410782, -74.8385934 — Nominatim exact-match geocode of the address
  (Yardley Town Center building).
NO invented prices, menu items, or owner claims beyond the sources above.

Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://fresh-as-duck-cafe-demo.up.railway.app"

SITE = "Fresh as Duck Cafe"
CITY = "Yardley, Pennsylvania"
EMAIL = "freshasduckcafe@gmail.com"
PHONE_DISPLAY = "(267) 392-5018"
PHONE_TEL = "+126****5018"
FB = "https://www.facebook.com/profile.php?id=61594576254085"
IG = "https://www.instagram.com/freshasduckcafe/"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 40.2410782, -74.8385934
ADDR1 = "25 S Main St"
ADDR_FULL = "25 S Main St, Yardley, PA 19067"
MAPQ = "https://www.google.com/maps?q=25+S+Main+St,+Yardley,+PA+19067&output=embed"

def esc(s):
    return html.escape(str(s), quote=True)

# ---------------- duck mark (shared geometry with make_og.py) ----------------
# One-stroke duck silhouette facing right: nape from the head circle around the
# back to the tail, along the waterline belly, up the breast to touch the head
# again under the beak. Both ends land on/touch the head circle so the figure is
# connected. Catmull-Rom smoothing keeps it one clean curve.
def duck_points():
    return [
        (30.5, 14.8), (27.0, 18.0), (21.0, 20.5), (14.0, 22.8), (8.0, 25.4),
        (4.2, 28.2), (4.6, 31.0), (10.0, 33.2), (17.5, 34.2), (24.5, 33.2),
        (30.5, 30.8), (35.0, 27.0), (37.4, 22.8), (37.0, 18.6), (35.8, 16.0),
    ]

def smooth_path(pts):
    """Catmull-Rom -> cubic Bezier SVG path data (open polyline)."""
    p = [(float(x), float(y)) for x, y in pts]
    d = [f"M{p[0][0]:.2f} {p[0][1]:.2f}"]
    for i in range(len(p) - 1):
        p0 = p[i - 1] if i > 0 else p[i]
        p1, p2 = p[i], p[i + 1]
        p3 = p[i + 2] if i + 2 < len(p) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0)
        d.append(f"C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}")
    return "".join(d)

DUCK_MARK = (
    '<svg class="mark" viewBox="0 0 48 44" width="30" height="27" aria-hidden="true" focusable="false">'
    '<circle cx="33.5" cy="10" r="5.4" fill="none" stroke="currentColor" stroke-width="2.2"/>'
    '<path d="M38.6 8.2 L46 10.6 L38.9 13.2 Z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>'
    f'<path d="{smooth_path(duck_points())}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
    '<path d="M11.8 28.2 C 18 26.2, 26.4 26.2, 32.6 28.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".65"/>'
    '<path d="M1.5 37.4 q5.5 -3.6 11 0 t11 0 t11 0 t11 0" fill="none" stroke="currentColor" stroke-width="1.6" opacity=".5" stroke-linecap="round"/></svg>')

# wave band: horizon line with sun dot and gentle duck-egg ripples
WAVE_BAND = (
    '<svg class="waves" viewBox="0 0 1200 44" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<circle cx="600" cy="10" r="6.5" fill="#d88a1f" opacity=".85"/>'
    '<path d="M0 24 q75 -9 150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0" fill="none" stroke="#2f7d6c" stroke-width="2.2" opacity=".8"/>'
    '<path d="M0 34 q75 -7 150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0" fill="none" stroke="#7fb4a8" stroke-width="1.8" opacity=".65"/></svg>')

# ---------------- head / chrome ----------------
def head(title, path, desc, ld_blocks=None):
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                 for b in (ld_blocks or []))
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/">{DUCK_MARK}<span class="brandname">Fresh as Duck Cafe</span></a>
    <nav class="nav" aria-label="Site">
      <a href="/">Home</a>
      <a href="/opening-soon">Opening Soon</a>
      <a href="/menu">Menu</a>
      <a href="/story">Our Story</a>
      <a class="cta-mini" href="/contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="footline">
  <div class="wrap">
    <p class="fl-name">Fresh as Duck Cafe — scratch-made breakfast &amp; lunch in Yardley, Pennsylvania</p>
    <p class="fl-nap">{esc(ADDR1)}, Yardley, PA 19067 ·
      <a href="tel:{PHONE_TEL}">{esc(PHONE_DISPLAY)}</a> ·
      <a href="mailto:{EMAIL}">{esc(EMAIL)}</a> ·
      <a href="{FB}" rel="noopener">Facebook</a> ·
      <a href="{IG}" rel="noopener">Instagram</a></p>
    <p class="fl-copy">© 2026 Fresh as Duck Cafe</p>
  </div>
</footer>
</body>
</html>
'''

def crumbs_ld(path, items):
    el = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
          for i, (n, u) in enumerate(items)]
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread", "itemListElement": el}

def ld_restaurant():
    return {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": ORIGIN + "/#restaurant",
        "name": SITE, "url": ORIGIN + "/", "image": OG_URL,
        "description": "Scratch-made breakfast and lunch with Hispanic and Mediterranean influences at 25 S Main St in Yardley, Pennsylvania, opening late November 2026.",
        "telephone": "+1-267-392-5018",
        "cuisineType": ["Breakfast", "Mediterranean", "Hispanic"],
        "servesCuisine": ["Breakfast", "Mediterranean", "Hispanic"],
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Yardley",
                    "addressRegion": "PA", "postalCode": "19067", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": "08:00", "closes": "16:00"}
            for d in ["Sunday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]],
        "sameAs": [FB, IG],
    }

def ld_website():
    return {"@context": "https://schema.org", "@type": "FoodEstablishment", "@id": ORIGIN + "/#website",
            "name": SITE, "url": ORIGIN + "/", "publisher": {"@id": ORIGIN + "/#restaurant"}}

def ld_webpage(name, path, desc, about=True, crumb=False):
    node = {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + path + "#webpage",
            "url": ORIGIN + path, "name": name, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": ORIGIN + "/#website"}}
    if about:
        node["about"] = {"@id": ORIGIN + "/#restaurant"}
    if crumb:
        node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

def ld_service(name, path, stype, desc, area):
    return {"@context": "https://schema.org", "@type": "Service", "@id": ORIGIN + path + "#service",
            "name": name, "serviceType": stype, "description": desc,
            "areaServed": {"@type": "City", "name": area},
            "provider": {"@id": ORIGIN + "/#restaurant"}, "url": ORIGIN + path}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def MAPBLOCK(id_, h=380):
    return (f'<div class="map"><iframe id="{id_}" title="Map showing {esc(SITE)} at {esc(ADDR_FULL)}"'
            f' src="{MAPQ}" height="{h}" style="border:0" referrerpolicy="no-referrer-when-downgrade"'
            ' allow="accelerometer; clipboard-write; encrypted-media; geography; map_id"></iframe></div>')

def crumb_nav(items):
    parts = [f'<a href="{esc(u)}">{esc(n)}</a>' for n, u in items[:-1]]
    parts.append(f'<span aria-current="page">{esc(items[-1][0])}</span>')
    sep = ' <span class="cs">/</span> '
    return '<p class="crumbs">' + sep.join(parts) + "</p>"

# ==================================================================
# index.html
# ==================================================================
FAQ_ITEMS = [
    ("When does Fresh as Duck Cafe open?",
     "The cafe is targeting a grand opening in mid-to-late November 2026 at 25 S Main St in Yardley, as reported by the Bucks County Courier Times and Whatnow Philadelphia. Its first taste preview for Small Business Saturday was announced for November 28, 2026 on the cafe's own Instagram. The cafe's Facebook and Instagram pages carry opening news first."),
    ("What are the planned hours?",
     "Sunday and Tuesday through Saturday, 8 a.m. to 4 p.m., closed Mondays — as reported by the Bucks County Courier Times and Hoodline in October 2026, for dine-in and takeout. If anything shifts at opening, the cafe's own social pages will say so first."),
    ("What kind of food does the cafe serve?",
     "Scratch-made breakfast and lunch with Hispanic and Mediterranean influences, built on seasonal, locally sourced ingredients — the owners describe it as \"healthy, fresh and seasonally inspired.\" Announced dishes include the Island Grilled Cheese (guava paste and queso blanco on sourdough), a pomegranate-glazed chicken sandwich, chorizo chickpea tostadas and sweet potato salad. See the menu page for everything announced so far."),
    ("Is there vegan or gluten-free food?",
     "Yes — the cafe plans vegan and gluten-free options across its menu, as reported by the Bucks County Courier Times."),
    ("Why the name Fresh as Duck?",
     "Owner Doug Phillips explains it this way (via Whatnow Philadelphia): his toddler cousin couldn't say \"Douglas\" and said \"Ducklas,\" so the family nickname \"Duck\" stuck — and a '90s Dougie Fresh nod finished the name."),
    ("Is there a mural?",
     "Yes. A large Yardley tribute mural by local artist Jaileen Nieves — Doug Phillips' lifelong friend and former school classmate — is the centerpiece of the dining room, described in the cafe's press coverage as a thank-you to the community."),
]

def page_index():
    path = "/"
    ld = [ld_restaurant(), ld_website(),
          ld_webpage("Scratch-Made Breakfast & Lunch — Fresh as Duck Cafe, Yardley PA", "/",
                     "Fresh as Duck Cafe is a scratch-made breakfast and lunch spot with Hispanic and Mediterranean influences at 25 S Main St in Yardley, Pennsylvania, opening late November 2026.", about=False, crumb=True),
          crumbs_ld("/", [("Home", "/")]),
          ld_faq(FAQ_ITEMS)]
    faq_html = "".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ_ITEMS)
    body = f'''<section class="hero">
  <div class="wrap">
    <p class="kicker">Opening soon · Yardley, Pennsylvania</p>
    <h1 class="wordmark">Fresh as Duck Cafe</h1>
    <p class="tagline">Scratch-made breakfast and lunch with Hispanic and Mediterranean flair, at the heart of Yardley.</p>
    <p class="lede">Inside Yardley Town Center — the former Crepeberry space at 25 S Main
      Street — owners Doug Phillips and Melanie Rivera are opening a modern cafe where
      everything is made in-house, from the hash to the hummus to the guava grilled
      cheese.</p>
    <p class="actions">
      <a class="btn" href="/menu">See the announced menu</a>
      <a class="btn ghost" href="/contact">Email the cafe</a>
    </p>
  </div>
  {WAVE_BAND}
</section>

<section class="band-strip">
  <div class="wrap facts4">
    <div class="f4"><span class="fl-label">Opening</span><span>Late November 2026</span></div>
    <div class="f4"><span class="fl-label">Address</span><span>{esc(ADDR1)}, Yardley</span></div>
    <div class="f4"><span class="fl-label">Planned hours</span><span>Sun &amp; Tue–Sat, 8–4</span></div>
    <div class="f4"><span class="fl-label">Style</span><span>Scratch kitchen · grab-and-go</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap two">
    <div>
      <p class="kicker">The kitchen comes first</p>
      <h2>\"We're making everything in-house\"</h2>
      <p>The cafe grew out of a meal-prep routine Doug Phillips and Melanie Rivera kept
         for themselves — it went from two people cooking to fifteen, and then to this
         storefront. Their stated goal, in their own words to Whatnow Philadelphia:
         \"really healthy, fresh and seasonally inspired options,\" made from locally
         sourced ingredients, with a face behind the food.</p>
      <p class="actions"><a class="btn" href="/story">Read the full story &rarr;</a></p>
    </div>
    <div>
      <p class="kicker">A thank-you to the town</p>
      <h2>A Yardley mural is the centerpiece</h2>
      <p>A large tribute mural of Yardley, painted by local artist Jaileen Nieves —
         Doug's lifelong friend and former middle- and high-school classmate — anchors
         the dining room. The couple calls the mural a thank-you to the neighborhood
         for welcoming them.</p>
      <p class="actions"><a class="btn ghost" href="/opening-soon">Opening timeline &rarr;</a></p>
    </div>
  </div>
</section>

<section class="section" id="visit">
  <div class="wrap">
    <p class="kicker">Find the cafe</p>
    <h2>25 South Main Street, Yardley</h2>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)} — inside Yardley Town Center</dd></div>
      <div><dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">{esc(PHONE_DISPLAY)}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
      <div><dt>Hours</dt><dd>Sunday and Tuesday–Saturday, 8 a.m.–4 p.m. · closed Mondays
        (planned, per October 2026 press)</dd></div>
      <div><dt>Service</dt><dd>Dine-in and takeout</dd></div>
      <div><dt>Social</dt><dd><a href="{FB}" rel="noopener">Facebook</a> ·
        <a href="{IG}" rel="noopener">Instagram</a></dd></div>
    </dl>
    {MAPBLOCK("map-home")}
    <p class="actions"><a class="btn" href="/contact">Send the cafe a message</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Common questions</p>
    <h2>Frequently asked</h2>
    <div class="faq">{faq_html}</div>
  </div>
</section>
'''
    return head("Scratch-Made Breakfast & Lunch — Fresh as Duck Cafe, Yardley PA", "/",
                "Fresh as Duck Cafe — scratch-made breakfast and lunch with Hispanic and Mediterranean influences at 25 S Main St, Yardley, PA 19067. Planned hours Sun & Tue–Sat 8–4. Opening late November 2026.",
                ld) + body + FOOTER

# ==================================================================
# opening-soon.html
# ==================================================================
def page_opening():
    path = "/opening-soon"
    title = "Opening Soon in Yardley — Fresh as Duck Cafe"
    desc = ("Fresh as Duck Cafe is opening late November 2026 at 25 S Main St, Yardley, PA 19067. "
            "Timeline: press introduction October 2026, menu reveal on Instagram November 12, first-taste preview November 28, grand opening late November.")
    ld = [ld_webpage("Opening Soon in Yardley — Fresh as Duck Cafe", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Opening Soon", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Opening · late November 2026</p>
    <h1>Coming to Main Street, Yardley</h1>
    <p class="lede">A new scratch kitchen is taking over the former Crepeberry space in
      Yardley Town Center — press announced it in October, the cafe itself has been
      posting menu photos since.</p>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Opening Soon", path)])}
    <h2 class="sr-only">Opening timeline</h2>
    <ol class="timeline">
      <li><span class="tl-date">October 2026</span>
        <p class="tl-body">The Bucks County Courier Times introduces Fresh as Duck Cafe
        — scratch-made breakfast and lunch with Hispanic and Mediterranean influences,
        targeting a mid-to-late-November opening at {esc(ADDR_FULL)}.</p></li>
      <li><span class="tl-date">November 12, 2026</span>
        <p class="tl-body\">The cafe's own Instagram account (@freshasduckcafe) posts its
        first menu look, leading with the Island Grilled Cheese — guava paste and queso
        blanco on sourdough.</p></li>
      <li><span class="tl-date">November 18, 2026</span>
        <p class="tl-body">Yardley Borough welcome reels name Fresh as Duck Cafe a
        \"bright, modern daytime\" spot: scratch breakfast and lunch, açaí bowls,
        smoothies, specialty coffee and grab-and-go.</p></li>
      <li><span class="tl-date">November 28, 2026</span>
        <p class="tl-body">First taste: a Small Business Saturday preview — samples,
        meet-the-team, while supplies last — announced on the cafe's Instagram.</p></li>
      <li><span class="tl-date">Grand opening · late November 2026</span>
        <p class="tl-body">Targeted opening window per the owners' press interviews.
        Exact-day news goes to the cafe's Facebook and Instagram pages first.</p></li>
    </ol>
    <p class="note">Planned hours from the October 2026 press: Sunday and
      Tuesday–Saturday, 8 a.m.–4 p.m., closed Mondays, dine-in and takeout. This site
      only prints what the cafe and its coverage have published.</p>
    {MAPBLOCK("map-open")}
    <p class="actions">
      <a class="btn" href="/contact">Email the cafe</a>
      <a class="btn ghost" href="{IG}" rel="noopener">Follow on Instagram</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# menu.html (hub)
# ==================================================================
def page_menu():
    path = "/menu"
    title = "The Menu — Fresh as Duck Cafe, Yardley PA"
    desc = ("Announced menu at Fresh as Duck Cafe, Yardley PA: the Island Grilled Cheese, pomegranate-glazed chicken sandwich, chorizo chickpea tostadas, sweet potato hash, açaí bowls, specialty coffee and more. Seasonal; prices in-house.")
    ld = [ld_webpage("The Menu — Fresh as Duck Cafe", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">The menu</p>
    <h1>What's been announced so far</h1>
    <p class="lede">Seasonal means the board moves. These are the dishes the owners and
      the cafe's own Instagram have put out to the public so far — the rest shows up
      when the doors open.</p>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", path)])}
    <h2>Plates — scratch-made breakfast &amp; lunch</h2>
    <ul class="dishlist">
      <li><b>Island Grilled Cheese</b> — guava paste and queso blanco layered on sourdough. The cafe's opening signature.</li>
      <li><b>Pomegranate-Glazed Chicken Sandwich</b></li>
      <li><b>Chorizo Chickpea Tostadas</b></li>
      <li><b>Chorizo Polenta</b> — crispy chorizo over creamy polenta, optional egg, smoky chili-pepper sauce</li>
      <li><b>Sweet Potato Hash</b></li>
      <li><b>Whipped Ricotta &amp; Feta Toast</b></li>
      <li><b>Avocado Toast</b> — the cafe's own version: blistered grape tomatoes, feta, balsamic</li>
      <li><b>Mango-Pineapple Salmon Tacos</b> — corn tortillas, cilantro, avocado, lime</li>
      <li><b>Arañitas</b> — crispy shredded green-plantain fritters with garlic and cilantro</li>
      <li><b>Roasted Garlic Hummus</b> — with pita and crudités for the table</li>
    </ul>
    <h2>Salads &amp; lighter fare</h2>
    <ul class="dishlist">
      <li><b>Sweet Potato Salad</b> — dried cranberries, pumpkin seeds, mixed greens and arugula, maple-mustard dressing, your choice of protein</li>
      <li><b>Açaí Bowls</b> — topped like the cafe's own: strawberries, blueberries, pineapple, coconut, oat crunch</li>
      <li><b>Smoothies · Overnight Oats · Chia Pudding · Yogurt Parfaits</b></li>
      <li><b>Soups</b>, sandwiches and salads exclusive to the cafe</li>
    </ul>
    <h2>Coffee, tea &amp; grab-and-go</h2>
    <ul class="dishlist">
      <li><b>Specialty coffee</b> — espressos, cappuccinos, lattes</li>
      <li><b>Tea and matcha</b></li>
      <li><b>Grab-and-go cases</b> — prepared meals made in-house, for lunch on the move</li>
    </ul>
    <p class="note">Vegan and gluten-free options run across the menu, per the Bucks
      County Courier Times. No prices have been published yet — what you'll pay shows
      up in-house with the full board. The cafe's Facebook and Instagram pages announce
      menu changes first.</p>
    <div class="tiles">
      <a class="tile" href="/scratch-breakfast-lunch-yardley">
        <span class="fl-label">Dine-in</span>
        <h3>Scratch breakfast &amp; lunch in Yardley</h3>
        <p>Plated breakfast and lunch at 25 S Main St — hours, address, and how to reach the kitchen.</p>
      </a>
      <a class="tile" href="/specialty-coffee-grab-and-go-yardley">
        <span class="fl-label">To go</span>
        <h3>Specialty coffee &amp; grab-and-go in Yardley</h3>
        <p>Espressos, matcha and in-house prepared meals — the fast lane on Main Street.</p>
      </a>
    </div>
    <p class="actions"><a class="btn" href="/contact">Ask the cafe anything</a></p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 1 — scratch-breakfast-lunch-yardley.html
# ==================================================================
def page_d1():
    path = "/scratch-breakfast-lunch-yardley"
    title = "Scratch Breakfast & Lunch — Yardley, PA — Fresh as Duck Cafe"
    desc = ("Scratch-made breakfast and lunch with Hispanic and Mediterranean influences at 25 S Main St, Yardley, PA 19067. Planned hours Sun & Tue–Sat 8 a.m.–4 p.m., dine-in and takeout.")
    ld = [ld_service("Scratch-made breakfast and lunch in Yardley, Pennsylvania", path,
                     "Scratch-Made Breakfast & Lunch", "Made-from-scratch breakfast and lunch plates with Hispanic and Mediterranean influences at Fresh as Duck Cafe, 25 S Main St, Yardley, PA.", "Yardley"),
          ld_webpage("Scratch Breakfast & Lunch — Yardley, PA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", "/menu"), ("Scratch Breakfast & Lunch", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Breakfast &amp; lunch · Yardley</p>
    <h1>Plated the scratch way</h1>
    <p class="lede">Hash, tostadas, polenta, grilled cheese worth crossing Bucks County
      for — breakfast and lunch made from scratch, seasoned with Hispanic and
      Mediterranean influences.</p>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", "/menu"), ("Scratch Breakfast & Lunch", path)])}
    <h2>Where and when</h2>
    <p>The kitchen sits at {esc(ADDR_FULL)} inside Yardley Town Center. The planned
      serving window, per October 2026 press coverage: Sunday and Tuesday through
      Saturday, 8 a.m. to 4 p.m., closed Mondays — dine-in and takeout. The grand
      opening is targeted for late November 2026; the cafe's own social pages carry any
      date or hour changes first.</p>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Hours</dt><dd>Sun &amp; Tue–Sat, 8 a.m.–4 p.m. · closed Mondays (planned)</dd></div>
      <div><dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">{esc(PHONE_DISPLAY)}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
    </dl>
    <p class="actions">
      <a class="btn" href="/contact">Email before you come</a>
      <a class="btn ghost" href="/menu">See the full announced menu &rarr;</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 2 — specialty-coffee-grab-and-go-yardley.html
# ==================================================================
def page_d2():
    path = "/specialty-coffee-grab-and-go-yardley"
    title = "Specialty Coffee & Grab-and-Go — Yardley, PA — Fresh as Duck Cafe"
    desc = ("Specialty coffee — espressos, cappuccinos, lattes, matcha — plus in-house grab-and-go meals at Fresh as Duck Cafe, 25 S Main St, Yardley, PA 19067.")
    ld = [ld_service("Specialty coffee and grab-and-go meals in Yardley, Pennsylvania", path,
                     "Specialty Coffee & Grab-and-Go", "Espressos, cappuccinos, lattes, tea and matcha, plus grab-and-go prepared meals made in-house at Fresh as Duck Cafe, 25 S Main St, Yardley, PA.", "Yardley"),
          ld_webpage("Specialty Coffee & Grab-and-Go — Yardley, PA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", "/menu"), ("Coffee & Grab-and-Go", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">The fast lane · Yardley</p>
    <h1>Coffee poured, lunch packed</h1>
    <p class="lede">Espressos and matcha on the counter, grab-and-go meals made the
      same morning — the two routes through Fresh as Duck Cafe when you're moving.</p>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", "/menu"), ("Coffee & Grab-and-Go", path)])}
    <h2>Why grab-and-go here is different</h2>
    <p>Doug Phillips put the reasoning plainly to Whatnow Philadelphia: with bought
      meal prep, \"you don't know when they made the meal, who made the meal or if it
      was mass-produced.\" At Fresh as Duck, everything in the case is made in-house —
      the cafe's way of putting a face behind the food.</p>
    {MAPBLOCK("map-coffee")}
    <p class="actions">
      <a class="btn" href="/contact">Send the cafe a message</a>
      <a class="btn ghost" href="{FB}" rel="noopener">See what's coming</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# story.html
# ==================================================================
def page_story():
    path = "/story"
    title = "Our Story — Fresh as Duck Cafe, Yardley PA"
    desc = ("How Fresh as Duck Cafe started: a meal-prep routine by owners Doug Phillips and Melanie Rivera that grew to fifteen people and a Yardley storefront, with a mural by Jaileen Nieves.")
    ld = [ld_webpage("Our Story — Fresh as Duck Cafe", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Our Story", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Our story</p>
    <h1>It started as meal prep for two</h1>
    <p class="lede\">Doug Phillips and Melanie Rivera — first-time restaurant operators —
      went from cooking for themselves, to their trainer, to fifteen people, to a
      storefront on Main Street.</p>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Our Story", path)])}
    <h2>From two to fifteen to a cafe</h2>
    <p>\"It was just Melanie and me meal prepping for us. Then we got our personal
      trainer involved, and it grew from there, from two to three to five to 15
      people,\" Doug told Whatnow Philadelphia. \"We needed a bigger space because we
      were just cooking out of our home.\" The search for that space landed at 25 S
      Main Street in Yardley Town Center.</p>
    <h2>Why \"Fresh as Duck\"</h2>
    <p>The name is family. Doug's baby cousin, who passed away a few years ago,
      couldn't say \"Douglas\" as a toddler — she said \"Ducklas.\" The family started
      calling him Duck, and the nickname stuck for life. Add a nod to '90s rapper
      Dougie Fresh, and the menu's promise is baked into the sign: food as fresh as
      the name says.</p>
    <h2>A mural as a thank-you</h2>
    <p>The dining room's centerpiece is a large Yardley tribute mural painted by
      Jaileen Nieves — Doug's lifelong friend and former middle- and high-school
      classmate. The couple describes it as a thank-you for the welcome they've
      received. \"The town of Yardley has been amazing to us, so we want to reward
      them with good food and a good atmosphere,\" Doug said.</p>
    <p class="actions">
      <a class="btn" href="/menu">See the announced menu</a>
      <a class="btn ghost" href="/contact">Say hello</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# contact.html
# ==================================================================
def page_contact():
    path = "/contact"
    title = "Contact — Fresh as Duck Cafe, Yardley PA"
    desc = ("Contact Fresh as Duck Cafe, a scratch-made breakfast and lunch cafe at 25 S Main St, Yardley, PA 19067 — phone (267) 392-5018, email freshasduckcafe@gmail.com, or use the form.")
    ld = [ld_webpage("Contact — Fresh as Duck Cafe", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Contact", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Contact</p>
    <h1>Reach the cafe</h1>
    <p class="lede">Phone, email, or the form below — all three reach the cafe. Opening
      and menu news posts to Facebook and Instagram first.</p>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Contact", path)])}
    <div class="contact-grid">
      <div>
        <dl class="facts">
          <div><dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">{esc(PHONE_DISPLAY)}</a></dd></div>
          <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
          <div><dt>Social</dt><dd><a href="{FB}" rel="noopener">Facebook</a> · <a href="{IG}" rel="noopener">Instagram</a></dd></div>
          <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
          <div><dt>Hours</dt><dd>Sun &amp; Tue–Sat, 8 a.m.–4 p.m. · closed Mondays (planned)</dd></div>
        </dl>
        {MAPBLOCK("map-contact", h=300)}
      </div>
      <form class="cform" method="post" action="/contact">
        <p class="form-title">Send the cafe a message</p>
        <label>Your name<input type="text" name="name" required maxlength="120" autocomplete="name"></label>
        <label>Phone (optional)<input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
        <label>Email<input type="email" name="email" required maxlength="160" autocomplete="email"></label>
        <label>Message<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
        <p><button class="btn" type="submit">Send message</button></p>
        <p class="fine">The form delivers straight to {esc(EMAIL)}.</p>
      </form>
    </div>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# privacy.html
# ==================================================================
def page_privacy():
    path = "/privacy"
    title = "Privacy — Fresh as Duck Cafe, Yardley PA"
    desc = ("Privacy notice for the Fresh as Duck Cafe website: the contact form sends your name, email, optional phone and message to the cafe. No trackers, no analytics scripts, no cookies.")
    ld = [ld_webpage("Privacy — Fresh as Duck Cafe", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Privacy", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Privacy</p>
    <h1>How this site handles your information</h1>
  </div>
  {WAVE_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Privacy", path)])}
    <h2>The contact form</h2>
    <p>If you use the contact form, the name, phone, email address and message you
      type are delivered to {esc(SITE)} at {esc(EMAIL)} so the cafe can answer
      you. The message is not sold, shared, or used for advertising.</p>
    <h2>No trackers</h2>
    <p>This site carries no analytics scripts, no advertising cookies, and no
      third-party trackers. Pages are plain HTML and one local stylesheet. The map
      embed on the visit pages is Google's own map viewer, which has its own privacy
      policy.</p>
    <h2>Questions</h2>
    <p>Questions about this site can go to <a href="mailto:{EMAIL}">{esc(EMAIL)}</a>.</p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# thanks.html / 404.html (utility, noindex)
# ==================================================================
def page_thanks():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Sent</p>
    <h1>Your message is on its way</h1>
    <p class="lede">The cafe has your note. If it is time-sensitive, calling
      {esc(PHONE_DISPLAY)} or messaging the Facebook page is the fastest route.</p>
    <p class="actions"><a class="btn" href="/">Back to the front page</a></p>
  </div>
  {WAVE_BAND}
</section>'''
    return head("Message sent — thank you — Fresh as Duck Cafe", "/thanks",
                "Your message to Fresh as Duck Cafe has been delivered to the cafe.") + body + FOOTER

def page_404():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>This page floated off the wave</h1>
    <p class="lede">The page you asked for is not here. The front page, the menu,
      the opening timeline, and the contact page all still are.</p>
    <p class="actions">
      <a class="btn" href="/">Front page</a>
      <a class="btn ghost" href="/contact">Contact</a>
    </p>
  </div>
  {WAVE_BAND}
</section>'''
    return head("Page not found — Fresh as Duck Cafe, Yardley", "/404",
                "The page you requested could not be found on the Fresh as Duck Cafe site.") + body + FOOTER

# ==================================================================
# style.css
# ==================================================================
CSS = """
:root{
  --paper:#f7f2e7; --card:#fffdf7; --card2:#f0eee2;
  --ink:#1f3a31; --dim:#4f685d; --faint:#79897f;
  --teal:#2f7d6c; --teal2:#256a5b; --egg:#a9d4c5;
  --gold:#d88a1f; --gold2:#f0b35a;
  --line:rgba(47,125,108,.28); --hair:rgba(31,58,49,.14);
  --serif:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,'Times New Roman',serif;
  --sans:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
  --mono:ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.65}
body::before{content:"";position:fixed;inset:0;z-index:-1;
  background:radial-gradient(1100px 480px at 50% -140px,rgba(240,179,90,.20),transparent 70%),
             radial-gradient(900px 420px at 50% 120%,rgba(169,212,197,.22),transparent 70%)}
a{color:var(--teal2);text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:var(--gold)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px;width:100%}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;z-index:9;background:var(--gold2);color:#17100d;padding:10px 16px;border-radius:8px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

header.site{border-bottom:1px solid var(--hair);background:rgba(247,242,231,.94)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 22px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none}
.brand .mark{display:block;color:var(--teal)}
.brandname{font-family:var(--serif);font-size:1.28rem;font-weight:700;letter-spacing:.01em}
nav.nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
nav.nav a{font-family:var(--mono);font-size:.78rem;letter-spacing:.09em;text-transform:uppercase;color:var(--dim);text-decoration:none;padding:8px 11px;border-radius:999px}
nav.nav a:hover{color:var(--ink);background:rgba(47,125,108,.10)}
nav.nav a.cta-mini{border:1px solid var(--line);color:var(--teal2)}

.hero{position:relative;padding:92px 0 0;overflow:hidden;text-align:center}
.hero::after{content:"";position:absolute;left:50%;bottom:-40px;transform:translateX(-50%);width:120%;height:340px;z-index:0;pointer-events:none;
  background:radial-gradient(closest-side,rgba(169,212,197,.55),rgba(240,179,90,.18) 55%,transparent 80%)}
.hero .wrap{position:relative;z-index:1;padding-bottom:58px}
.hero.tight{padding-top:64px}
.kicker{font-family:var(--mono);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--teal2);margin:0 0 18px}
h1{font-family:var(--serif);font-weight:700;font-size:clamp(2.35rem,7vw,4.3rem);line-height:1.06;letter-spacing:.005em;margin:0 0 18px}
.wordmark{color:var(--ink);text-shadow:0 0 46px rgba(169,212,197,.8)}
.tagline{font-family:var(--serif);font-size:clamp(1.15rem,2.6vw,1.5rem);color:var(--teal2);margin:0 auto 20px;max-width:34ch}
.lede{max-width:58ch;margin:0 auto 28px;color:var(--dim);font-size:1.06rem}
.actions{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin:24px 0 0}
.hero .actions{margin-bottom:8px}
.btn{display:inline-block;background:linear-gradient(180deg,var(--gold2),var(--gold));color:#221305;font-weight:700;font-size:.98rem;padding:14px 24px;border:0;border-radius:999px;text-decoration:none;box-shadow:0 8px 26px rgba(216,138,31,.28)}
.btn:hover{color:#221305;filter:brightness(1.06)}
.btn.ghost{background:none;color:var(--ink);border:1px solid var(--line);box-shadow:none}
.btn.ghost:hover{color:var(--teal2)}
.waves{display:block;width:100%;height:44px}

.band-strip{border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);background:linear-gradient(180deg,rgba(169,212,197,.18),rgba(169,212,197,.06))}
.facts4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:26px 22px}
.f4{display:flex;flex-direction:column;gap:5px;text-align:center}
.fl-label{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal2)}
.f4 span:last-child{font-family:var(--serif);font-size:1.02rem}

.section{padding:72px 0 8px}
h2{font-family:var(--serif);font-size:clamp(1.6rem,4vw,2.3rem);line-height:1.15;margin:0 0 20px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:46px}
.two .actions{justify-content:flex-start}
.two p:last-child{margin-bottom:0}
.note{color:var(--faint);font-size:.95rem;max-width:58ch}
.prose p{max-width:68ch}

.facts{margin:8px 0 30px;border:1px solid var(--hair);border-radius:14px;background:var(--card);padding:6px 22px}
.facts>div{display:grid;grid-template-columns:130px 1fr;gap:14px;padding:13px 0;border-bottom:1px solid var(--hair)}
.facts>div:last-child{border-bottom:0}
.facts dt{font-family:var(--mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--teal2);padding-top:4px}
.facts dd{margin:0;word-break:break-word}

.dishlist{list-style:none;margin:8px 0 26px;padding:0;max-width:70ch}
.dishlist li{padding:12px 0 12px 26px;border-bottom:1px solid var(--hair);position:relative}
.dishlist li:last-child{border-bottom:0}
.dishlist li::before{content:"";position:absolute;left:4px;top:19px;width:9px;height:9px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--teal);opacity:.8}
.dishlist b{color:var(--ink)}

.map{margin:8px 0 30px;border-radius:16px;overflow:hidden;border:1px solid var(--hair)}
.map iframe{display:block;width:100%;height:380px;border:0}

.timeline{list-style:none;margin:0 0 26px;padding:0;position:relative}
.timeline::before{content:"";position:absolute;left:9px;top:8px;bottom:8px;width:2px;background:linear-gradient(180deg,var(--gold),var(--teal))}
.timeline li{position:relative;padding:0 0 26px 36px}
.tl-date{display:block;font-family:var(--mono);font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--teal2);margin-bottom:4px}
.tl-body{margin:0;max-width:62ch}
.timeline li::before{content:"";position:absolute;left:2px;top:8px;width:16px;height:16px;border-radius:50%;background:var(--paper);border:3px solid var(--gold);box-shadow:0 0 14px rgba(216,138,31,.35)}

.tiles{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:8px 0 28px}
.tile{display:block;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:24px}
.tile:hover{border-color:var(--line)}
.tile h3{margin:8px 0 8px;font-family:var(--serif);font-size:1.35rem;line-height:1.2}
.tile p{margin:0;color:var(--dim)}
.tile .fl-label{color:var(--teal2)}

.faq details{border-bottom:1px solid var(--hair);padding:4px 0}
.faq summary{cursor:pointer;font-weight:650;padding:14px 0;list-style:none;display:flex;gap:12px;align-items:baseline}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"\\2795";color:var(--teal);font-size:.9rem;flex:0 0 auto}
.faq details[open] summary::before{content:"\\2796"}
.faq details p{margin:0 0 16px;color:var(--dim);max-width:66ch}

.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.cform{background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:26px}
.form-title{font-family:var(--serif);font-size:1.25rem;margin:0 0 16px}
.cform label{display:block;font-family:var(--mono);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);margin:0 0 14px}
.cform input,.cform textarea{display:block;width:100%;margin-top:7px;background:#fff;color:var(--ink);border:1px solid var(--hair);border-radius:10px;padding:12px 14px;font-family:var(--sans);font-size:16px;letter-spacing:0;text-transform:none}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--gold);border-color:transparent}
.cform button{width:auto}
.fine{font-size:.85rem;color:var(--faint);margin:12px 0 0}
.crumbs{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);margin:0 0 22px}
.crumbs .cs{color:var(--teal)}

footer.footline{border-top:1px solid var(--hair);margin-top:78px;padding:40px 22px 60px;text-align:center}
footer.footline p{margin:0 0 10px}
.fl-name{font-family:var(--serif);font-size:1.05rem}
.fl-nap{color:var(--dim);word-break:break-word}
.fl-copy{font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--faint);margin-bottom:0}

@media (max-width:820px){
  .two,.tiles,.contact-grid{grid-template-columns:1fr}
  .two{gap:34px}
  .facts4{grid-template-columns:1fr 1fr;gap:16px}
  .hero{padding-top:64px}
  .hero .wrap{padding-bottom:44px}
  .section{padding-top:52px}
  .map iframe{height:300px}
  .bar{padding:14px 18px;justify-content:center}
  nav.nav{justify-content:center;width:100%}
  .facts>div{grid-template-columns:110px 1fr}
  .facts4,.section .wrap,footer.footline .wrap{padding-left:18px;padding-right:18px}
}
@media (max-width:420px){
  .facts4{grid-template-columns:1fr}
  body{font-size:16px}
  .facts>div{grid-template-columns:1fr;gap:4px}
}
"""

# ==================================================================
def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_index(),
        "opening-soon.html": page_opening(),
        "menu.html": page_menu(),
        "scratch-breakfast-lunch-yardley.html": page_d1(),
        "specialty-coffee-grab-and-go-yardley.html": page_d2(),
        "story.html": page_story(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "thanks.html": page_thanks(),
        "404.html": page_404(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as fh:
            fh.write(doc)
        print("wrote", name, len(doc.encode("utf-8")), "bytes")

    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(CSS)
    print("wrote style.css", len(CSS.encode("utf-8")), "bytes")

    core = ["/", "/opening-soon", "/menu", "/scratch-breakfast-lunch-yardley",
            "/specialty-coffee-grab-and-go-yardley", "/story", "/contact", "/privacy"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in core:
        sm.append(f"<url><loc>{ORIGIN}{u}</loc><lastmod>2026-11-28</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml", len(core), "urls")

    robots = ("User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\n"
              f"Sitemap: {ORIGIN}/sitemap.xml\n")
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)
    print("wrote robots.txt")

if __name__ == "__main__":
    main()
