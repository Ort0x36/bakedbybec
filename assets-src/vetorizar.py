"""Vetoriza o logo 'BakedByBec' a partir do post de 3 anos (docs/ig/09-hd.jpg), em duas camadas:
sombra/contorno (framboesa) e face (rosa claro), mais as estrelinhas. Saída: logo-camadas.json
(paths em coordenadas do recorte ampliado; o build.py monta os SVGs)."""
import json, pathlib, numpy as np, potrace
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent
src = HERE.parent.parent / "docs/ig/09-hd.jpg"
X0, Y0, X1, Y1 = 205, 78, 1025, 272
S = 4
im = Image.open(src).convert("RGB").crop((X0, Y0, X1, Y1))
im = im.resize((im.width * S, im.height * S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
a = np.asarray(im).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
face = (g > 165) & (b > 195)                    # rosa claro e branco
white = (g > 225) & (b > 225) & (r > 240)        # estrelas (brancas)
dark = (g < 60) & (r < 225)                       # framboesa
def _f(m, filt, k):
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(filt(k))) > 127
def fecha(m, k): return _f(_f(m, ImageFilter.MaxFilter, k), ImageFilter.MinFilter, k)
def abre(m, k): return _f(_f(m, ImageFilter.MinFilter, k), ImageFilter.MaxFilter, k)
letra = fecha(dark | face, 9)
brilho = _f(white, ImageFilter.MaxFilter, 41)
letra = abre(letra & ~brilho, 5)
def trace(mask, turd=40):
    bm = potrace.Bitmap(~mask)
    pl = bm.trace(turdsize=turd, alphamax=1.1, opttolerance=0.8)
    out = []
    for c in pl:
        s = c.start_point; d = [f"M{s.x/S:.1f} {s.y/S:.1f}"]
        for seg in c.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x/S:.1f} {seg.c.y/S:.1f}L{seg.end_point.x/S:.1f} {seg.end_point.y/S:.1f}")
            else:
                d.append(f"C{seg.c1.x/S:.1f} {seg.c1.y/S:.1f} {seg.c2.x/S:.1f} {seg.c2.y/S:.1f} {seg.end_point.x/S:.1f} {seg.end_point.y/S:.1f}")
        out.append("".join(d) + "Z")
    return "".join(out)
# a sombra é tudo que é letra (face + framboesa), para a face ficar por cima
dados = {"w": X1 - X0, "h": Y1 - Y0, "sombra": trace(letra, 200), "face": trace(abre(face & ~brilho, 3), 120), "estrela": trace(white, 30)}
pad = 60
grande = np.zeros((letra.shape[0] + 2 * pad, letra.shape[1] + 2 * pad), bool); grande[pad:-pad, pad:-pad] = letra | brilho
nuvem = fecha(_f(grande, ImageFilter.MaxFilter, 51), 61)
nuvem = np.asarray(Image.fromarray((nuvem * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))) > 127
dn = trace(nuvem, 400)
import re as _re
dados["nuvem"] = _re.sub(r"(-?\d+\.\d)", lambda m: f"{float(m.group(1)) - pad / S:.1f}", dn)
ys, xs = np.nonzero(white)
esq = xs < white.shape[1] / 2
dados["estrelas"] = [[round(float(xs[m].mean()) / S, 1), round(float(ys[m].mean()) / S, 1), round(float(xs[m].max() - xs[m].min()) / S / 2, 1)] for m in (esq, ~esq)]
(HERE / "logo-camadas.json").write_text(json.dumps(dados))
print({k: len(v) if isinstance(v, str) else v for k, v in dados.items()})
