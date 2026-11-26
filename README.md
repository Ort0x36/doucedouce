# Douce Douce: prévia do site

Landing da Douce Douce (carolinaria, cafeteria e confeitaria), Rua Bélgica, 18, Parque das Nações, Santo André/SP.

## Gerar

Dentro de `site/`:

```
python3 assets-src/build.py     # index.html, favicon.svg, logo.svg, robots.txt, sitemap.xml
python3 assets-src/make_og.py   # og-image.jpg (1200x630)
```

- `assets-src/index.src.html`: a página (CSS e JS no próprio arquivo).
- `assets-src/logo.py`: logo redesenhado em vetor. "Douce Douce" usa Lustria e "CAROLINARIA" usa Marcellus SC, as duas convertidas em curvas a partir de `assets-src/fontes/` (licença OFL), então o SVG não depende de fonte instalada.
- `PREVIEW = True` em `build.py` liga o `noindex`. Trocar para `False` quando a loja aprovar.

## WhatsApp

`WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Está vazio na prévia (o WhatsApp pede para escolher o contato e aparece o aviso de prévia). Preencher com DDI+DDD, só números, depois de a loja dizer qual número atende o WhatsApp (o telefone público é o fixo (11) 2866-7506).

`PRECO` (logo abaixo) é o valor do café colonial por pessoa usado na estimativa: R$ 54,90, divulgado no Instagram em 06/11/2026. Conferir com a loja.

## Fotos

Todas do Instagram público da loja (@doucedoucegourmet), só para a prévia, recortadas para tirar os textos dos posts:

- `img/carolinas-coco-hero.jpg` e `img/carolinas-brancas-faixa.jpg`: post de 22/09/2026;
- `img/cafe-colonial.jpg`: reel de 17/12/2024;
- `img/buganvilia.jpg`: reel de 10/09/2026 (parede de buganvílias, recortada acima da xícara com texto).

Sem fotos de crianças e sem banco de imagem. Pedir fotos próprias à loja antes de publicar de verdade.
