"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, a frase da casa, foto real das carolinas e 2 selos verdadeiros (nota do Google e bairro)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import logo, svg  # noqa: E402
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Lustria&family=Marcellus+SC&family=Mulish:wght@700;800&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#FBF6EC;color:#3A2317;font-family:Mulish;position:relative}}
.l{{position:absolute;left:64px;top:52px;width:590px;height:526px;display:flex;flex-direction:column}}
.logo{{width:150px;height:150px}}
.k{{font:400 22px Marcellus SC,serif;letter-spacing:.14em;color:#86601F;margin-top:26px}}
h1{{font:400 76px/1.0 Lustria,serif;margin-top:10px}} h1 em{{font-style:normal;color:#86601F}}
.chips{{display:flex;gap:12px;margin-top:auto}}
.c{{height:52px;padding:0 22px;border-radius:99px;display:inline-flex;align-items:center;font:800 20px Mulish;white-space:nowrap}}
.c1{{background:#3A2317;color:#FBF6EC}} .c2{{border:2.5px solid #3A2317}}
.f{{position:absolute;right:56px;top:56px;width:470px;height:518px;border-radius:220px 220px 22px 22px;overflow:hidden;border:9px solid #fff;outline:2px solid #B98C37}}
.f img{{width:100%;height:100%;object-fit:cover}}
.r{{position:absolute;left:0;right:0;bottom:0;height:16px;background:radial-gradient(circle at 12px 16px,#3A2317 11px,transparent 11.6px) 0 0/24px 16px repeat-x}}
</style></head><body>
<div class="l"><div class="logo">{svg(logo(), 'viewBox="0 0 200 200"')}</div>
<div class="k">Carolinaria · cafeteria · confeitaria</div>
<h1>A melhor carolina<br><em>do mundo</em></h1>
<div class="chips"><span class="c c1">★ 4,7 no Google</span><span class="c c2">Santo André/SP</span></div></div>
<div class="f"><img src="{IMG}/carolinas-coco-hero.jpg"></div>
<div class="r"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
