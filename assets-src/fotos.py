"""Prepara as fotos do site (site/img/) a partir dos originais em docs/ (Instagram e Maps, só para a prévia).
JPG progressivo q84. Recortes tiram texto de post e qualquer pessoa: só produto, sem criança."""
import pathlib
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; DOCS = HERE.parent.parent / "docs"; OUT = HERE.parent / "img"; OUT.mkdir(exist_ok=True)
F = DOCS / "fontes-fotos"; IG = DOCS / "ig"
def salva(src, nome, box=None, largura=None):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    if largura and im.width > largura: im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    im.save(OUT / nome, "JPEG", quality=84, progressive=True, optimize=True); print(nome, im.size)
salva(F / "reel05-balcao.jpg", "balcao.jpg", (0, 60, 720, 1180))
salva(F / "reel05-cupcakes.jpg", "cupcakes.jpg", (0, 0, 720, 1100))
salva(F / "reel06-cookies.jpg", "cookies.jpg", (0, 0, 720, 1040))
salva(F / "reel06-cookies2.jpg", "cookies-vitrine.jpg", (0, 0, 720, 1040))
salva(F / "reel02-gingies-perto.jpg", "gingies.jpg", (0, 40, 360, 600))
salva(F / "reel10-manteiga.jpg", "manteiga.jpg", (0, 300, 1080, 1700), 800)
salva(F / "reel03-loja-noite.jpg", "loja-noite.jpg", (0, 470, 720, 1280))
salva(F / "reel07-bolo-moet.jpg", "bolo-moet.jpg", (0, 30, 360, 640))
salva(F / "maps-fachada.jpg", "fachada.jpg")
salva(IG / "11-hd.jpg", "bolo-selva.jpg", (0, 0, 3024, 1760), 1100)         # topo do bolo: bichinhos e folhas, sem o nome
salva(IG / "08-hd.jpg", "bolo-girassol.jpg", (80, 80, 1690, 1290), 1100)     # só os girassóis de bico, sem a fita de fotos
salva(IG / "01-hd.jpg", "caixa-toyshow.jpg", (120, 390, 930, 940), 900)     # a caixa, sem o texto do cartaz
salva(IG / "12-hd.jpg", "cardapio-sabores.jpg", None, 900)
