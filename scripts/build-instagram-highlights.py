"""Generate five minimal highlight covers using Ferarte's brand palette."""
from pathlib import Path
from copy import deepcopy
import ctypes
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/instagram/destaques'
OUT.mkdir(parents=True,exist_ok=True)
SVG='http://www.w3.org/2000/svg'
ET.register_namespace('',SVG)
BG='#23382D';FG='#F1EEE5'
def el(tag,**attrs):
    return ET.Element('{'+SVG+'}'+tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
# All drawings share a 240px grid, 7px strokes and rounded joins.
# Covers omit text: Instagram displays the short category name below the circle.
icons=[
 ('01-trabalhos','Trabalhos','M 31 72 H 209 V 170 H 31 Z M 120 72 V 170 M 31 108 H 209 M 103 126 V 146 M 137 126 V 146 M 43 170 V 185 M 197 170 V 185'),
 ('02-servicos','Serviços','M 40 40 H 80 V 160 H 200 V 200 H 40 Z M 40 70 H 56 M 40 100 H 62 M 40 130 H 56 M 40 160 H 62 M 100 200 V 184 M 130 200 V 178 M 160 200 V 184 M 190 200 V 178'),
 ('03-oficina','Oficina','M 28 97 H 212 V 125 H 28 Z M 48 125 V 191 M 192 125 V 191 M 48 166 H 192 M 67 96 V 63 H 173 V 96 M 86 63 V 96 M 154 63 V 96'),
 ('04-sobre','Sobre',None),
 ('05-contato','Contato','M 55 49 H 185 Q 209 49 209 73 V 148 Q 209 172 185 172 H 101 L 59 203 V 172 H 55 Q 31 172 31 148 V 73 Q 31 49 55 49 Z M 73 93 H 167 M 73 126 H 143'),
]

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

for slug,label,path in icons:
    r=el('svg',width=1080,height=1080,viewBox='0 0 1080 1080')
    title=el('title');title.text='Ferarte — '+label;r.append(title)
    r.append(el('rect',width=1080,height=1080,fill=BG))
    if path:
        g=el('g',transform='translate(144 144) scale(3.3)',fill='none',stroke=FG,stroke_width=7,stroke_linecap='round',stroke_linejoin='round')
        g.append(el('path',d=path));r.append(g)
    else:
        original=ET.parse(ROOT/'static/images/ferarte-symbol.svg').getroot()
        original.set('viewBox','66 211.089844 79.351562 39.117187')
        original.set('x','240');original.set('y',str(540-600*39.117187/79.351562/2))
        original.set('width','600');original.set('height',str(600*39.117187/79.351562))
        r.append(original)
    svg=OUT/f'ferarte-destaque-{slug}.svg'
    ET.ElementTree(r).write(svg,encoding='utf-8',xml_declaration=True)
    raster(svg,svg.with_suffix('.png'))
# Preview circles at a realistic small size, with labels outside the artwork.
preview=Image.new('RGB',(1000,260),'#0d1114')
font=ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-Regular.ttf',23)
draw=ImageDraw.Draw(preview)
for i,(slug,label,_) in enumerate(icons):
    im=Image.open(OUT/f'ferarte-destaque-{slug}.png').convert('RGB').resize((152,152),Image.Resampling.LANCZOS)
    mask=Image.new('L',(152,152));ImageDraw.Draw(mask).ellipse((0,0,151,151),fill=255)
    preview.paste(im,(i*200+24,25),mask)
    draw.text((i*200+100,200),label,font=font,fill=FG,anchor='mt')
preview.save(OUT/'PREVIA-destaques.png')
(OUT/'LEIA-ME.txt').write_text("""FERARTE — CAPAS DE DESTAQUES

Cinco categorias, fáceis de manter:
Trabalhos: fotos e vídeos de projetos concluídos.
Serviços: o que a Ferarte faz, com exemplos simples.
Oficina: bastidores, ferramentas e detalhes da execução.
Sobre: os irmãos, a equipe e a história da marca.
Contato: endereço, horários e caminhos para falar pelo WhatsApp.

Use os PNGs de 1080 × 1080 px em Editar destaque > Editar capa.
Centralize a imagem, sem zoom. Os símbolos foram preparados para recorte circular.
Coloque o nome da categoria no campo de título do destaque.
Os SVGs são matrizes vetoriais; PREVIA-destaques.png serve apenas para conferência.
Atualize quando houver novidade; não é necessário manter frequência fixa.
""")
with zipfile.ZipFile(OUT/'Ferarte_Capas_Destaques.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(OUT.iterdir()):
        if p.suffix in ['.png','.svg','.txt']:z.write(p,p.name)
print(OUT)
