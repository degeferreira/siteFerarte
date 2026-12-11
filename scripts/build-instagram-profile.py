"""Stack the original symbol and outlined wordmark for a circular profile."""
from pathlib import Path
from copy import deepcopy
import ctypes
import xml.etree.ElementTree as ET
from fontTools.svgLib.path import parse_path
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/instagram/perfil'
OUT.mkdir(parents=True, exist_ok=True)
NS = 'http://www.w3.org/2000/svg'
XLINK = '{http://www.w3.org/1999/xlink}href'
ET.register_namespace('', NS)
ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')
def el(tag, **attrs):
    return ET.Element('{'+NS+'}'+tag, {k:str(v) for k,v in attrs.items()})
source = ET.parse(ROOT/'static/images/ferarte-logo.svg').getroot()
defs = source.find('{'+NS+'}defs')
word = source.findall('{'+NS+'}g')[0]
# Compute the visible bounds rather than inheriting the horizontal logo margins.
boxes = []
for use in word:
    glyph = next(g for g in defs if g.get('id') == use.get(XLINK)[1:])
    pen = BoundsPen(None)
    for path in glyph: parse_path(path.get('d'), pen)
    a,b,c,d = pen.bounds
    x,y = float(use.get('x')),float(use.get('y'))
    boxes.append((a+x,b+y,c+x,d+y))
x0,y0 = min(b[0] for b in boxes),min(b[1] for b in boxes)
x1,y1 = max(b[2] for b in boxes),max(b[3] for b in boxes)
r = el('svg', width=1080, height=1080, viewBox='0 0 1080 1080')
r.append(el('title'));r[-1].text='Ferarte — símbolo com nome abaixo'
r.append(el('rect', width=1080, height=1080, fill='#23382D'))
def place(items, box, x, y, width):
    v = el('svg', viewBox=' '.join(map(str,box)),x=x,y=y,width=width,height=width*box[3]/box[2])
    v.append(deepcopy(defs))
    for item in items: v.append(deepcopy(item))
    r.append(v)
symbols = [e for e in source if e.tag.endswith('path') and e.get('fill')!='none']
place(symbols, [66,211.089844,79.351562,39.117187],180,255,720)
place([word], [x0,y0,x1-x0,y1-y0],140,695,800)
svg = OUT/'ferarte-perfil-instagram-com-nome.svg'
ET.ElementTree(r).write(svg,encoding='utf-8',xml_declaration=True)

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

raster(svg,svg.with_suffix('.png'))
im=Image.open(svg.with_suffix('.png')).convert('RGB')
mask=Image.new('L',im.size);ImageDraw.Draw(mask).ellipse((0,0,1079,1079),fill=255)
preview=Image.new('RGB',im.size,'#0d1114');preview.paste(im,(0,0),mask)
preview.resize((540,540)).save(OUT/'PREVIA-circular-com-nome.png')
# Verify that all light pixels fit inside the circular crop with a safety margin.
for y in range(1080):
    for x in range(1080):
        if im.getpixel((x,y))==(241,238,229):
            assert (x-539.5)**2+(y-539.5)**2 < 500**2
print(svg.with_suffix('.png'))
