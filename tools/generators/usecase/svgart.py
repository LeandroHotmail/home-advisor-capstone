"""Small flat illustrations (original artwork) for the use case page. Each function returns an <svg> string."""

NAVY, BLUE, LIGHT, BG = "#032D60", "#0176D3", "#D8E9FF", "#F3F8FF"
WOOD, WOOD2, SAGE, CORAL, SAND, GREY = "#B9825A", "#8C5B3C", "#8FB996", "#F28B6B", "#EADBC8", "#9AA7B8"


def wrap(body, w=360, h=240, label=""):
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s">'
            '<rect width="%d" height="%d" rx="18" fill="%s"/>%s</svg>') % (w, h, label, w, h, BG, body)


def person(x, y, shirt=BLUE, skin="#E8B796", hair="#3B2A20", phone=True, s=1.0):
    """Standing person, feet at y. Holding a phone in the right hand."""
    k = lambda v: v * s
    p = []
    p.append('<g transform="translate(%g,%g)">' % (x, y))
    p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="#2E3A4D"/>' % (k(-14), k(-58), k(12), k(58), k(5)))
    p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="#2E3A4D"/>' % (k(2), k(-58), k(12), k(58), k(5)))
    p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (k(-20), k(-118), k(40), k(66), k(14), shirt))
    p.append('<circle cx="0" cy="%g" r="%g" fill="%s"/>' % (k(-136), k(17), skin))
    p.append('<path d="M%g %g q%g %g %g 0 q0 %g %g %g z" fill="%s"/>' % (k(-17), k(-138), k(17), k(-26), k(34), k(-10), k(-34), k(0), hair))
    p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" transform="rotate(-25 %g %g)"/>' % (k(-30), k(-112), k(11), k(44), k(5), shirt, k(-25), k(-110)))
    if phone:
        p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" transform="rotate(35 %g %g)"/>' % (k(14), k(-110), k(11), k(40), k(5), shirt, k(18), k(-108)))
        p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (k(26), k(-104), k(16), k(26), k(3), NAVY))
        p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (k(28.5), k(-101), k(11), k(17), k(2), "#8CC8FF"))
    else:
        p.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" transform="rotate(20 %g %g)"/>' % (k(12), k(-112), k(11), k(44), k(5), shirt, k(16), k(-110)))
    p.append('</g>')
    return "".join(p)


def sofa(x, y, c=SAGE, w=150):
    return ('<g transform="translate(%g,%g)"><rect x="0" y="-52" width="%g" height="34" rx="12" fill="%s"/>'
            '<rect x="-8" y="-34" width="%g" height="30" rx="10" fill="%s" opacity=".92"/>'
            '<rect x="-12" y="-44" width="20" height="40" rx="9" fill="%s"/><rect x="%g" y="-44" width="20" height="40" rx="9" fill="%s"/>'
            '<rect x="4" y="-4" width="6" height="12" fill="%s"/><rect x="%g" y="-4" width="6" height="12" fill="%s"/></g>') % (
        x, y, w, c, w + 16, c, c, w - 8, c, WOOD2, w - 10, WOOD2)


def lamp(x, y):
    return ('<g transform="translate(%g,%g)"><rect x="-2" y="-110" width="4" height="110" fill="%s"/><ellipse cx="0" cy="0" rx="18" ry="5" fill="%s"/>'
            '<path d="M-22 -110 L22 -110 L14 -140 L-14 -140 Z" fill="%s"/></g>') % (x, y, NAVY, NAVY, "#F6C667")


def plant(x, y):
    return ('<g transform="translate(%g,%g)"><path d="M-14 0 L14 0 L10 -26 L-10 -26 Z" fill="%s"/>'
            '<ellipse cx="-10" cy="-42" rx="9" ry="20" fill="%s" transform="rotate(-25 -10 -42)"/><ellipse cx="10" cy="-42" rx="9" ry="20" fill="%s" transform="rotate(25 10 -42)"/>'
            '<ellipse cx="0" cy="-50" rx="9" ry="22" fill="%s"/></g>') % (x, y, CORAL, SAGE, SAGE, "#6E9F7C")


def table_(x, y, w=90):
    return ('<g transform="translate(%g,%g)"><rect x="0" y="-36" width="%g" height="9" rx="3" fill="%s"/>'
            '<rect x="6" y="-27" width="6" height="27" fill="%s"/><rect x="%g" y="-27" width="6" height="27" fill="%s"/></g>') % (x, y, w, WOOD, WOOD2, w - 12, WOOD2)


def box(x, y, w=46, label=""):
    return ('<g transform="translate(%g,%g)"><rect x="0" y="-%g" width="%g" height="%g" rx="4" fill="%s"/>'
            '<rect x="%g" y="-%g" width="8" height="%g" fill="%s"/>%s</g>') % (
        x, y, w * .8, w, w * .8, SAND, w / 2 - 4, w * .8, w * .8, WOOD, ('<text x="%g" y="-%g" font-size="10" text-anchor="middle" fill="%s" font-weight="700">%s</text>' % (w / 2, w * .8 + 6, NAVY, label)) if label else "")


def truck(x, y):
    return ('<g transform="translate(%g,%g)"><rect x="0" y="-56" width="92" height="44" rx="6" fill="%s"/>'
            '<path d="M92 -42 L118 -42 L130 -26 L130 -12 L92 -12 Z" fill="%s"/><rect x="100" y="-38" width="16" height="12" rx="2" fill="#8CC8FF"/>'
            '<circle cx="24" cy="-10" r="11" fill="%s"/><circle cx="24" cy="-10" r="4" fill="%s"/><circle cx="108" cy="-10" r="11" fill="%s"/><circle cx="108" cy="-10" r="4" fill="%s"/>'
            '<text x="46" y="-29" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">SwiftFreight</text></g>') % (x, y, BLUE, NAVY, NAVY, GREY, NAVY, GREY)


def T(x, y, text, size=12, weight=700, anchor="middle", color=NAVY):
    """Bilingual SVG text: text may be 'same' or ('en', 'pt')."""
    if isinstance(text, tuple):
        return ''.join('<text class="%s" x="%g" y="%g" font-size="%g" font-weight="%s" text-anchor="%s" fill="%s">%s</text>' % (c, x, y, size, weight, anchor, color, t) for c, t in zip(("en", "pt"), text))
    return '<text x="%g" y="%g" font-size="%g" font-weight="%s" text-anchor="%s" fill="%s">%s</text>' % (x, y, size, weight, anchor, color, text)


def bubble(x, y, w, text, fill="#fff", color=NAVY):
    if isinstance(text, tuple):
        return ('<g transform="translate(%g,%g)"><rect x="0" y="0" width="%g" height="30" rx="12" fill="%s" stroke="%s" stroke-width="1.5"/>%s</g>') % (x, y, w, fill, LIGHT, T(w / 2, 20, text, color=color))
    return ('<g transform="translate(%g,%g)"><rect x="0" y="0" width="%g" height="30" rx="12" fill="%s" stroke="%s" stroke-width="1.5"/>'
            '<text x="%g" y="20" font-size="12" font-weight="700" text-anchor="middle" fill="%s">%s</text></g>') % (x, y, w, fill, LIGHT, w / 2, color, text)


def tag(x, y, text, fill=CORAL):
    return ('<g transform="translate(%g,%g)"><path d="M0 0 L46 0 L60 14 L46 28 L0 28 Z" fill="%s"/><circle cx="48" cy="14" r="3" fill="#fff"/>'
            '<text x="22" y="19" font-size="12" font-weight="800" text-anchor="middle" fill="#fff">%s</text></g>') % (x, y, fill, text)


def agent_badge(x, y, s=1.0):
    return ('<g transform="translate(%g,%g) scale(%g)"><circle cx="0" cy="0" r="26" fill="%s"/>'
            '<rect x="-15" y="-11" width="30" height="22" rx="8" fill="#fff"/><circle cx="-6" cy="0" r="3.5" fill="%s"/><circle cx="6" cy="0" r="3.5" fill="%s"/>'
            '<rect x="-2" y="-21" width="4" height="10" fill="#fff"/><circle cx="0" cy="-22" r="3.5" fill="#fff"/></g>') % (x, y, s, BLUE, BLUE, BLUE)


def headset_person(x, y):
    return person(x, y, shirt=NAVY, skin="#C68C6A", hair="#1E1E1E", phone=False) + (
        '<path d="M%g %g q17 -30 34 0" stroke="%s" stroke-width="4" fill="none"/><rect x="%g" y="%g" width="8" height="12" rx="3" fill="%s"/>' % (x - 17, y - 136, NAVY, x + 13, y - 140, NAVY))


def floor(y=210, w=360):
    return '<rect x="0" y="%g" width="%g" height="%g" fill="%s" opacity=".6"/>' % (y, w, 240 - y, LIGHT)


# --------------------------------------------------------------- scenes
def scene_order():
    return wrap(floor() + truck(140, 205) + box(296, 210, 44, "HA-100001") + person(80, 212, shirt=BLUE) +
                bubble(16, 16, 150, ("Where is my order?", "Cadê meu pedido?")) + agent_badge(320, 48, .8), label="Order status")


def scene_scandi():
    return wrap(floor() + lamp(320, 210) + sofa(150, 206, SAGE, 130) + table_(170, 212, 70) + plant(122, 210) +
                person(64, 212, shirt=CORAL, skin="#F1C7A5", hair="#C98B4B") + bubble(16, 16, 196, ("Scandinavian, budget $3000", "Escandinavo, até US$ 3.000")) + agent_badge(320, 48, .8), label="Room bundle")


def scene_stock():
    return wrap(floor() + sofa(150, 206, "#8E6E5A", 150) + tag(200, 100, "0", fill=CORAL) +
                '<text x="230" y="90" font-size="12" font-weight="700" fill="%s" text-anchor="middle">SOF-004</text>' % NAVY + T(230, 146, ("out of stock", "sem estoque"), 12, 800, color=CORAL) +
                person(70, 212, shirt=SAGE, skin="#D9A07A", hair="#2A1C14") + bubble(16, 16, 168, ("Is SOF-004 in stock?", "Tem o SOF-004?")) + agent_badge(320, 48, .8), label="Stock")


def scene_returns():
    return wrap(floor() + box(170, 210, 70) +
                '<path d="M300 150 a40 40 0 1 0 -40 40" stroke="%s" stroke-width="6" fill="none"/><path d="M252 182 L262 196 L272 180 Z" fill="%s"/>' % (BLUE, BLUE) +
                T(262, 146, ("30 days", "30 dias"), 15, 800) +
                person(80, 212, shirt="#6C5CE7", skin="#F0C1A0", hair="#5A3A22") + bubble(16, 16, 170, ("Return policy?", "Posso devolver?")) + agent_badge(320, 48, .8), label="Returns")


def scene_delay():
    clock = ('<g transform="translate(200,130)"><circle r="40" fill="#fff" stroke="%s" stroke-width="5"/><path d="M0 0 L0 -26 M0 0 L20 10" stroke="%s" stroke-width="5" stroke-linecap="round"/></g>' % (CORAL, NAVY))
    return wrap(floor() + clock + person(70, 212, shirt=BLUE, skin="#E2AE8B", hair="#8C5A2B") + headset_person(300, 212) +
                bubble(16, 16, 164, ("My order is late!", "Meu pedido atrasou!")) +
                '<path d="M150 200 L250 200" stroke="%s" stroke-width="3" stroke-dasharray="6 6"/><path d="M250 193 L262 200 L250 207 Z" fill="%s"/>' % (BLUE, BLUE), label="Delay and handoff")


def scene_discount():
    shield = ('<g transform="translate(250,120)"><path d="M0 -50 L42 -34 L42 6 Q42 40 0 58 Q-42 40 -42 6 L-42 -34 Z" fill="%s"/>'
              '<path d="M-16 4 L-4 16 L18 -10" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>' % BLUE)
    return wrap(floor() + shield + tag(150, 150, "-20%", fill=CORAL) + person(70, 212, shirt="#E17055", skin="#F3C9A9", hair="#2D2D2D") +
                bubble(16, 16, 176, ("Can I get 20% off?", "Tem 20% de desconto?")), label="Discount guardrail")


def scene_brand():
    tags = ""
    for i, (n, c, on) in enumerate([("Nordhaus", BLUE, True), ("Foundry &amp; Oak", GREY, False), ("Casa Lume", GREY, False)]):
        tags += ('<g transform="translate(176,%d)"><rect width="160" height="36" rx="10" fill="%s" %s/>'
                 '<text x="80" y="23" font-size="13" font-weight="800" text-anchor="middle" fill="#fff">%s</text></g>') % (70 + i * 46, c, 'stroke="%s" stroke-width="3"' % NAVY if on else 'opacity=".55"', n)
    return wrap(floor() + tags + person(80, 212, shirt=SAGE, skin="#E9B48F", hair="#6B4423") + bubble(16, 16, 190, ("Nordhaus only, please", "Só Nordhaus, por favor")), label="Multi-brand")


def scene_context():
    return wrap(floor() + '<g transform="translate(200,64)"><rect x="-92" y="0" width="184" height="120" rx="14" fill="#fff" stroke="%s" stroke-width="2"/>'
                '%s'
                '%s%s<text x="0" y="108" font-size="11" font-weight="700" text-anchor="middle" fill="%s">30+ min</text></g>' % (LIGHT, T(0, 26, ("Bedroom · Modern · $2000", "Quarto · Moderno · US$ 2.000"), 11, 800), T(0, 56, ("↪ order HA-100003?", "↪ pedido HA-100003?"), 11, 400, color=BLUE), T(0, 86, ("↩ back to the bedroom", "↩ volta ao quarto"), 11, 400, color=BLUE), CORAL) +
                person(70, 212, shirt="#00A3A3", skin="#E6B08A", hair="#2C1B10") + bubble(16, 16, 150, ("Back to my bedroom", "Voltando ao quarto")) + agent_badge(330, 36, .7), label="Session context")


def journey():
    """Before and after, side by side."""
    w, h = 760, 260
    b = ['<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Before and after">' % (w, h)]
    b.append('<rect x="0" y="0" width="370" height="%d" rx="18" fill="#FFF1EC"/><rect x="390" y="0" width="370" height="%d" rx="18" fill="#EAF4FF"/>' % (h, h))
    b.append(T(185, 20, ("TODAY", "HOJE"), 13, 800, color=CORAL)); b.append(person(60, 236, shirt=GREY, phone=True, s=.9))
    for i, (ic, txt) in enumerate([("☎", ("Phone: waiting on hold", "Telefone: espera na linha")), ("✉", ("Email: reply in days", "Email: resposta em dias")), ("?", ("Basic FAQ, nothing personal", "FAQ básico, nada pessoal"))]):
        b.append('<g transform="translate(118,%d)"><rect width="240" height="46" rx="12" fill="#fff"/><text x="20" y="30" font-size="20" fill="%s">%s</text>%s</g>' % (34 + i * 62, CORAL, ic, T(44, 29, txt, 12.5, 700, "start")))
    b.append(T(575, 20, ("WITH HOME ADVISOR", "COM O HOME ADVISOR"), 13, 800, color=BLUE)); b.append(person(450, 236, shirt=BLUE, phone=True, s=.9))
    for i, txt in enumerate([("Instant answer, 24/7", "Resposta na hora, 24/7"), ("Personal room ideas", "Ideias para o seu cômodo"), ("A human when it matters", "Um humano quando importa")]):
        b.append('<g transform="translate(505,%d)"><rect width="240" height="46" rx="12" fill="#fff"/><circle cx="22" cy="23" r="10" fill="%s"/><path d="M16 23 L21 28 L29 18" stroke="#fff" stroke-width="3" fill="none"/>%s</g>' % (34 + i * 62, BLUE, T(42, 29, txt, 12.5, 700, "start")))
    b.append('</svg>')
    return "".join(b)


def how_it_works():
    w, h = 760, 210
    s = ['<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="How it works">' % (w, h)]
    s.append('<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="%s"/></marker></defs>' % BLUE)
    s.append(person(60, 196, shirt=CORAL, s=.85))
    s.append('<line x1="110" y1="110" x2="200" y2="110" stroke="%s" stroke-width="3" marker-end="url(#ar)"/>' % BLUE)
    s.append('<rect x="210" y="62" width="180" height="96" rx="18" fill="%s"/>' % BLUE)
    s.append(agent_badge(300, 96, .7))
    s.append(T(300, 142, "Home Advisor", 15, 800, color="#fff"))
    for i, (t, c) in enumerate([(("Product catalog", "Catálogo de produtos"), SAGE), (("Orders", "Pedidos"), SAND), (("Store policies", "Políticas da loja"), LIGHT)]):
        y = 26 + i * 56
        s.append('<line x1="392" y1="110" x2="482" y2="%d" stroke="%s" stroke-width="2.5" marker-end="url(#ar)"/>' % (y + 20, BLUE))
        s.append('<rect x="486" y="%d" width="178" height="40" rx="10" fill="%s"/>%s' % (y, c, T(575, y + 25, t, 13, 800)))
    s.append('<line x1="300" y1="160" x2="300" y2="186" stroke="%s" stroke-width="2.5" stroke-dasharray="5 5"/>' % NAVY)
    s.append('<rect x="195" y="186" width="210" height="20" rx="8" fill="%s"/>%s' % (NAVY, T(300, 200, ("Team member (handoff)", "Atendente (transferência)"), 11, 700, color="#fff")))
    s.append(sofa(694, 120, SAGE, 46)); s.append(T(717, 150, ("3 brands", "3 marcas"), 12, 700))
    s.append('</svg>')
    return "".join(s)
