"""Logo da Baked By Bec em vetor, a partir de logo-camadas.json (vetorizar.py).
WORD: letreiro BakedByBec (rosa claro + framboesa + estrelinhas), igual ao Instagram.
SELO: círculo rosa com o letreiro em duas linhas (legível pequeno).
NUVEM: o letreiro sobre a placa em nuvem, como na fachada."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
D = json.loads((HERE / "logo-camadas.json").read_text())
W, H = D["w"], D["h"]
ROSA, CLARO, FRAMB, SELO, ARO = "#FB5AA2", "#FBC2E0", "#CC0A5D", "#E92D81", "#D21869"

def estrela(cx, cy, r, cor="#fff", borda=FRAMB, sw=None):
    i = r * .13; d = r * .45
    pts = []
    import math
    for k in range(8):
        ang = math.pi / 4 * k - math.pi / 2
        rr = r if k % 2 == 0 else d
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        ang2 = ang + math.pi / 8
        pts.append((cx + i * math.cos(ang2), cy + i * math.sin(ang2)))
    p = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    return f'<path d="{p}" style="fill:{cor};stroke:{borda};stroke-width:{sw or max(r*.035,1):.1f};stroke-linejoin:round"/>'

REF = False  # True no site: as formas ficam uma vez só em DEFS e cada logo usa <use> (HTML leve)
def DEFS():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
            f'<path id="bb-s" d="{D["sombra"]}"/><path id="bb-f" d="{D["face"]}"/>'
            f'<g id="bb-e">{"".join(estrela(x, y, r * .95) for x, y, r in D["estrelas"])}</g></defs></svg>')

def letras(face=CLARO, sombra=FRAMB, estrelas=True):
    if REF:
        s = f'<use href="#bb-s" style="fill:{sombra}"/><use href="#bb-f" style="fill:{face}"/>'
        return s + ('<use href="#bb-e"/>' if estrelas else "")
    s = f'<path d="{D["sombra"]}" style="fill:{sombra}"/><path d="{D["face"]}" style="fill:{face}"/>'
    if estrelas:
        s += "".join(estrela(x, y, r * .95) for x, y, r in D["estrelas"])
    return s

def word(face=CLARO, sombra=FRAMB, cls="", label=True):
    al = 'role="img" aria-label="Baked By Bec"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="-6 -14 {W+12} {H+20}" {al}>{letras(face, sombra)}</svg>'

def nuvem(fundo=SELO, face="#fff", sombra=None, cls=""):
    # placa em nuvem com o letreiro branco, como na fachada
    sombra = sombra or ARO
    return (f'<svg class="{cls}" viewBox="-40 -40 {W+80} {H+80}" role="img" aria-label="Baked By Bec">'
            f'<path d="{D["nuvem"]}" style="fill:{fundo}"/><g>{letras(face, sombra)}</g></svg>')

def selo(cls="", aro=ARO, fundo=SELO, label=True):
    """Como a foto de perfil dela: o letreiro numa linha dentro do círculo, agora de borda a borda."""
    al = 'role="img" aria-label="Baked By Bec"' if label else 'aria-hidden="true"'
    k = 176 / W
    g = f'<g transform="translate({100 - W*k/2:.1f} {100 - H*k/2 - 4:.1f}) scale({k:.4f})">{letras()}</g>'
    return f'<svg class="{cls}" viewBox="0 0 200 200" {al}><circle cx="100" cy="100" r="99" style="fill:{aro}"/><circle cx="100" cy="100" r="92" style="fill:{fundo}"/>{g}</svg>'

def selo_forte(cls="", label=True):
    """Proposta (sem rebrand): o mesmo selo, com o letreiro em branco e maior, de borda a borda.
    Branco sobre o rosa tem mais contraste que o rosa claro, e o nome fica legível no tamanho do story."""
    al = 'role="img" aria-label="Baked By Bec"' if label else 'aria-hidden="true"'
    k = 190 / W
    g = f'<g clip-path="url(#sf-c)"><g transform="translate({100 - W*k/2:.1f} {100 - H*k/2 - 2:.1f}) scale({k:.4f})">{letras(face="#FFFFFF", sombra=FRAMB)}</g></g>'
    return (f'<svg class="{cls}" viewBox="0 0 200 200" {al}><defs><clipPath id="sf-c"><circle cx="100" cy="100" r="96"/></clipPath></defs>'
            f'<circle cx="100" cy="100" r="99" style="fill:{ARO}"/><circle cx="100" cy="100" r="92" style="fill:{SELO}"/>{g}</svg>')

if __name__ == "__main__":
    import sys
    from playwright.sync_api import sync_playwright
    html = ('<body style="margin:20px;background:#FDF2F2;display:grid;gap:20px">'
            f'<div style="background:{ROSA};padding:20px">{word()}</div>'
            f'<div style="background:#1F2D4A;padding:30px">{nuvem()}</div>'
            f'<div style="display:flex;gap:20px;align-items:center"><div style="width:300px">{selo()}</div><div style="width:66px">{selo()}</div><div style="width:32px">{selo()}</div></div>'
            '<style>svg{display:block;width:100%;height:auto}</style>')
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 900, "height": 900})
        pg.set_content(html); pg.screenshot(path=sys.argv[1], full_page=True); b.close()
