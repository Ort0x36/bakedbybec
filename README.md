# Baked By Bec: site (prévia)

Site estático da Baked By Bec (Killinarden, Tallaght, Dublin 24). No ar em https://bakedbybec.vercel.app/ (prévia, `noindex`).

## Gerar
```
python3 assets-src/fotos.py      # recorta as fotos de docs/ para img/ (só produto, sem criança)
python3 assets-src/vetorizar.py  # (só se mudar) logo em vetor a partir do post de 3 anos -> logo-camadas.json
python3 assets-src/build.py      # index.html, favicon.svg, logo.svg, robots.txt, sitemap.xml
python3 assets-src/make_og.py    # og-image.jpg 1200x630
```

## WhatsApp
`WHATSAPP_NUMBER = ""` no script de `assets-src/index.src.html` (prévia). Quando a Bec confirmar, use `353830207111` e tire a nota de prévia do rodapé. O pedido também sai por e-mail (`orders@bakedbb.com`).

## Testar horário e datas
`?t=HH:MM` muda a hora, `?d=N` o dia da semana e `?hoje=AAAA-MM-DD` a data (calendário, contagem da Toy Show e Natal). Para quebrar cache, use `?v=`.

## Fotos
Do Instagram @bakedbybeccakes (posts e quadros de reels de ago a nov/2026) e a fachada do Google Maps (09/2025), só para a prévia. Recortes: o bolo de girassol sem a fita de fotos (tem bebê), o bolo de selva sem o nome do aniversariante, a caixa da Toy Show sem o texto do cartaz.
