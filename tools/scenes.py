"""Illustrazioni di sfondo per le slide AyoSiteLab (piatte, toni dell'arancio, viewBox 600x600).
Uso nella spec: "scene": "negozio" | "dispositivi" | "calendario" | "posta" | "vetrina-mappa",
"scene_pos": "top" (piena, nello spazio vuoto sopra il titolo) | "br" (tono su tono, in basso a destra)."""

D, L, C, K = "#D9440C", "#FF8A57", "#F0EEE9", "#111"   # arancio scuro, arancio chiaro, crema, nero


def _shop():
    stripes = "".join(f'<path d="M{60+i*60} 150 h60 v60 q-30 26 -60 0z" fill="{C if i % 2 else D}"/>' for i in range(8))
    return f'''
<rect x="70" y="200" width="460" height="330" rx="8" fill="{L}"/>
<rect x="50" y="110" width="500" height="46" rx="10" fill="{K}"/>
<text x="300" y="143" text-anchor="middle" font-family="GM" font-size="26" fill="{C}" letter-spacing="6">YOUR SHOP</text>
{stripes}
<rect x="110" y="270" width="200" height="170" rx="10" fill="{C}"/>
<rect x="126" y="286" width="168" height="138" rx="6" fill="{D}" opacity=".35"/>
<circle cx="170" cy="392" r="30" fill="{K}"/><rect x="160" y="400" width="20" height="40" fill="{K}"/>
<path d="M150 360 q20 -50 40 0 q-20 -18 -40 0z" fill="{D}"/>
<rect x="210" y="360" width="64" height="64" rx="6" fill="{K}"/><rect x="222" y="372" width="40" height="40" rx="4" fill="{L}"/>
<rect x="350" y="270" width="140" height="260" rx="8" fill="{K}"/>
<circle cx="470" cy="405" r="8" fill="{L}"/>
<rect x="364" y="300" width="112" height="44" rx="22" fill="{C}"/>
<text x="420" y="330" text-anchor="middle" font-family="G" font-weight="700" font-size="24" fill="{K}">OPEN</text>
<rect x="30" y="530" width="540" height="24" rx="12" fill="{D}"/>'''


def _devices():
    return f'''
<rect x="60" y="150" width="380" height="250" rx="22" fill="{K}"/>
<rect x="78" y="168" width="344" height="214" rx="10" fill="{C}"/>
<rect x="96" y="186" width="200" height="26" rx="13" fill="{D}"/>
<rect x="96" y="226" width="300" height="12" rx="6" fill="{K}" opacity=".5"/>
<rect x="96" y="248" width="230" height="12" rx="6" fill="{K}" opacity=".5"/>
<rect x="96" y="280" width="140" height="84" rx="10" fill="{L}"/>
<rect x="250" y="280" width="140" height="84" rx="10" fill="{D}"/>
<path d="M20 400 h460 l-30 34 h-400z" fill="{K}"/>
<rect x="400" y="230" width="150" height="290" rx="28" fill="{K}"/>
<rect x="412" y="262" width="126" height="226" rx="12" fill="{C}"/>
<rect x="424" y="276" width="102" height="122" rx="8" fill="{D}"/>
<circle cx="475" cy="337" r="26" fill="{L}"/>
<path d="M462 330 q13 -18 26 0 q-13 22 -26 0z" fill="{C}"/>
<rect x="424" y="410" width="80" height="10" rx="5" fill="{K}" opacity=".5"/>
<rect x="424" y="430" width="56" height="10" rx="5" fill="{K}" opacity=".5"/>
<path d="M500 140 h90 a20 20 0 0 1 20 20 v50 a20 20 0 0 1 -20 20 h-46 l-24 22 v-22 h-20 a20 20 0 0 1 -20 -20 v-50 a20 20 0 0 1 20 -20z" fill="{C}"/>
<path d="M545 204 c-22 -14 -30 -26 -20 -36 c8 -8 18 -2 20 4 c2 -6 12 -12 20 -4 c10 10 2 22 -20 36z" fill="{D}"/>'''


def _calendar():
    cells = ""
    for r in range(4):
        for c in range(5):
            x, y = 110 + c * 80, 250 + r * 70
            on = (r, c) in {(0, 1), (0, 3), (1, 1), (1, 3), (2, 1), (2, 3), (3, 1), (3, 3)}
            cells += f'<rect x="{x}" y="{y}" width="64" height="56" rx="10" fill="{D if on else C}" {"" if on else "opacity=\".7\""}/>'
            if on:
                cells += f'<path d="M{x+20} {y+28} l10 10 l18 -20" stroke="{C}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'''
<rect x="80" y="150" width="460" height="420" rx="28" fill="{K}"/>
<rect x="80" y="150" width="460" height="80" rx="28" fill="{D}"/><rect x="80" y="200" width="460" height="30" fill="{D}"/>
<rect x="160" y="120" width="22" height="64" rx="11" fill="{C}"/><rect x="440" y="120" width="22" height="64" rx="11" fill="{C}"/>
<text x="310" y="210" text-anchor="middle" font-family="GM" font-size="30" fill="{C}" letter-spacing="6">THIS MONTH</text>
{cells}
<path d="M470 60 l110 -40 l-40 110 l-22 -46z" fill="{C}"/><path d="M518 84 l62 -64 l-84 72z" fill="{L}"/>'''


def _mail():
    return f'''
<rect x="90" y="200" width="420" height="290" rx="26" fill="{C}"/>
<path d="M90 226 l210 150 l210 -150" fill="none" stroke="{K}" stroke-width="22" stroke-linejoin="round"/>
<rect x="160" y="80" width="280" height="190" rx="16" fill="{L}" transform="rotate(-6 300 175)"/>
<rect x="190" y="112" width="160" height="18" rx="9" fill="{K}" opacity=".6" transform="rotate(-6 300 175)"/>
<rect x="190" y="146" width="210" height="14" rx="7" fill="{K}" opacity=".35" transform="rotate(-6 300 175)"/>
<circle cx="500" cy="210" r="56" fill="{K}"/>
<path d="M476 210 l18 18 l32 -36" stroke="{C}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''


SCENES = {"negozio": _shop, "dispositivi": _devices, "calendario": _calendar, "posta": _mail}


def _phonemap():
    return f'''
<rect x="70" y="250" width="300" height="230" rx="18" fill="{L}"/>
<path d="M70 360 q80 -40 150 10 t150 -20" fill="none" stroke="{C}" stroke-width="16" opacity=".8"/>
<path d="M150 250 v230 M260 250 v230" stroke="{D}" stroke-width="12"/>
<path d="M120 170 c0 -56 90 -56 90 0 c0 40 -45 90 -45 90 c0 0 -45 -50 -45 -90z" fill="{K}"/>
<circle cx="165" cy="172" r="18" fill="{C}"/>
<rect x="300" y="70" width="240" height="470" rx="40" fill="{K}"/>
<rect x="318" y="110" width="204" height="400" rx="18" fill="{C}"/>
<rect x="336" y="130" width="120" height="20" rx="10" fill="{D}"/>
<rect x="336" y="166" width="168" height="110" rx="12" fill="{L}"/>
<circle cx="380" cy="226" r="22" fill="{C}"/><path d="M420 260 l30 -40 l34 40z" fill="{D}"/>
<rect x="336" y="292" width="150" height="12" rx="6" fill="{K}" opacity=".5"/>
<rect x="336" y="314" width="110" height="12" rx="6" fill="{K}" opacity=".5"/>
<rect x="336" y="350" width="168" height="54" rx="27" fill="{D}"/>
<text x="420" y="385" text-anchor="middle" font-family="G" font-weight="700" font-size="22" fill="{C}">WhatsApp</text>
<rect x="336" y="420" width="168" height="70" rx="12" fill="{K}" opacity=".12"/>
<circle cx="420" cy="452" r="12" fill="{D}"/>'''


def _megaphone():
    return f'''
<path d="M120 250 l260 -120 v340 l-260 -120z" fill="{C}"/>
<rect x="70" y="250" width="70" height="100" rx="14" fill="{K}"/>
<path d="M150 350 l40 140 h60 l-30 -128z" fill="{K}"/>
<ellipse cx="380" cy="300" rx="40" ry="170" fill="{D}"/>
<rect x="440" y="150" width="120" height="90" rx="16" fill="{L}" transform="rotate(-12 500 195)"/>
<rect x="455" y="300" width="120" height="90" rx="16" fill="{K}" transform="rotate(6 515 345)"/>
<rect x="430" y="430" width="110" height="80" rx="16" fill="{C}" transform="rotate(-6 485 470)"/>
<path d="M478 168 c-14 -9 -19 -17 -13 -23 c5 -5 12 -1 13 3 c1 -4 8 -8 13 -3 c6 6 1 14 -13 23z" fill="{C}" transform="rotate(-12 500 195) translate(22 30) scale(1.4)"/>
<path d="M498 335 l12 12 l22 -24" stroke="{L}" stroke-width="9" fill="none" stroke-linecap="round" transform="rotate(6 515 345)"/>'''


def _three():
    def card(x, y, r, bg, inner):
        return f'<g transform="rotate({r} {x+90} {y+110})"><rect x="{x}" y="{y}" width="180" height="220" rx="22" fill="{bg}"/>{inner}</g>'
    shop = (f'<rect x="{90+30}" y="215" width="120" height="16" rx="6" fill="{K}"/>'
            + "".join(f'<rect x="{120+i*24}" y="231" width="24" height="22" fill="{C if i%2 else D}"/>' for i in range(5))
            + f'<rect x="125" y="253" width="110" height="90" fill="{L}"/><rect x="190" y="280" width="34" height="63" fill="{K}"/>')
    phone = (f'<rect x="250" y="150" width="90" height="170" rx="16" fill="{K}"/><rect x="258" y="170" width="74" height="126" rx="8" fill="{C}"/>'
             f'<rect x="266" y="180" width="58" height="50" rx="6" fill="{L}"/><rect x="266" y="240" width="44" height="8" rx="4" fill="{K}" opacity=".5"/>')
    cal = (f'<rect x="420" y="215" width="130" height="120" rx="14" fill="{C}"/><rect x="420" y="215" width="130" height="34" rx="14" fill="{D}"/>'
           + "".join(f'<rect x="{432+c*30}" y="{260+r*24}" width="22" height="16" rx="4" fill="{D if (r+c)%2 else K}" opacity="{1 if (r+c)%2 else .25}"/>' for r in range(3) for c in range(4)))
    return (card(60, 180, -8, C, "").replace("</g>", shop + "</g>")
            + card(215, 120, 0, L, phone) + card(390, 180, 8, K, cal))


SCENES.update({"telefono-mappa": _phonemap, "megafono": _megaphone, "tre": _three})


def _star(cx, cy, r, fill):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke-linejoin="round"/>'


def _review():
    stars = "".join(_star(352 + i * 34, 196, 15, "#FF5B1F") for i in range(5))
    return (f'''
<rect x="290" y="60" width="250" height="480" rx="42" fill="{K}"/>
<rect x="308" y="100" width="214" height="410" rx="18" fill="{C}"/>
<circle cx="350" cy="146" r="22" fill="{L}"/><rect x="384" y="134" width="110" height="12" rx="6" fill="{K}" opacity=".6"/>
<rect x="384" y="154" width="70" height="10" rx="5" fill="{K}" opacity=".3"/>''' + stars + f'''
<rect x="330" y="230" width="170" height="12" rx="6" fill="{K}" opacity=".45"/>
<rect x="330" y="252" width="140" height="12" rx="6" fill="{K}" opacity=".45"/>
<rect x="330" y="296" width="170" height="74" rx="14" fill="{D}" opacity=".18"/>
<rect x="346" y="314" width="110" height="10" rx="5" fill="{D}"/><rect x="346" y="334" width="80" height="10" rx="5" fill="{D}" opacity=".6"/>
<rect x="330" y="400" width="170" height="54" rx="27" fill="{K}"/>
<text x="415" y="434" text-anchor="middle" font-family="G" font-weight="700" font-size="22" fill="{C}">Leave a review</text>
<path d="M60 230 h180 a26 26 0 0 1 26 26 v90 a26 26 0 0 1 -26 26 h-110 l-40 36 v-36 h-30 a26 26 0 0 1 -26 -26 v-90 a26 26 0 0 1 26 -26z" fill="#FF5B1F"/>'''
            + _star(150, 300, 44, K) + _star(208, 300, 22, C) + _star(98, 300, 22, C))


def _stars():
    return (_star(170, 220, 120, "#FF5B1F") + _star(400, 170, 70, K) + _star(450, 380, 95, L)
            + _star(240, 440, 55, D) + f'''
<path d="M330 470 h200 a24 24 0 0 1 24 24 v40 a24 24 0 0 1 -24 24 h-160 l-30 26 v-26 h-10 a24 24 0 0 1 -24 -24 v-40 a24 24 0 0 1 24 -24z" fill="{K}"/>
<text x="440" y="525" text-anchor="middle" font-family="G" font-weight="700" font-size="30" fill="{C}">Thank you!</text>''')


SCENES.update({"recensione": _review, "stelle": _stars})


def _folder_key():
    return f'''
<rect x="70" y="170" width="200" height="60" rx="18" fill="{D}"/>
<rect x="70" y="200" width="420" height="300" rx="26" fill="{D}"/>
<rect x="110" y="140" width="300" height="200" rx="14" fill="{C}" transform="rotate(-5 260 240)"/>
<rect x="140" y="170" width="150" height="16" rx="8" fill="{K}" opacity=".55" transform="rotate(-5 260 240)"/>
<rect x="140" y="200" width="210" height="12" rx="6" fill="{K}" opacity=".3" transform="rotate(-5 260 240)"/>
<text x="150" y="285" font-family="GM" font-size="30" fill="{D}" transform="rotate(-5 260 240)">index.html</text>
<rect x="70" y="260" width="420" height="240" rx="26" fill="#FF5B1F"/>
<rect x="70" y="260" width="420" height="240" rx="26" fill="{L}" opacity=".55"/>
<g transform="rotate(-30 430 420)">
<circle cx="430" cy="420" r="70" fill="{K}"/><circle cx="430" cy="420" r="28" fill="{C}"/>
<rect x="490" y="405" width="110" height="30" rx="8" fill="{K}"/>
<rect x="560" y="430" width="18" height="34" rx="4" fill="{K}"/><rect x="530" y="430" width="18" height="24" rx="4" fill="{K}"/>
</g>'''


def _house():
    return f'''
<path d="M300 90 l220 180 h-60 v240 h-320 v-240 h-60z" fill="{K}"/>
<rect x="170" y="290" width="260" height="210" fill="{C}"/>
<rect x="190" y="310" width="100" height="80" rx="8" fill="{L}"/>
<rect x="320" y="330" width="90" height="170" rx="8" fill="#FF5B1F"/>
<circle cx="395" cy="420" r="8" fill="{K}"/>
<rect x="210" y="190" width="180" height="56" rx="28" fill="#FF5B1F"/>
<text x="300" y="227" text-anchor="middle" font-family="G" font-weight="700" font-size="26" fill="{K}">YOURS</text>
<path d="M60 510 h480" stroke="{D}" stroke-width="20" stroke-linecap="round"/>'''


SCENES.update({"cartella-chiave": _folder_key, "casa": _house})


def scene_svg(name, theme=""):
    svg = SCENES[name]()
    if theme.startswith("cream"):
        svg = svg.replace(C, "#FFFFFF")
    return f'<svg viewBox="0 0 600 600" xmlns="http://www.w3.org/2000/svg">{svg}</svg>'
