"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de bakedbybec-dublin/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel.
Logo: marca.py (vetorizado do original por vetorizar.py). Fotos: fotos.py."""
import pathlib, sys, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE)); import marca
SITE = "https://bakedbybec.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

MARCA = marca.selo(label=False)   # favicon: formas inteiras
marca.REF = True                    # no HTML, o logo usa <use> das formas em DEFS

def svg_uri(s):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(s, safe=" =:/,.'-") + '")'

def drip(cor):
    """Faixa de cobertura escorrendo (como o adesivo da vitrine), tile 240x64."""
    topo = 16; gotas = [(30, 20, 40), (92, 16, 22), (150, 22, 46), (208, 14, 26)]
    d = f"M0 0H240V{topo}"
    for cx, w, L in sorted(gotas, reverse=True):
        r = w / 2
        d += (f"H{cx + r + 7}Q{cx + r} {topo} {cx + r} {topo + 8}V{topo + L - r}"
              f"A{r} {r} 0 0 1 {cx - r} {topo + L - r}V{topo + 8}Q{cx - r} {topo} {cx - r - 7} {topo}")
    d += "H0Z"
    return svg_uri(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 64" preserveAspectRatio="none"><path d="{d}" fill="{cor}"/></svg>')

def bico(n=9, a=.035):
    """Recorte com borda de conchinhas de bico de confeitar (objectBoundingBox)."""
    i = a; o = 1 - a; s = (o - i) / n
    d = f"M{i:.3f} {i:.3f}"
    for k in range(n): d += f"Q{i + s * (k + .5):.3f} {-a:.3f} {i + s * (k + 1):.3f} {i:.3f}"
    for k in range(n): d += f"Q{1 + a:.3f} {i + s * (k + .5):.3f} {o:.3f} {i + s * (k + 1):.3f}"
    for k in range(n): d += f"Q{o - s * (k + .5):.3f} {1 + a:.3f} {o - s * (k + 1):.3f} {o:.3f}"
    for k in range(n): d += f"Q{-a:.3f} {o - s * (k + .5):.3f} {i:.3f} {o - s * (k + 1):.3f}"
    return d + "Z"

def bolo():
    """Bolo que sobe de andar conforme o número de pessoas (só desenho)."""
    def andar(cls, x, y, w, h, cor):
        perolas = "".join(f'<circle cx="{x + 6 + k * ((w - 12) / max(1, int(w / 11) - 1)):.1f}" cy="{y + h}" r="3.6" style="fill:#fff"/>' for k in range(int(w / 11)))
        gotas = "".join(f'<path d="M{x + 8 + k * 16} {y} v{6 + (k % 3) * 4} a3.5 3.5 0 0 0 7 0 v-{6 + (k % 3) * 4}z" style="fill:#FB5AA2"/>' for k in range(int((w - 10) / 16)))
        return (f'<g class="t {cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" style="fill:{cor}"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="7" rx="3.5" style="fill:#FB5AA2"/>{gotas}{perolas}</g>')
    return ('<svg viewBox="0 0 150 150"><ellipse cx="75" cy="141" rx="70" ry="7" style="fill:#C9A24A"/>'
            + andar("t1", 10, 104, 130, 36, "#FBC2E0") + andar("t2", 27, 70, 96, 34, "#FDE0EC") + andar("t3", 44, 40, 62, 30, "#FBC2E0")
            + '</svg>')

def fatia():
    camadas = [("m", 30, 16), ("r", 46, 6), ("m", 52, 16), ("r", 68, 6), ("m", 74, 16)]
    s = '<svg viewBox="0 0 120 104"><ellipse cx="60" cy="99" rx="54" ry="5" style="fill:#E8C9D8"/>'
    s += '<path d="M14 26 Q14 14 26 14 H94 Q106 14 106 26 V24 H14Z" style="fill:#FB5AA2"/>'
    for tipo, y, h in camadas:
        s += f'<rect x="14" y="{y - 6}" width="92" height="{h}" data-{tipo}="1" style="fill:{"#F6E3B4" if tipo == "m" else "#FFF4DA"}"/>'
    s += '<rect x="14" y="84" width="92" height="10" rx="3" style="fill:#F6E3B4" data-m="1"/>'
    s += '<path d="M14 18 H106 V28 c-4 0-4 8-8 8s-4-8-8-8-4 12-9 12-4-12-9-12-4 6-8 6-4-6-8-6-4 10-9 10-4-10-9-10-4 7-8 7-4-7-8-7-4 9-8 9-4-9-8-9 V18Z" style="fill:#FB5AA2"/>'
    s += '<circle cx="60" cy="12" r="7" style="fill:#CC0A5D"/></svg>'
    return s

def selo_txt():
    txt = "CAKES · COOKIES · COFFEE · TALLAGHT · "
    return ('<svg viewBox="0 0 200 200"><defs><path id="cir" d="M100 100 m-74 0 a74 74 0 1 1 148 0 a74 74 0 1 1 -148 0"/></defs>'
            '<circle cx="100" cy="100" r="98" style="fill:#FB5AA2"/><circle cx="100" cy="100" r="58" style="fill:#FFF6F9"/>'
            f'<text style="font:700 17px \'Radio Canada Big\',sans-serif;fill:#fff;letter-spacing:1px"><textPath href="#cir" textLength="462">{txt}</textPath></text>'
            + marca.estrela(100, 100, 40, cor="#CC0A5D", borda="#CC0A5D") + '</svg>')

def lacre():
    """Adesivo de caixa que fecha a etiqueta quando o pedido está pronto (borda de conchinhas, como bico de confeitar)."""
    import math
    n = 16; R1, R2 = 46, 41; d = ""
    for k in range(n):
        a0 = 2 * math.pi * k / n; a1 = 2 * math.pi * (k + 1) / n; am = (a0 + a1) / 2
        x0, y0 = 50 + R2 * math.cos(a0), 50 + R2 * math.sin(a0)
        xm, ym = 50 + (R1 + 6) * math.cos(am), 50 + (R1 + 6) * math.sin(am)
        x1, y1 = 50 + R2 * math.cos(a1), 50 + R2 * math.sin(a1)
        d += (f"M{x0:.1f} {y0:.1f}" if k == 0 else "") + f"Q{xm:.1f} {ym:.1f} {x1:.1f} {y1:.1f}"
    return ('<svg viewBox="0 0 100 100">'
            f'<path d="{d}Z" style="fill:#CC0A5D"/><circle cx="50" cy="50" r="35" style="fill:none;stroke:#FBC2E0;stroke-width:2;stroke-dasharray:3 4"/>'
            '<text x="50" y="50" text-anchor="middle" style="font:400 21px \'Bagel Fat One\',sans-serif;fill:#fff">Ready</text>'
            '<text x="50" y="67" text-anchor="middle" style="font:700 13px \'Radio Canada Big\',sans-serif;fill:#FBC2E0;letter-spacing:.5px">FOR BEC</text></svg>')

MAPA_PIN = ('<svg viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="46" style="fill:#1F2D4A"/>'
            '<path d="M14 70 Q30 62 48 68 T82 64" style="fill:none;stroke:#2A3B5E;stroke-width:8;stroke-linecap:round"/>'
            '<path d="M48 16a19 19 0 0 0-19 19c0 14 19 34 19 34s19-20 19-34a19 19 0 0 0-19-19z" style="fill:#FB5AA2"/>'
            '<path d="M48 25l2.6 7.4 7.4 2.6-7.4 2.6L48 45l-2.6-7.4L38 35l7.4-2.6z" style="fill:#fff"/></svg>')

ICS = {
 "ESTRELA": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1l2.2 7.8L22 11l-7.8 2.2L12 21l-2.2-7.8L2 11l7.8-2.2z" style="fill:currentColor"/></svg>',
 "BOLO_IC": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 21h16M5 21v-7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7M5 16c1.5 1.5 3 1.5 4.5 0s3-1.5 4.5 0 3 1.5 5 0M12 12V8M12 5.5a1.2 1.2 0 0 0 0-2.4"/></svg>',
 "FOTO_IC": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="15" rx="3"/><circle cx="9" cy="10.5" r="1.8"/><path d="M21 16l-5-5-8 9"/></svg>',
 "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "MAIL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/></svg>',
 "COPIA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 8V5a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h2"/></svg>',
 "OK_IC": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M7.5 12.5l3 3 6-6.5"/></svg>',
 "RELOGIO": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.5 2.5"/></svg>',
 "TACA": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M30 18c0-5 6-5 6-10M45 18c0-5 6-5 6-10M60 18c0-5 6-5 6-10" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M18 30h60v18a30 30 0 0 1-60 0z" style="fill:#fff"/><path d="M78 36h5a10 10 0 0 1 0 20h-7" fill="none" stroke="#fff" stroke-width="6"/><rect x="10" y="84" width="76" height="7" rx="3.5" style="fill:#CC0A5D"/><path d="M27 44h42" stroke="#FBC2E0" stroke-width="5" stroke-linecap="round"/></svg>',
}
I = {
 "MARCA": MARCA,
 "DEFS": marca.DEFS(),
 "WORD": marca.word(cls="w-hd"),
 "WORD_INTRO": marca.word(label=False),
 "WORD_MINI": marca.word(label=False),
 "NUVEM": marca.nuvem(cls="nv"),
 "SELO_TXT": selo_txt(),
 "BICO": bico(),
 "BOLO": bolo(),
 "FATIA": fatia(),
 "LACRE": lacre(),
 "MAPA_PIN": MAPA_PIN,
 "DRIP_ROSA": drip("#FB5AA2"),
 "DRIP_PAPEL": drip("#FFF6F9"),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
I.update(ICS)
if __name__ == "__main__":
    t = (HERE / "index.src.html").read_text(encoding="utf-8")
    t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
    for k, v in I.items():
        t = t.replace("{{%s}}" % k, v)
    assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
    (SITE_DIR / "index.html").write_text(t, encoding="utf-8")
    (SITE_DIR / "favicon.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
    marca.REF = False
    (SITE_DIR / "logo.svg").write_text(marca.word().replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
    (SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    (SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
    print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
