"""Create an A4, single-sided business-card model with vector brand artwork.
Run with the bundled Python runtime (reportlab and pypdf required).
"""
from pathlib import Path
from io import BytesIO
import ctypes, xml.etree.ElementTree as ET
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader, PdfWriter, Transformation

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/pdf';TMP=ROOT/'tmp/pdfs'
OUT.mkdir(parents=True,exist_ok=True);TMP.mkdir(parents=True,exist_ok=True)
MATA=HexColor('#23382D');IVORY=HexColor('#F1EEE5');MOSS=HexColor('#546653')
pdfmetrics.registerFont(TTFont('Lato','/usr/share/fonts/truetype/lato/Lato-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Lato-Semibold','/usr/share/fonts/truetype/lato/Lato-Semibold.ttf'))
pdfmetrics.registerFont(TTFont('Mono','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))

# Render the original outlined signature into a vector PDF using system librsvg/Cairo.
r=ET.parse(ROOT/'static/images/ferarte-logo-mata.svg').getroot()
r.set('viewBox','66 200 298 63');r.set('width','650');r.set('height',str(650*63/298))
logo_svg=TMP/'card-logo.svg';ET.ElementTree(r).write(logo_svg,encoding='utf-8',xml_declaration=True)
RSVG=ctypes.CDLL('librsvg-2.so.2');C=ctypes.CDLL('libcairo.so.2');G=ctypes.CDLL('libgobject-2.0.so.0')
RSVG.rsvg_handle_new_from_file.argtypes=[ctypes.c_char_p,ctypes.c_void_p];RSVG.rsvg_handle_new_from_file.restype=ctypes.c_void_p
RSVG.rsvg_handle_render_cairo.argtypes=[ctypes.c_void_p,ctypes.c_void_p];RSVG.rsvg_handle_render_cairo.restype=ctypes.c_int
C.cairo_pdf_surface_create.argtypes=[ctypes.c_char_p,ctypes.c_double,ctypes.c_double];C.cairo_pdf_surface_create.restype=ctypes.c_void_p
C.cairo_create.argtypes=[ctypes.c_void_p];C.cairo_create.restype=ctypes.c_void_p
C.cairo_surface_finish.argtypes=[ctypes.c_void_p];C.cairo_destroy.argtypes=[ctypes.c_void_p];C.cairo_surface_destroy.argtypes=[ctypes.c_void_p];G.g_object_unref.argtypes=[ctypes.c_void_p]
logo_pdf=TMP/'card-logo.pdf';h=RSVG.rsvg_handle_new_from_file(str(logo_svg).encode(),None)
assert h,'Could not load logo SVG'
surface=C.cairo_pdf_surface_create(str(logo_pdf).encode(),650,650*63/298);ctx=C.cairo_create(surface)
assert RSVG.rsvg_handle_render_cairo(h,ctx),'Could not render vector logo'
C.cairo_surface_finish(surface);C.cairo_destroy(ctx);C.cairo_surface_destroy(surface);G.g_object_unref(h)
logo=PdfReader(logo_pdf).pages[0]

BLEED=3*mm;CW=90*mm;CH=50*mm

def card(name):
    buffer=BytesIO();c=canvas.Canvas(buffer,pagesize=(CW+2*BLEED,CH+2*BLEED))
    c.setFillColor(IVORY);c.rect(0,0,CW+2*BLEED,CH+2*BLEED,fill=1,stroke=0)
    c.translate(BLEED,BLEED)
    c.setStrokeColor(MOSS);c.setLineWidth(.35);c.line(12.5*mm,25.5*mm,77.5*mm,25.5*mm)
    c.setFillColor(MATA);c.setFont('Lato-Semibold',11)
    assert pdfmetrics.stringWidth(name,'Lato-Semibold',11)<=65*mm
    c.drawString(12.5*mm,20.7*mm,name)
    c.setFont('Lato',9);c.drawString(12.5*mm,15.5*mm,'WhatsApp: [número]')
    c.drawString(12.5*mm,11*mm,'Email: [endereço]')
    c.setFont('Lato',8);c.drawString(12.5*mm,6.5*mm,'degeferreira.github.io/siteFerarte/')
    c.showPage();c.save()
    page=PdfReader(buffer).pages[0]
    scale=65*mm/650
    page.merge_transformed_page(logo,Transformation().scale(scale).translate(BLEED+12.5*mm,BLEED+30.5*mm))
    return page

def cut_marks(c,x,y):
    c.setStrokeColor(HexColor('#666666'));c.setLineWidth(.3)
    for yy in [y,y+CH]:
        c.line(x-5*mm,yy,x-3.5*mm,yy);c.line(x+CW+3.5*mm,yy,x+CW+5*mm,yy)
    for xx in [x,x+CW]:
        c.line(xx,y-5*mm,xx,y-3.5*mm);c.line(xx,y+CH+3.5*mm,xx,y+CH+5*mm)

names=['Carlos Augusto Ferreira','Luiz Cláudio "Dedeco" Ferreira']
writer=PdfWriter()
for name in names:
    # 2 columns x 4 rows, 10 mm gutters, 3 mm bleed and generous printer margins.
    gap=10*mm;x0=(A4[0]-(2*CW+gap))/2;y0=(A4[1]-(4*CH+3*gap))/2
    positions=[(x0+col*(CW+gap),y0+row*(CH+gap))for row in range(4)for col in range(2)]
    b=BytesIO();c=canvas.Canvas(b,pagesize=A4)
    c.setFillColor(MATA);c.setFont('Mono',8);c.drawString(10*mm,285*mm,'FERARTE / MODELO DE CARTÃO DE VISITA')
    c.setFont('Lato-Semibold',11);c.drawString(10*mm,278*mm,name)
    c.setFillColor(MOSS);c.setFont('Lato',8)
    c.drawString(10*mm,18*mm,'Modelo: substituir os campos entre colchetes antes da impressão final.')
    c.drawString(10*mm,12*mm,'A4 | 8 cartões de 90 × 50 mm | Frente única | Escala 100% / tamanho real | Não ajustar à página')
    c.showPage();c.save();page=PdfReader(b).pages[0];tile=card(name)
    for x,y in positions:page.merge_transformed_page(tile,Transformation().translate(x-BLEED,y-BLEED))
    overlay=BytesIO();c=canvas.Canvas(overlay,pagesize=A4)
    for x,y in positions:cut_marks(c,x,y)
    c.showPage();c.save();page.merge_page(PdfReader(overlay).pages[0]);writer.add_page(page)
writer.add_metadata({'/Title':'Ferarte - Modelos de cartões de visita A4','/Author':'Ferarte','/Subject':'8 cartões por página, frente única, com marcas de corte e sangria de 3 mm'})
file=OUT/'Ferarte_Cartoes_A4.pdf'
with file.open('wb')as f:writer.write(f)
# Validate page geometry, names and placeholder counts in the written result.
read=PdfReader(file);assert len(read.pages)==2
for p,name in zip(read.pages,names):
    assert abs(float(p.mediabox.width)-A4[0])<.01 and abs(float(p.mediabox.height)-A4[1])<.01
    text=p.extract_text();assert text.count(name)==9,(name,text.count(name));assert text.count('WhatsApp: [número]')==8
    assert text.count('Email: [endereço]')==8
print(file)
print('Validated: 2 A4 pages, 8 single-sided cards per page, correct names and contact placeholders.')
