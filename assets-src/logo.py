"""Logo da Douce Douce redesenhado em vetor (SVG), fiel ao original do Instagram:
anel fino dourado, borboleta em traço, "Douce Douce" em serifa (Lustria, convertida em curvas),
traço ondulado e "CAROLINARIA" em versais (Marcellus SC) acompanhando a curva de baixo.
As letras viram <path> (fontTools), então o SVG não depende de fonte instalada."""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTES = pathlib.Path(__file__).resolve().parent / "fontes"
OURO = "#B98C37"
_cache = {}


def _font(nome):
    if nome not in _cache:
        f = TTFont(FONTES / nome)
        _cache[nome] = (f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    return _cache[nome]


def _glifo(nome, ch, m):
    """Contorno de um caractere com a matriz afim m = (a, b, c, d, e, f)."""
    f, gs, cmap, upm = _font(nome)
    pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    gs[cmap[ord(ch)]].draw(TransformPen(pen, m))
    return pen.getCommands(), gs[cmap[ord(ch)]].width


def _largura(nome, txt, tam, esp=0.0):
    f, gs, cmap, upm = _font(nome)
    return sum(gs[cmap[ord(c)]].width for c in txt) * tam / upm + esp * (len(txt) - 1)


def texto(nome, txt, tam, cx, base, esp=0.0):
    """Texto centrado em cx, linha de base em `base`, como um único path."""
    f, gs, cmap, upm = _font(nome)
    s = tam / upm
    x = cx - _largura(nome, txt, tam, esp) / 2
    d = []
    for c in txt:
        cmd, w = _glifo(nome, c, (s, 0, 0, -s, x, base))
        d.append(cmd)
        x += w * s + esp
    return "".join(d)


def arco(nome, txt, tam, cx, cy, r, esp=0.0):
    """Texto na parte de baixo de um círculo, lido da esquerda para a direita, topo virado para o centro."""
    f, gs, cmap, upm = _font(nome)
    s = tam / upm
    total = _largura(nome, txt, tam, esp)
    pos = -total / 2
    d = []
    for c in txt:
        w = gs[cmap[ord(c)]].width * s
        meio = pos + w / 2
        fi = math.pi / 2 - meio / r          # ângulo do meio da letra (90° = embaixo)
        px, py = cx + r * math.cos(fi), cy + r * math.sin(fi)
        rot = fi - math.pi / 2
        co, si = math.cos(rot), math.sin(rot)
        # glifo (y para cima) -> desloca -w/2, escala (s, -s), gira rot, leva para (px, py)
        a, b, cc, dd = s * co, s * si, s * si, -s * co
        e = px + co * (-w / 2)
        fy = py + si * (-w / 2)
        cmd, _ = _glifo(nome, c, (a, b, cc, dd, e, fy))
        d.append(cmd)
        pos += w + esp
    return "".join(d)


def borboleta(cor, sw=9):
    """Borboleta em traço como no original: asa esquerda em gota, asa direita alta e uma asa pequena embaixo.
    Desenhada num quadro de 480x504 (o recorte ampliado do logo) e levada para o viewBox 200x200."""
    return (f'<g transform="translate(73.3 26.7) scale(.1111)" fill="none" stroke="{cor}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M200 255C150 215 82 160 80 88 79 48 115 40 150 70c35 30 50 90 45 185"/>'
            '<path d="M195 250c-10-80 10-150 60-195 30-27 63-30 65 5 2 50-20 110-75 165"/>'
            '<path d="M245 225c40-20 100-20 110 15 7 35-35 55-90 45-20-5-37-15-50-23"/>'
            '<path d="M142 236 238 302"/>'
            '</g>')


def logo(cor=OURO, fundo="#fff", anel=True, peso=0.95):
    """Conteúdo do SVG (viewBox 0 0 200 200)."""
    p = []
    if fundo:
        p.append(f'<circle cx="100" cy="100" r="99" fill="{fundo}"/>')
    if anel:
        p.append(f'<circle cx="100" cy="100" r="86" fill="none" stroke="{cor}" stroke-width=".9"/>')
    p.append(borboleta(cor))
    nome = texto("Lustria-Regular.ttf", "Douce", 37.5, 100, 89.5) + texto("Lustria-Regular.ttf", "Douce", 37.5, 100, 123)
    p.append(f'<path d="{nome}" fill="{cor}" stroke="{cor}" stroke-width="{peso}" stroke-linejoin="round"/>')
    p.append(f'<path d="M54 138c14-2.4 28-1.8 46-.6s32 1.4 46-1" fill="none" stroke="{cor}" stroke-width=".9" stroke-linecap="round"/>')
    p.append(f'<path d="{arco("MarcellusSC-Regular.ttf", "CAROLINARIA", 11, 100, 100, 70.5, esp=3.4)}" fill="{cor}" stroke="{cor}" stroke-width=".25"/>')
    return "".join(p)


def svg(inner, attrs='viewBox="0 0 200 200" aria-hidden="true"'):
    return f'<svg {attrs}>{inner}</svg>'


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-teste.svg"
    out.write_text(svg(logo(), 'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"'), encoding="utf-8")
    print(out)
