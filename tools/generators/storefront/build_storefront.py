"""T26: storefront for the Home Advisor Store (Experience Cloud LWR site).

Writes into 04 SFDX Project/force-app/main/default/:
  staticresources/HomeAdvisorStoreAssets.resource (+ meta): zip of original SVG illustrations (art.py)
  lwc/homeAdvisorStorefront/: hero, 3 brands, room shortcuts, featured products, showroom; buttons open the chat
And a local preview: tools/generators/storefront/preview.html (same markup and CSS, images inlined).
Usage: python3 build_storefront.py
"""
import base64, io, json, os, sys, zipfile, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import art  # noqa: E402

ROOT = os.environ.get("CAPSTONE_ROOT", "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/")
SFDX = ROOT + "04 SFDX Project/"
MAIN = SFDX + "force-app/main/default/"
FEATURED = ["SOF-001", "SOF-003", "SOF-006", "BED-001", "DIN-003", "DSK-002", "TBL-001", "LMP-001"]

BRAND_TXT = {
    "Nordhaus": ("Scandinavian and modern", "Light oak, soft textiles and calm colors for bright, simple rooms."),
    "Foundry & Oak": ("Industrial and traditional", "Iron, leather and solid wood with a warm, crafted feel."),
    "Casa Lume": ("Mid-century and modern", "Curved lines, walnut tones and bold color accents."),
}
ROOMS = [
    ("living", "Living room", "Sofas, coffee tables, rugs and light.", "I want to furnish my living room"),
    ("bedroom", "Bedroom", "Beds, nightstands and dressers.", "Help me plan a bedroom"),
    ("dining", "Dining room", "Tables and chairs for every size.", "I need a dining room set"),
    ("office", "Home office", "Desks, chairs and storage.", "I'm setting up a home office"),
]


def products():
    d = json.load(open(SFDX + "data/products.json"))
    recs = {r["ProductCode"]: r for r in d.get("records", d)}
    out = []
    for code in FEATURED:
        p = recs[code]
        stock = p.get("Stock_Qty__c") or 0
        out.append({"code": code, "name": p["Name"], "brand": p["Brand__c"], "style": p["Style__c"], "category": p["Category__c"],
                    "price": "$" + format(int(p["Price__c"]), ","), "img": "p_%s.jpg" % code.lower().replace("-", "_"),
                    "stock": ("In stock · about %s days" % p.get("Delivery_Days__c")) if stock else "Out of stock",
                    "prompt": "Is the %s (%s) in stock?" % (p["Name"], code)})
    return out


LOGO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="M50 7 92 41V84a8 8 0 0 1-8 8H16a8 8 0 0 1-8-8V41Z" fill="%s"/><circle cx="33" cy="52" r="12" fill="none" stroke="#D9764A" stroke-width="7"/><circle cx="67" cy="52" r="15.5" fill="#E2B33C"/><circle cx="67" cy="52" r="6.5" fill="#2F7F7A"/><path d="M42 66h16l-8 13Z" fill="#9DBBA3"/></svg>"""


def assets():
    files = {"logo.svg": LOGO % "#032D60", "logo_light.svg": LOGO % "#FBF8F3",
"hero.jpg": open(HERE + "/photos/hero.jpg", "rb").read(), "showroom.jpg": open(HERE + "/photos/showroom.jpg", "rb").read()}
    for k, *_ in ROOMS:
        files["room_%s.jpg" % k] = open(HERE + "/photos/room_%s.jpg" % k, "rb").read()
    for b in art.BRANDS:
        files["brand_%s.svg" % b.split()[0].lower()] = art.brand_mark(b)
    for p in products():
        files[p["img"]] = open(HERE + "/photos/" + p["img"], "rb").read()
    return files


CSS = """
:host{display:block}
.sf{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#2B2B2B;background:#FBF8F3}
.sf *{box-sizing:border-box}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.top{background:#FFFFFF;border-bottom:1px solid #EAE3D8}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{font-family:Georgia,"Times New Roman",serif;font-size:22px;letter-spacing:2px;color:#032D60;font-weight:700}
.logo span{color:#B5562B}
.brandmark{display:flex;align-items:center;gap:10px}
.brandmark img{width:38px;height:38px;display:block;flex:none}
.menu{display:flex;gap:22px;font-size:14px}
.menu a{color:#2B2B2B;text-decoration:none;cursor:pointer}
.btn{display:inline-block;border:0;border-radius:24px;padding:12px 22px;font-size:15px;font-weight:700;cursor:pointer;text-decoration:none}
.btn.primary{background:#032D60;color:#FFFFFF}
.btn.light{background:#FFFFFF;color:#032D60;border:1px solid #032D60}
.btn.small{padding:8px 14px;font-size:13px}
.hero{background:#EAF0EC}
.hero .wrap{display:grid;grid-template-columns:1fr 1.25fr;gap:24px;align-items:center;padding-top:40px;padding-bottom:40px}
.hero h1{font-family:Georgia,"Times New Roman",serif;font-size:46px;line-height:1.1;margin:0 0 14px;color:#1F2A24}
.hero p{font-size:18px;line-height:1.5;margin:0 0 22px;color:#45524A}
.hero img{width:100%;height:auto;border-radius:18px;display:block}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.chip{background:#FFFFFF;border:1px solid #D5DED7;border-radius:18px;padding:6px 12px;font-size:13px;cursor:pointer;color:#2B2B2B}
section.block{padding:44px 0}
section.block h2{font-family:Georgia,"Times New Roman",serif;font-size:30px;margin:0 0 6px;color:#1F2A24}
section.block .lead{margin:0 0 22px;color:#5E6B63;font-size:16px}
.grid{display:grid;gap:18px}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.card{background:#FFFFFF;border:1px solid #EAE3D8;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.card img{width:100%;height:auto;display:block}
.card img.photo{aspect-ratio:1/1;object-fit:cover;background:#FFFFFF}
.card img.scene{aspect-ratio:4/3;object-fit:cover}
.card .body{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.card h3{margin:0;font-size:17px}
.card p{margin:0;font-size:14px;color:#5E6B63;line-height:1.45}
.card .meta{display:flex;justify-content:space-between;align-items:center;margin-top:auto;padding-top:8px}
.price{font-weight:800;font-size:18px;color:#1F2A24}
.code{font-size:12px;color:#7A857E}
.stock{font-size:12.5px;color:#2E7D4F}.stock.out{color:#B5562B}
.brandtag{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:#8A6B47}
.room{cursor:pointer;transition:transform .12s}.room:hover{transform:translateY(-3px)}
.show{background:#FFFFFF}
.show .wrap{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center}
.show img{width:100%;height:auto;border-radius:16px;display:block}
.hint{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#032D60;color:#FFFFFF;border-radius:14px;padding:14px 18px;box-shadow:0 8px 24px rgba(0,0,0,.25);display:flex;gap:12px;align-items:center;z-index:50;max-width:92vw;font-size:14.5px}
.hint b{color:#FFE9A8}
.hint button{background:#FFFFFF;color:#032D60;border:0;border-radius:14px;padding:6px 12px;font-weight:700;cursor:pointer}
.hint .x{background:transparent;color:#FFFFFF;font-size:18px;padding:0 4px}
.foot{background:#1F2A24;color:#D9E0DB;font-size:13px}
.foot .wrap{padding-top:22px;padding-bottom:22px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
@media(max-width:900px){.hero .wrap,.show .wrap,.g3,.g4{grid-template-columns:1fr}.menu{display:none}.hero h1{font-size:34px}}
"""

LWC_HTML = """<template>
    <div class="sf">
        <div class="top"><div class="wrap"><div class="brandmark"><img src={logoUrl} alt=""><div class="logo">HOME ADVISOR <span>STORE</span></div></div>
            <nav class="menu"><a data-target="rooms" onclick={scrollTo}>Rooms</a><a data-target="brands" onclick={scrollTo}>Brands</a><a data-target="featured" onclick={scrollTo}>Featured</a><a data-target="showroom" onclick={scrollTo}>Showroom</a></nav>
            <button class="btn small primary" data-prompt="Hi! I need help with my home" onclick={handleAsk}>Ask the Home Advisor</button></div></div>

        <div class="hero"><div class="wrap">
            <div>
                <h1>Rooms that feel like you</h1>
                <p>Three brands, one advisor. Tell us the room, your style and your budget, and the Home Advisor builds a set that fits, checks stock and tracks your order.</p>
                <button class="btn primary" data-prompt="I want to furnish my living room" onclick={handleAsk}>Start with the Home Advisor</button>
                <div class="chips">
                    <template for:each={chips} for:item="c"><span key={c.label} class="chip" data-prompt={c.prompt} onclick={handleAsk}>{c.label}</span></template>
                </div>
            </div>
            <img src={heroUrl} alt="Bright living room with a sofa and a wood coffee table">
        </div></div>

        <section class="block" data-id="rooms"><div class="wrap">
            <h2>Shop by room</h2><p class="lead">Pick a room and the advisor asks only what it needs: style and budget.</p>
            <div class="grid g4">
                <template for:each={rooms} for:item="r"><div key={r.key} class="card room" data-prompt={r.prompt} onclick={handleAsk}>
                    <img class="scene" src={r.url} alt={r.title}><div class="body"><h3>{r.title}</h3><p>{r.text}</p><p class="code">“{r.prompt}”</p></div></div></template>
            </div>
        </div></section>

        <section class="block" data-id="brands" style="background:#FFFFFF"><div class="wrap">
            <h2>Our brands</h2><p class="lead">Ask for one brand, or let the advisor mix them.</p>
            <div class="grid g3">
                <template for:each={brands} for:item="b"><div key={b.name} class="card">
                    <img src={b.url} alt={b.name}><div class="body"><span class="brandtag">{b.style}</span><p>{b.text}</p>
                    <div class="meta"><span></span><button class="btn small light" data-prompt={b.prompt} onclick={handleAsk}>Explore {b.name}</button></div></div></div></template>
            </div>
        </div></section>

        <section class="block" data-id="featured"><div class="wrap">
            <h2>Featured pieces</h2><p class="lead">Real items from our catalog. Ask the advisor about stock and delivery.</p>
            <div class="grid g4">
                <template for:each={products} for:item="p"><div key={p.code} class="card">
                    <img class="photo" src={p.url} alt={p.name}><div class="body"><span class="brandtag">{p.brand} · {p.style}</span><h3>{p.name}</h3>
                    <span class="code">{p.code}</span><span class={p.stockClass}>{p.stock}</span>
                    <div class="meta"><span class="price">{p.price}</span><button class="btn small light" data-prompt={p.prompt} onclick={handleAsk}>Ask about it</button></div></div></div></template>
            </div>
        </div></section>

        <section class="block show" data-id="showroom"><div class="wrap">
            <img src={showroomUrl} alt="Home Advisor Store showroom">
            <div><h2>Visit a showroom</h2><p class="lead">See the pieces in person. Store appointments with a design consultant are on our roadmap; today the Home Advisor answers 24/7 and hands you to a person when you need one.</p>
            <button class="btn primary" data-prompt="I want to talk to a person" onclick={handleAsk}>Talk to our team</button></div>
        </div></section>

        <div class="foot"><div class="wrap"><div class="brandmark"><img src={logoLightUrl} alt=""><span>Home Advisor Store · Nordhaus · Foundry &amp; Oak · Casa Lume</span></div><span>Fictional store and data for the Salesforce Capstone demo (Team 1).</span></div></div>

        <template lwc:if={hint}><div class="hint"><span>The chat is opening. Type: <b>“{hint}”</b></span>
            <button onclick={copyHint}>{copyLabel}</button><button class="x" onclick={closeHint} aria-label="Close">×</button></div></template>
    </div>
</template>
"""

LWC_JS = """import { LightningElement } from 'lwc';
import ASSETS from '@salesforce/resourceUrl/HomeAdvisorStoreAssets';

// Generated by tools/generators/storefront/build_storefront.py: edit the generator, not this file.
const ROOMS = %(rooms)s;
const BRANDS = %(brands)s;
const PRODUCTS = %(products)s;
const CHIPS = %(chips)s;

export default class HomeAdvisorStorefront extends LightningElement {
    hint;
    copyLabel = 'Copy';

    get logoUrl() { return ASSETS + '/logo.svg'; }
    get logoLightUrl() { return ASSETS + '/logo_light.svg'; }
    get heroUrl() { return ASSETS + '/hero.jpg'; }
    get showroomUrl() { return ASSETS + '/showroom.jpg'; }
    get rooms() { return ROOMS.map((r) => ({ ...r, url: ASSETS + '/' + r.img })); }
    get brands() { return BRANDS.map((b) => ({ ...b, url: ASSETS + '/' + b.img })); }
    get products() {
        return PRODUCTS.map((p) => ({ ...p, url: ASSETS + '/' + p.img, stockClass: p.stock === 'Out of stock' ? 'stock out' : 'stock' }));
    }
    get chips() { return CHIPS; }

    handleAsk(event) {
        const text = event.currentTarget.dataset.prompt;
        this.hint = text;
        this.copyLabel = 'Copy';
        try {
            // Enhanced Chat (Embedded Messaging) exposes this API on the page once the chat button is loaded.
            const eb = window.embeddedservice_bootstrap;
            if (eb && eb.utilAPI && typeof eb.utilAPI.launchChat === 'function') {
                eb.utilAPI.launchChat();
            }
        } catch (e) {
            // the hint still tells the shopper what to type
        }
    }

    copyHint() {
        try {
            navigator.clipboard.writeText(this.hint);
            this.copyLabel = 'Copied';
        } catch (e) {
            this.copyLabel = 'Copy';
        }
    }

    closeHint() { this.hint = null; }

    // ids are scoped in LWC, so the menu scrolls with data-id instead of #anchors
    scrollTo(event) {
        const el = this.template.querySelector('[data-id="' + event.currentTarget.dataset.target + '"]');
        if (el) { el.scrollIntoView({ behavior: 'smooth' }); }
    }
}
"""

LWC_META = """<?xml version="1.0" encoding="UTF-8"?>
<LightningComponentBundle xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>66.0</apiVersion>
    <isExposed>true</isExposed>
    <masterLabel>Home Advisor Storefront</masterLabel>
    <description>Storefront for the Home Advisor Store site: hero, brands, rooms and featured products. Buttons open the Home Advisor chat.</description>
    <targets>
        <target>lightningCommunity__Page</target>
        <target>lightningCommunity__Default</target>
    </targets>
</LightningComponentBundle>
"""

SR_META = """<?xml version="1.0" encoding="UTF-8"?>
<StaticResource xmlns="http://soap.sforce.com/2006/04/metadata">
    <cacheControl>Public</cacheControl>
    <contentType>application/zip</contentType>
    <description>Illustrations and product photos for the Home Advisor Store storefront (fictional brands).</description>
</StaticResource>
"""


def data():
    rooms = [{"key": k, "title": t, "text": x, "prompt": p, "img": "room_%s.jpg" % k} for k, t, x, p in ROOMS]
    brands = [{"name": b, "style": s, "text": t, "img": "brand_%s.svg" % b.split()[0].lower(), "prompt": "Show me %s pieces for a living room" % b}
              for b, (s, t) in BRAND_TXT.items()]
    chips = [{"label": "Scandinavian living room, $3,000", "prompt": "I want a Scandinavian living room for $3000"},
             {"label": "Where is my order?", "prompt": "Where is my order HA-100001?"},
             {"label": "Return policy", "prompt": "What is your return policy?"}]
    return rooms, brands, products(), chips


def preview(files, rooms, brands, prods, chips):
    uri = lambda n: ("data:image/jpeg;base64," + base64.b64encode(files[n]).decode()) if n.endswith(".jpg") else ("data:image/svg+xml;base64," + base64.b64encode(files[n].encode()).decode())
    h = LWC_HTML
    h = h.replace("<template>\n", "", 1).rsplit("</template>", 1)[0]
    blocks = {
        "chips": "".join('<span class="chip">%s</span>' % H.escape(c["label"]) for c in chips),
        "rooms": "".join('<div class="card room"><img class="scene" src="%s" alt=""><div class="body"><h3>%s</h3><p>%s</p><p class="code">“%s”</p></div></div>' % (uri(r["img"]), r["title"], r["text"], r["prompt"]) for r in rooms),
        "brands": "".join('<div class="card"><img src="%s" alt=""><div class="body"><span class="brandtag">%s</span><p>%s</p><div class="meta"><span></span><button class="btn small light">Explore %s</button></div></div></div>' % (uri(b["img"]), b["style"], b["text"], H.escape(b["name"])) for b in brands),
        "products": "".join('<div class="card"><img class="photo" src="%s" alt=""><div class="body"><span class="brandtag">%s · %s</span><h3>%s</h3><span class="code">%s</span><span class="%s">%s</span><div class="meta"><span class="price">%s</span><button class="btn small light">Ask about it</button></div></div></div>' % (
            uri(p["img"]), H.escape(p["brand"]), p["style"], p["name"], p["code"], "stock out" if p["stock"] == "Out of stock" else "stock", p["stock"], p["price"]) for p in prods),
    }
    import re
    for key in ("chips", "rooms", "brands", "products"):
        h = re.sub(r"<template for:each=\{%s\}.*?</template>" % key, blocks[key], h, flags=re.S)
    h = re.sub(r"<template lwc:if=\{hint\}>.*?</template>", '<div class="hint"><span>The chat is opening. Type: <b>“I want to furnish my living room”</b></span><button>Copy</button><button class="x">×</button></div>', h, flags=re.S)
    h = h.replace("{logoUrl}", '"%s"' % uri("logo.svg")).replace("{logoLightUrl}", '"%s"' % uri("logo_light.svg"))
    h = h.replace("{heroUrl}", '"%s"' % uri("hero.jpg")).replace("{showroomUrl}", '"%s"' % uri("showroom.jpg"))
    h = re.sub(r" onclick=\{\w+\}", "", h)
    h = re.sub(r' data-prompt=("[^"]*"|\{[^}]*\})', "", h)
    h = re.sub(r' data-target="[^"]*"', "", h)
    css = CSS.replace(":host{display:block}", "body{margin:0}")
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Home Advisor Store (preview)</title><style>%s</style></head><body>%s</body></html>' % (css, h)


def main():
    files = assets()
    rooms, brands, prods, chips = data()
    sr = MAIN + "staticresources/"
    os.makedirs(sr, exist_ok=True)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for n, c in sorted(files.items()):
            z.writestr(n, c)
    open(sr + "HomeAdvisorStoreAssets.resource", "wb").write(buf.getvalue())
    open(sr + "HomeAdvisorStoreAssets.resource-meta.xml", "w").write(SR_META)
    d = MAIN + "lwc/homeAdvisorStorefront/"
    os.makedirs(d, exist_ok=True)
    js = LWC_JS % {"rooms": json.dumps(rooms, indent=4), "brands": json.dumps(brands, indent=4), "products": json.dumps(prods, indent=4), "chips": json.dumps(chips, indent=4)}
    open(d + "homeAdvisorStorefront.js", "w").write(js)
    open(d + "homeAdvisorStorefront.html", "w").write(LWC_HTML)
    open(d + "homeAdvisorStorefront.css", "w").write(CSS)
    open(d + "homeAdvisorStorefront.js-meta.xml", "w").write(LWC_META)
    open(HERE + "/preview.html", "w").write(preview(files, rooms, brands, prods, chips))
    print("assets:", len(files), "zip KB:", len(buf.getvalue()) // 1024, "| lwc + static resource written | preview.html")


if __name__ == "__main__":
    main()
