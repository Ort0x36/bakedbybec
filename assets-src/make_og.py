"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py"""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE)); import marca, build
marca.REF = False
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Radio+Canada+Big:wght@500;600;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#1F2D4A;font-family:'Radio Canada Big';position:relative;color:#fff}}
.drip{{position:absolute;left:0;right:0;top:0;height:80px;background:{build.drip("#FB5AA2")} 0 0/300px 80px repeat-x}}
.esq{{position:absolute;left:64px;top:118px;width:610px}}
.esq svg{{width:560px;height:auto;display:block}}
h1{{font:400 50px/1.05 'Bagel Fat One';margin-top:26px}} h1 em{{font-style:normal;color:#FB5AA2}}
p{{font-size:25px;color:#D5DBEA;margin-top:14px}}
.sel{{display:flex;gap:12px;margin-top:26px}}
.sel span{{background:#2A3B5E;border:2px solid #3B4F7A;border-radius:999px;padding:9px 18px;font-size:21px;font-weight:600}}
.sel b{{color:#FFC94D}}
.ft{{position:absolute;right:56px;top:96px;width:430px;height:480px;clip-path:url(#bico);overflow:hidden}}
.ft img{{width:100%;height:100%;object-fit:cover}}
.ft2{{position:absolute;right:20px;bottom:26px;width:190px;height:190px;border-radius:50%;overflow:hidden;border:8px solid #FB5AA2}}
.ft2 img{{width:100%;height:100%;object-fit:cover}}
</style></head><body><svg width="0" height="0" style="position:absolute"><clipPath id="bico" clipPathUnits="objectBoundingBox"><path d="{build.bico()}"/></clipPath></svg>
<div class="drip"></div>
<div class="esq">{marca.nuvem()}<h1>Tell Bec the day. <em>She'll bake the rest.</em></h1>
<p>Cakes, cookies and coffee in Killinarden, Tallaght</p>
<div class="sel"><span><b>★</b> 4.9 on Google · 41 reviews</span><span>Dublin 24</span></div></div>
<div class="ft"><img src="{IMG}/cupcakes.jpg"></div>
<div class="ft2"><img src="{IMG}/bolo-selva.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
tmp.unlink()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
