"""Original flat illustrations (SVG) for the fictional Home Advisor Store: furniture by category, rooms,
hero scene and showroom. All drawn here; no third-party art. Colors follow the three fictional brands."""

BRANDS = {
    "Nordhaus": {"main": "#C9A77C", "dark": "#8A6B47", "fab": "#B8C9B2", "acc": "#6E8B74", "bg": "#F4EFE6"},
    "Foundry & Oak": {"main": "#5A4A3F", "dark": "#2F2A27", "fab": "#8C6A52", "acc": "#B5562B", "bg": "#ECE7E1"},
    "Casa Lume": {"main": "#C98A3C", "dark": "#7A4E25", "fab": "#2F7F7A", "acc": "#E2B33C", "bg": "#F5EFE3"},
}
INK = "#2B2B2B"


def svg(w, h, body, bg=None):
    b = '<rect width="%d" height="%d" fill="%s"/>' % (w, h, bg) if bg else ""
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s%s</svg>' % (w, h, w, h, b, body)


def shadow(cx, cy, rx, ry=7):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#000" opacity=".08"/>' % (cx, cy, rx, ry)


def r(x, y, w, h, fill, rx=0, extra=""):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" %s/>' % (x, y, w, h, rx, fill, extra)


# ---------------------------------------------------------------- furniture at a given offset (x, y) and scale
def sofa(c, x=0, y=0, s=1.0, seats=3):
    w = 90 * seats + 40
    g = ['<g transform="translate(%g %g) scale(%g)">' % (x, y, s), shadow(w / 2, 128, w / 2)]
    g.append(r(0, 40, w, 70, c["fab"], 14))
    g.append(r(14, 18, w - 28, 50, c["fab"], 16, 'opacity=".92"'))
    for i in range(seats):
        g.append(r(24 + i * 90, 64, 84, 34, c["fab"], 10, 'stroke="#000" stroke-opacity=".12"'))
    g.append(r(0, 40, 26, 70, c["fab"], 12, 'stroke="#000" stroke-opacity=".12"'))
    g.append(r(w - 26, 40, 26, 70, c["fab"], 12, 'stroke="#000" stroke-opacity=".12"'))
    g.append(r(14, 108, 6, 16, c["dark"], 2) + r(w - 20, 108, 6, 16, c["dark"], 2))
    g.append('</g>')
    return "".join(g)


def armchair(c, x=0, y=0, s=1.0):
    return sofa(c, x, y, s, seats=1)


def coffee_table(c, x=0, y=0, s=1.0, round_top=False):
    g = ['<g transform="translate(%g %g) scale(%g)">' % (x, y, s), shadow(90, 96, 85)]
    if round_top:
        g.append('<ellipse cx="90" cy="46" rx="88" ry="20" fill="%s"/>' % c["main"])
    else:
        g.append(r(0, 36, 180, 16, c["main"], 6))
    g.append(r(18, 52, 8, 40, c["dark"], 2) + r(154, 52, 8, 40, c["dark"], 2))
    g.append(r(26, 70, 128, 6, c["dark"], 2, 'opacity=".5"'))
    g.append('</g>')
    return "".join(g)


def rug(c, x=0, y=0, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)"><path d="M30 0 H330 L360 60 H0 Z" fill="%s" opacity=".9"/>'
            '<path d="M52 12 H308 L328 48 H32 Z" fill="none" stroke="%s" stroke-width="4" opacity=".7"/></g>') % (x, y, s, c["fab"], c["acc"])


def lamp(c, x=0, y=0, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)">%s<path d="M20 200 V30 Q20 0 60 0 H90" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M70 0 H120 L108 28 H82 Z" fill="%s"/><ellipse cx="20" cy="202" rx="26" ry="7" fill="%s"/>'
            '<circle cx="95" cy="40" r="22" fill="#FFE9A8" opacity=".55"/></g>') % (x, y, s, shadow(20, 206, 30, 5), INK, c["acc"], INK)


def bed(c, x=0, y=0, s=1.0):
    g = ['<g transform="translate(%g %g) scale(%g)">' % (x, y, s), shadow(130, 150, 125)]
    g.append(r(0, 0, 30, 140, c["main"], 8))
    g.append(r(20, 70, 240, 58, c["main"], 8))
    g.append(r(26, 56, 234, 30, "#FFFFFF", 10))
    g.append(r(36, 44, 62, 26, "#F2F2F2", 10, 'stroke="#000" stroke-opacity=".08"'))
    g.append(r(104, 64, 156, 34, c["fab"], 10))
    g.append(r(30, 126, 8, 18, c["dark"], 2) + r(248, 126, 8, 18, c["dark"], 2))
    g.append('</g>')
    return "".join(g)


def nightstand(c, x=0, y=0, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)">%s%s%s%s%s</g>') % (
        x, y, s, shadow(40, 92, 38), r(0, 20, 80, 64, c["main"], 6), r(8, 30, 64, 20, c["dark"], 4, 'opacity=".25"'),
        r(8, 56, 64, 20, c["dark"], 4, 'opacity=".25"'), r(10, 84, 6, 8, c["dark"]) + r(64, 84, 6, 8, c["dark"]))


def dresser(c, x=0, y=0, s=1.0):
    g = ['<g transform="translate(%g %g) scale(%g)">' % (x, y, s), shadow(90, 152, 88), r(0, 10, 180, 136, c["main"], 8)]
    for i in range(3):
        for j in range(2):
            g.append(r(10 + j * 84, 22 + i * 40, 76, 32, c["dark"], 4, 'opacity=".22"'))
            g.append(r(40 + j * 84, 36 + i * 40, 16, 4, c["dark"], 2))
    g.append(r(12, 146, 8, 10, c["dark"]) + r(160, 146, 8, 10, c["dark"]) + '</g>')
    return "".join(g)


def dining(c, x=0, y=0, s=1.0, round_top=False):
    g = ['<g transform="translate(%g %g) scale(%g)">' % (x, y, s), shadow(150, 150, 150)]
    for cx in (30, 250):
        g.append(r(cx, 40, 40, 6, c["dark"], 2) + r(cx + 2, 0, 6, 110, c["dark"], 2) + r(cx, 70, 40, 34, c["fab"], 6) + r(cx + 32, 104, 6, 40, c["dark"]) + r(cx + 2, 104, 6, 40, c["dark"]))
    if round_top:
        g.append('<ellipse cx="150" cy="70" rx="100" ry="18" fill="%s"/>' % c["main"])
    else:
        g.append(r(40, 62, 220, 14, c["main"], 4))
    g.append(r(70, 76, 8, 70, c["dark"], 2) + r(222, 76, 8, 70, c["dark"], 2))
    g.append('<circle cx="150" cy="52" r="10" fill="%s"/>' % c["acc"])
    g.append('</g>')
    return "".join(g)


def chair(c, x=0, y=0, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)">%s%s%s%s%s</g>') % (
        x, y, s, shadow(40, 150, 36), r(10, 0, 8, 110, c["dark"], 3) + r(10, 10, 58, 36, c["fab"], 8), r(6, 74, 70, 14, c["main"], 4),
        r(12, 88, 6, 58, c["dark"]), r(62, 88, 6, 58, c["dark"]))


def desk(c, x=0, y=0, s=1.0, standing=False):
    leg = 120 if standing else 90
    return ('<g transform="translate(%g %g) scale(%g)">%s%s%s%s<rect x="70" y="0" width="80" height="50" rx="4" fill="%s"/><rect x="104" y="50" width="12" height="14" fill="%s"/></g>') % (
        x, y, s, shadow(110, 64 + leg, 105), r(0, 64, 220, 12, c["main"], 3), r(12, 76, 8, leg, c["dark"]), r(200, 76, 8, leg, c["dark"]), INK, INK)


def bookshelf(c, x=0, y=0, s=1.0):
    g = ['<g transform="translate(%g %g) scale(%g)">' % (x, y, s), shadow(60, 212, 58), r(0, 0, 120, 206, c["main"], 4)]
    cols = [c["acc"], c["fab"], "#D9D3C7", c["dark"]]
    for i in range(5):
        yy = 6 + i * 40
        g.append(r(6, yy, 108, 34, "#FFFFFF", 2, 'opacity=".55"'))
        for k in range(4):
            g.append(r(12 + k * 14, yy + 6, 10, 28, cols[(i + k) % 4], 1))
    g.append('</g>')
    return "".join(g)


def tv_unit(c, x=0, y=0, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)">%s<rect x="40" y="0" width="200" height="112" rx="6" fill="%s"/>%s%s%s</g>') % (
        x, y, s, shadow(140, 188, 135), INK, r(0, 120, 280, 56, c["main"], 6), r(12, 130, 124, 36, c["dark"], 4, 'opacity=".22"') + r(144, 130, 124, 36, c["dark"], 4, 'opacity=".22"'), r(18, 176, 8, 10, c["dark"]) + r(254, 176, 8, 10, c["dark"]))


def sideboard(c, x=0, y=0, s=1.0):
    return dresser(c, x, y, s)


def office_chair(c, x=0, y=0, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)">%s<rect x="16" y="0" width="58" height="70" rx="16" fill="%s"/><rect x="8" y="78" width="74" height="16" rx="8" fill="%s"/>'
            '<rect x="41" y="94" width="8" height="40" fill="%s"/><path d="M10 146 L45 134 L80 146" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/></g>') % (
        x, y, s, shadow(45, 150, 40), c["fab"], c["fab"], INK, INK)


def plant(x, y, s=1.0):
    return ('<g transform="translate(%g %g) scale(%g)"><path d="M30 60 Q0 30 18 0 Q34 30 30 60 Q40 20 62 10 Q52 44 30 60" fill="#6E8B74"/>'
            '<path d="M14 58 H48 L44 96 H18 Z" fill="#D8CBB8"/></g>') % (x, y, s)


def frame(x, y, w, h, color):
    return r(x, y, w, h, "#FFFFFF", 4, 'stroke="%s" stroke-width="6"' % color) + '<path d="M%g %g l%g %g l%g %g l%g %g" fill="none" stroke="%s" stroke-width="5" opacity=".6"/>' % (
        x + 12, y + h - 14, w * .3, -h * .4, w * .2, h * .2, w * .25, -h * .3, color)


# ---------------------------------------------------------------- product card art (320 x 220) by category
CAT = {
    "Sofa": lambda c: sofa(c, 28, 50, 0.9),
    "Armchair": lambda c: armchair(c, 85, 40, 1.1),
    "Coffee Table": lambda c: coffee_table(c, 60, 70, 1.1),
    "TV Unit": lambda c: tv_unit(c, 30, 15, 0.92),
    "Rug": lambda c: rug(c, 20, 90, 0.78),
    "Lighting": lambda c: lamp(c, 110, 6, 0.95),
    "Bed": lambda c: bed(c, 30, 40, 1.0),
    "Nightstand": lambda c: nightstand(c, 100, 50, 1.4),
    "Dresser": lambda c: dresser(c, 70, 25, 1.0),
    "Dining Table": lambda c: dining(c, 10, 30, 1.0),
    "Dining Chair": lambda c: chair(c, 90, 30, 1.1) + chair(c, 170, 30, 1.1),
    "Desk": lambda c: desk(c, 50, 10, 1.0),
    "Bookshelf": lambda c: bookshelf(c, 100, 4, 1.0),
    "Office Chair": lambda c: office_chair(c, 110, 30, 1.2),
    "Sideboard": lambda c: dresser(c, 70, 25, 1.0),
}


def product(category, brand):
    c = BRANDS[brand]
    return svg(320, 220, r(0, 168, 320, 52, "#000", 0, 'opacity=".04"') + CAT[category](c), c["bg"])


# ---------------------------------------------------------------- rooms (360 x 220)
def room(kind):
    c = BRANDS["Nordhaus"] if kind in ("living", "office") else BRANDS["Casa Lume"] if kind == "bedroom" else BRANDS["Foundry & Oak"]
    wall = {"living": "#EEF1EA", "bedroom": "#F3ECE2", "dining": "#E9E4DF", "office": "#E8EEF3"}[kind]
    b = r(0, 0, 360, 170, wall) + r(0, 170, 360, 50, "#D9CBB6")
    if kind == "living":
        b += frame(40, 30, 70, 50, c["acc"]) + sofa(c, 40, 70, 0.62) + lamp(c, 250, 40, 0.62) + plant(300, 110, 0.7)
    elif kind == "bedroom":
        b += frame(120, 20, 90, 50, c["fab"]) + bed(c, 60, 70, 0.85) + nightstand(c, 280, 110, 0.8)
    elif kind == "dining":
        b += '<circle cx="180" cy="40" r="20" fill="#FFE9A8" opacity=".7"/><line x1="180" y1="0" x2="180" y2="22" stroke="%s" stroke-width="3"/>' % INK + dining(c, 40, 60, 0.95)
    else:
        b += frame(250, 30, 70, 50, c["acc"]) + desk(c, 40, 30, 0.9) + office_chair(BRANDS["Casa Lume"], 120, 80, 0.85) + bookshelf(c, 270, 40, 0.62)
    return svg(360, 220, b)


# ---------------------------------------------------------------- hero (1200 x 480) and showroom (560 x 320)
def hero():
    n, f, l = BRANDS["Nordhaus"], BRANDS["Foundry & Oak"], BRANDS["Casa Lume"]
    b = r(0, 0, 1200, 360, "#EAF0EC") + r(0, 360, 1200, 120, "#D9CBB6")
    b += r(760, 40, 360, 250, "#FFFFFF", 8, 'opacity=".8"') + '<path d="M780 270 L860 150 L920 220 L990 120 L1100 270 Z" fill="#B8C9B2"/><circle cx="1050" cy="90" r="26" fill="#FFE9A8"/>'
    b += frame(80, 60, 140, 100, n["acc"]) + frame(250, 90, 90, 70, l["acc"])
    b += rug(n, 260, 400, 1.6) + sofa(n, 250, 250, 1.05) + coffee_table(l, 420, 360, 1.0, True)
    b += armchair(l, 80, 270, 1.0) + lamp(f, 700, 160, 1.0) + plant(860, 300, 1.4) + bookshelf(f, 960, 150, 1.0)
    return svg(1200, 480, b)


def showroom():
    b = r(0, 0, 560, 320, "#EAF0F7") + r(60, 70, 440, 220, "#FFFFFF") + r(40, 40, 480, 44, "#032D60", 6)
    b += '<text x="280" y="70" text-anchor="middle" font-family="Georgia,serif" font-size="22" fill="#FFFFFF" letter-spacing="3">HOME ADVISOR STORE</text>'
    b += r(90, 110, 160, 150, "#D8E9FF") + r(310, 110, 160, 150, "#D8E9FF") + r(262, 140, 36, 120, "#8A6B47")
    b += sofa(BRANDS["Nordhaus"], 100, 165, 0.42) + lamp(BRANDS["Casa Lume"], 400, 140, 0.55) + chair(BRANDS["Foundry & Oak"], 330, 170, 0.55)
    b += r(0, 290, 560, 30, "#C9C2B6") + plant(20, 210, 0.9) + plant(500, 210, 0.9)
    return svg(560, 320, b)


def brand_mark(name):
    c = BRANDS[name]
    font = {"Nordhaus": "Helvetica,Arial,sans-serif", "Foundry & Oak": "Georgia,serif", "Casa Lume": "Trebuchet MS,Arial,sans-serif"}[name]
    ico = {"Nordhaus": '<path d="M30 50 L50 22 L70 50 Z" fill="%s"/>' % c["acc"],
           "Foundry & Oak": '<circle cx="50" cy="36" r="16" fill="none" stroke="%s" stroke-width="6"/>' % c["acc"],
           "Casa Lume": '<circle cx="50" cy="36" r="16" fill="%s"/><circle cx="50" cy="36" r="7" fill="%s"/>' % (c["acc"], c["fab"])}[name]
    label = name.replace("&", "&amp;")
    return svg(320, 80, ico + '<text x="84" y="48" font-family="%s" font-size="28" font-weight="700" fill="%s">%s</text>' % (font, c["dark"], label), c["bg"])
