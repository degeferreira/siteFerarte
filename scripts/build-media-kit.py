"""Export the approved PDF-derived paths; generate reproducible social assets."""
from pathlib import Path
from copy import deepcopy
import json, ctypes, zipfile, html, xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'static/media-kit'
SVG = 'http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')
COLORS = {'mata': '#23382D', 'marfim': '#F1EEE5', 'carvao': '#262824'}
SOURCES = {'assinatura': ROOT/'static/images/ferarte-logo.svg', 'simbolo': ROOT/'static/images/ferarte-symbol.svg'}

def el(tag, attrs=None):
    return ET.Element('{'+SVG+'}'+tag, attrs or {})

def mark(kind, color):
    r = ET.fromstring(SOURCES[kind].read_text())
    if kind == 'simbolo': r.set('viewBox', '46 191 119.35 79.2')
    for e in r.iter():
        for key in ['fill', 'stroke']:
            if e.get(key) and e.get(key) != 'none': e.set(key, color)
    return r

def save(r, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(r).write(path, encoding='utf-8', xml_declaration=True)

# Use the installed librsvg/Cairo libraries for faithful SVG rendering.
RSVG=ctypes.CDLL('librsvg-2.so.2');CAIRO=ctypes.CDLL('libcairo.so.2');GOBJ=ctypes.CDLL('libgobject-2.0.so.0')
RSVG.rsvg_handle_new_from_file.argtypes=[ctypes.c_char_p,ctypes.c_void_p];RSVG.rsvg_handle_new_from_file.restype=ctypes.c_void_p
RSVG.rsvg_handle_render_cairo.argtypes=[ctypes.c_void_p,ctypes.c_void_p];RSVG.rsvg_handle_render_cairo.restype=ctypes.c_int
CAIRO.cairo_image_surface_create.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_int];CAIRO.cairo_image_surface_create.restype=ctypes.c_void_p
CAIRO.cairo_create.argtypes=[ctypes.c_void_p];CAIRO.cairo_create.restype=ctypes.c_void_p
CAIRO.cairo_surface_write_to_png.argtypes=[ctypes.c_void_p,ctypes.c_char_p];CAIRO.cairo_surface_write_to_png.restype=ctypes.c_int
CAIRO.cairo_destroy.argtypes=[ctypes.c_void_p];CAIRO.cairo_surface_destroy.argtypes=[ctypes.c_void_p];GOBJ.g_object_unref.argtypes=[ctypes.c_void_p]
def raster(svg, png):
    root=ET.parse(svg).getroot();w=int(float(root.get('width')));h=int(float(root.get('height')))
    handle=RSVG.rsvg_handle_new_from_file(str(svg).encode(),None)
    if not handle:raise ValueError(f'Invalid SVG: {svg}')
    surface=CAIRO.cairo_image_surface_create(0,w,h);context=CAIRO.cairo_create(surface)
    try:
        if not RSVG.rsvg_handle_render_cairo(handle,context):raise ValueError(f'Render failed: {svg}')
        if CAIRO.cairo_surface_write_to_png(surface,str(png).encode())!=0:raise OSError(f'PNG write failed: {png}')
    finally:
        CAIRO.cairo_destroy(context);CAIRO.cairo_surface_destroy(surface);GOBJ.g_object_unref(handle)

def place(canvas, kind, color, x, y, width):
    item=mark(kind, color)
    box=list(map(float,item.get('viewBox').split()))
    item.set('x',str(x)); item.set('y',str(y))
    item.set('width',str(width)); item.set('height',str(width*box[3]/box[2]))
    canvas.append(item)

FONT=TTFont('/usr/share/fonts/truetype/lato/Lato-Semibold.ttf')
GLYPHS=FONT.getGlyphSet(); CMAP=FONT.getBestCmap(); UPM=FONT['head'].unitsPerEm

def outlined_text(canvas, text, color, center, baseline, size):
    widths=[FONT['hmtx'][CMAP[ord(c)]][0] for c in text]
    x=center-sum(widths)*size/UPM/2
    for c, advance in zip(text,widths):
        pen=SVGPathPen(GLYPHS);GLYPHS[CMAP[ord(c)]].draw(pen)
        if pen.getCommands():
            canvas.append(el('path',{'d':pen.getCommands(),'fill':color,'transform':f'translate({x:.4f} {baseline}) scale({size/UPM} {-size/UPM})'}))
        x+=advance*size/UPM

manifest=[]
for kind in SOURCES:
    for name,color in COLORS.items():
        r=mark(kind,color);box=list(map(float,r.get('viewBox').split()))
        width=1600 if kind=='assinatura' else 1080
        r.set('width',str(width));r.set('height',str(round(width*box[3]/box[2])))
        path=OUT/'svg'/f'ferarte-{kind}-{name}.svg';save(r,path)
# Ensure all transparent PNGs are generated.
(OUT/'png').mkdir(parents=True,exist_ok=True)
for path in sorted((OUT/'svg').glob('*.svg')):raster(path,OUT/'png'/(path.stem+'.png'))

formats=[('avatar',1080,1080),('post-quadrado',1080,1080),('post-vertical',1080,1350),('story',1080,1920),('capa-linkedin',1584,396),('compartilhamento',1200,630)]
for scheme,fg,bg in [('escuro',COLORS['marfim'],COLORS['mata']),('claro',COLORS['mata'],COLORS['marfim'])]:
    for name,w,h in formats:
        r=el('svg',{'viewBox':f'0 0 {w} {h}','width':str(w),'height':str(h),'role':'img','aria-label':'Ferarte — Carpintaria & Marcenaria'})
        r.append(el('rect',{'width':str(w),'height':str(h),'fill':bg}))
        if name=='avatar':
            # Use visible path bounds: do not compound the SVG's built-in margins.
            # The mark occupies 76% of the diameter, safely inside a circle.
            width=820
            item=mark('simbolo',fg)
            item.set('viewBox','66 211.089844 79.351562 39.117187')
            item.set('x',str((w-width)/2));item.set('y',str((h-width*39.117187/79.351562)/2))
            item.set('width',str(width));item.set('height',str(width*39.117187/79.351562))
            r.append(item)
        elif name=='capa-linkedin':
            # Place to the right to avoid the common profile-photo overlap at left.
            width=760;place(r,'assinatura',fg,w-width-120,(h-width*103/338)/2,width)
        else:
            width=w*.8;logo_h=width*103/338
            cy=h*.44 if name in ('story','post-vertical') else h*.45
            place(r,'assinatura',fg,(w-width)/2,cy-logo_h/2,width)
            outlined_text(r,'Cuidado em cada detalhe.',fg,w/2,cy+logo_h/2+75,38 if w==1080 else 36)
        svg=OUT/'social'/f'ferarte-{name}-{scheme}-{w}x{h}.svg';save(r,svg)
        png=svg.with_suffix('.png');raster(svg,png)
        manifest.append({'name':name,'scheme':scheme,'width':w,'height':h,'svg':str(svg.relative_to(OUT)),'png':str(png.relative_to(OUT))})

(OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(OUT/'LEIA-ME.md').write_text('''# Ferarte — Kit de mídia

Versão 01 · dezembro de 2026

## Identidade

As assinaturas e o símbolo preservam os caminhos extraídos do Manual de Marca Ferarte. Letras em curvas: os SVGs não dependem de fontes instaladas. Os formatos sociais são aplicações digitais da marca, não fotografias de trabalhos realizados.

Paleta sRGB: Mata #23382D; marfim #F1EEE5; carvão #262824. Preferir marfim sobre Mata e Mata sobre marfim. PNGs de `png/` têm fundo transparente: a versão marfim pode parecer vazia sobre fundo branco. Não converter a versão marfim em branco puro.

## Arquivos

- `svg/`: assinatura completa e símbolo em Mata, marfim e carvão, com fundo transparente.
- `png/`: as mesmas versões transparentes, rasterizadas em alta resolução.
- `social/`: SVG editável e PNG pronto para upload, em aplicações clara e escura.
- `preview.html`: catálogo visual; abra no navegador, com a estrutura de pastas preservada.
- `manifest.json`: nomes, dimensões e caminhos dos formatos sociais.

## Formatos sociais

| Arquivo | Dimensões | Aplicação |
| --- | --- | --- |
| avatar | 1080 × 1080 | Perfil Instagram, WhatsApp e outras redes; símbolo seguro para recorte circular |
| post-quadrado | 1080 × 1080 | Assinatura institucional quadrada |
| post-vertical | 1080 × 1350 | Assinatura institucional vertical |
| story | 1080 × 1920 | Story; conteúdo central, afastado dos controles superior e inferior |
| capa-linkedin | 1584 × 396 | Capa pessoal do LinkedIn; assinatura deslocada da área do avatar |
| compartilhamento | 1200 × 630 | Imagem institucional para links e compartilhamento |

As plataformas podem recortar imagens de maneiras diferentes: confira a prévia do upload. Estes são arquivos de marca para uso manual; o kit não publica nem altera perfis.

## Uso

1. Use a assinatura completa com no mínimo 320 px de largura efetiva. Abaixo disso, prefira o símbolo (mínimo 32 px).
2. Nas aplicações gerais, preserve ao menos ¼ da largura do símbolo como espaço livre. O avatar usa uma composição específica para o recorte circular: símbolo maior, centralizado e sem margens duplicadas.
3. Redimensione proporcionalmente. Não gire, estique, reorganize ou mude os degraus do símbolo.
4. Não aplique gradientes, sombras, contornos, dourado ou verdes saturados.
5. A assinatura permanece em português mesmo em comunicações em inglês.
6. Para novas mensagens, use Lato Regular e Semibold; DejaVu Sans Mono somente em apoios técnicos breves. Não use tipografia monoespaçada em textos longos.
7. Os arquivos são digitais em sRGB; impressão exige conversão e prova de cor com a gráfica.

O manual fornecido é a referência da identidade. O kit não declara registro ou exclusividade jurídica da marca.
''')
# Fonts licenses accompany raster compositions and vector paths derived from Lato.
(OUT/'licencas').mkdir(exist_ok=True)
for file in (ROOT/'static/fonts').glob('*LICENSE.txt'):
    (OUT/'licencas'/file.name).write_bytes(file.read_bytes())
cards=[]
for v in manifest:
    cards.append(f'<figure><img src="{v["png"]}" alt="{html.escape(v["name"])} — {v["scheme"]}"><figcaption>{v["name"]} / {v["scheme"]}<br>{v["width"]} × {v["height"]} · <a href="{v["svg"]}">SVG</a> · <a href="{v["png"]}">PNG</a></figcaption></figure>')
(OUT/'preview.html').write_text('''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Ferarte — Kit de mídia</title><style>body{font-family:system-ui,sans-serif;background:#f1eee5;color:#23382d;margin:5%;line-height:1.6}h1{font-weight:600}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:30px}figure{margin:0}img{width:100%;height:320px;object-fit:contain;background:#ddd8cb}figcaption{font-size:14px;padding:12px 0}a{color:inherit}header{margin-bottom:40px}</style><header><h1>Ferarte / Kit de mídia</h1><p>Assinaturas e aplicações digitais. Mata e marfim.</p><a href="ferarte-kit-de-midia.zip" download>Baixar kit completo</a> · <a href="LEIA-ME.md">Guia de uso</a></header><main>'''+''.join(cards)+'</main></html>')
zip_path=OUT/'ferarte-kit-de-midia.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for path in sorted(OUT.rglob('*')):
        if path.is_file() and path!=zip_path: z.write(path,'ferarte-kit-de-midia/'+str(path.relative_to(OUT)))
print(f'Kit gerado: {len(manifest)} aplicações sociais + 6 SVGs e 6 PNGs transparentes.')
print(zip_path)
