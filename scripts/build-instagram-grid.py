"""Generate a continuous three-post panel from the original outlined signature."""
from pathlib import Path
import ctypes, xml.etree.ElementTree as ET, zipfile
from copy import deepcopy
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/instagram/alinhado';OUT.mkdir(parents=True,exist_ok=True)
NS='http://www.w3.org/2000/svg';ET.register_namespace('',NS)
FG='#F1EEE5';BG='#23382D';SUPPORT='#B5A78D'
def el(tag,**attrs):return ET.Element('{'+NS+'}'+tag,{k:str(v) for k,v in attrs.items()})
font=TTFont('/usr/share/fonts/truetype/lato/Lato-Regular.ttf');glyphs=font.getGlyphSet();cmap=font.getBestCmap();upm=font['head'].unitsPerEm

def text(parent,value,x,y,size,color=FG):
 width=sum(font['hmtx'][cmap[ord(c)]][0] for c in value)*size/upm;x-=width/2
 for char in value:
  g=cmap[ord(char)];pen=SVGPathPen(glyphs);glyphs[g].draw(pen)
  if pen.getCommands():parent.append(el('path',d=pen.getCommands(),fill=color,transform=f'translate({x} {y}) scale({size/upm} {-size/upm})'))
  x+=font['hmtx'][g][0]*size/upm
# Design in the profile's visible 3:4 windows, then add feed crop margins.
# Each upload is 1080x1350; its central 1012px forms the continuous panel.
r=el('svg',width=3036,height=1350,viewBox='0 0 3036 1350')
r.append(el('rect',x=-34,width=3104,height=1350,fill=BG))
text(r,'ITAIPAVA · PETRÓPOLIS · RIO DE JANEIRO',1518,140,35,SUPPORT)
source=ET.parse(ROOT/'static/images/ferarte-logo.svg').getroot()
defs=source.find('{'+NS+'}defs')
groups=source.findall('{'+NS+'}g')
def piece(items,box,x,y,w):
 v=el('svg',viewBox=' '.join(map(str,box)),x=x,y=y,width=w,height=w*box[3]/box[2])
 v.append(deepcopy(defs))
 for item in items:v.append(deepcopy(item))
 r.append(v)
symbols=[e for e in source if e.tag.endswith('path') and e.get('fill')!='none']
# Original outlined wordmark, with its original spacing intact. The seam is
# between A and R, leaving the entire A in the middle post.
scale=9
word_center_y=680-26.546875*scale/2
symbol_width=79.351562*scale
symbol_height=39.117187*scale
piece(symbols,[66,211.089844,79.351562,39.117187],
      930-symbol_width,word_center_y-symbol_height/2,symbol_width)
piece([groups[0]],[181,209,183,29],1050.38,427.64,1647)
text(r,'CARPINTARIA',1518,810,54)
text(r,'& MARCENARIA',2440,810,54)
for center in [506,1518,2530]:
 r.append(el('line',x1=center-390,y1=990,x2=center+390,y2=990,stroke=SUPPORT,**{'stroke-width':2}))
text(r,'CARLOS AUGUSTO',506,1070,35,SUPPORT)
text(r,'(24) 98852-5138',506,1150,60)
text(r,'WhatsApp',506,1215,32)
text(r,'marcenariaferarte.com.br',506,1310,32,SUPPORT)
text(r,'ESTRADA UNIÃO E INDÚSTRIA, 13323',1518,1070,33)
text(r,'Petrópolis · Rio de Janeiro · Brasil',1518,1125,34)
text(r,'CEP 25740-360',1518,1180,34)
text(r,'@marcenariaferarte',1518,1280,39,SUPPORT)
text(r,'LUIZ CLÁUDIO “DEDECO”',2530,1070,35,SUPPORT)
text(r,'(24) 98839-7670',2530,1150,60)
text(r,'WhatsApp',2530,1215,32)
master=OUT/'ferarte-painel-completo.svg';ET.ElementTree(r).write(master,encoding='utf-8',xml_declaration=True)
# Rasterize all three views independently from one common SVG coordinate system.
R=ctypes.CDLL('librsvg-2.so.2');C=ctypes.CDLL('libcairo.so.2');G=ctypes.CDLL('libgobject-2.0.so.0')
R.rsvg_handle_new_from_file.argtypes=[ctypes.c_char_p,ctypes.c_void_p];R.rsvg_handle_new_from_file.restype=ctypes.c_void_p
R.rsvg_handle_render_cairo.argtypes=[ctypes.c_void_p,ctypes.c_void_p];R.rsvg_handle_render_cairo.restype=ctypes.c_int
C.cairo_image_surface_create.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_int];C.cairo_image_surface_create.restype=ctypes.c_void_p
C.cairo_create.argtypes=[ctypes.c_void_p];C.cairo_create.restype=ctypes.c_void_p
C.cairo_surface_write_to_png.argtypes=[ctypes.c_void_p,ctypes.c_char_p];C.cairo_surface_write_to_png.restype=ctypes.c_int
C.cairo_destroy.argtypes=[ctypes.c_void_p];C.cairo_surface_destroy.argtypes=[ctypes.c_void_p];G.g_object_unref.argtypes=[ctypes.c_void_p]
def render(path,width,height):
 handle=R.rsvg_handle_new_from_file(str(path).encode(),None);surface=C.cairo_image_surface_create(0,width,height);ctx=C.cairo_create(surface)
 assert R.rsvg_handle_render_cairo(handle,ctx)
 assert C.cairo_surface_write_to_png(surface,str(path.with_suffix('.png')).encode())==0
 C.cairo_destroy(ctx);C.cairo_surface_destroy(surface);G.g_object_unref(handle)
render(master,3036,1350)
for i,name in enumerate(['01-esquerda','02-centro','03-direita']):
 r.set('width','1080');r.set('height','1350');r.set('viewBox',f'{i*1012-34} 0 1080 1350');p=OUT/f'ferarte-{name}.svg';ET.ElementTree(r).write(p,encoding='utf-8',xml_declaration=True);render(p,1080,1350)
# A compact visual preview with the real grid gaps.
im=Image.new('RGB',(3044,1350),'#0d1114')
for i,name in enumerate(['01-esquerda','02-centro','03-direita']):im.paste(Image.open(OUT/f'ferarte-{name}.png').crop((34,0,1046,1350)),(i*1016,0))
im.resize((1522,675)).save(OUT/'PREVIA-grid.png')
(OUT/'LEIA-ME.txt').write_text('''FERARTE — PAINEL DE TRÊS PUBLICAÇÕES

Arquivos finais: ferarte-01-esquerda.png, ferarte-02-centro.png e ferarte-03-direita.png.
Cada imagem mede 1080 × 1350 px (4:5). Os SVGs são as matrizes vetoriais.
A prévia simula o recorte central 3:4 da grade, com pequenos intervalos.
As margens laterais dos arquivos compensam esse recorte.
Versão alinhada: símbolo e tipografia têm o mesmo centro vertical.
A tipografia original permanece inteira e com seu espaçamento preservado.
A divisão entre os posts centrais passa entre o A e o segundo R.
Substitua os três posts anteriores para manter a mesma escala e composição.

Publique como TRÊS POSTS SEPARADOS, não como carrossel. Preserve o enquadramento 4:5 completo, sem zoom. Na grade, use a prévia centralizada.
Para a ordem cronológica padrão: publique direita (03), centro (02), esquerda (01).
Ao fixar ou reordenar, confira a posição final da esquerda para a direita: 01 / 02 / 03.
Se o aplicativo alterar a ordem de fixação ou o recorte da prévia, ajuste-os no próprio perfil para recompor o painel.
Não publicar o arquivo PREVIA-grid nem o painel completo como um dos três posts.

Carlos Augusto: (24) 98852-5138
Luiz Cláudio “Dedeco”: (24) 98839-7670
Estrada União e Indústria, 13323, Petrópolis, Rio de Janeiro, Brasil, CEP 25740-360
Instagram: @marcenariaferarte
Site: https://marcenariaferarte.com.br/

Legenda sugerida:
Ferarte — carpintaria e marcenaria sob medida desde 1988.
Em Itaipava e Petrópolis, com atendimento também à cidade do Rio de Janeiro.
WhatsApp: Carlos Augusto (24) 98852-5138 | Dedeco (24) 98839-7670.
Estrada União e Indústria, 13323, Petrópolis — RJ, CEP 25740-360.
@marcenariaferarte
Site: marcenariaferarte.com.br

Texto alternativo: descrever em cada post a parte da assinatura Ferarte e os dados que nele aparecem. As três publicações, lado a lado, formam a marca completa.
''')
with zipfile.ZipFile(OUT/'Ferarte_Instagram_3_Posts_Alinhado.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(OUT.iterdir()):
  if p.suffix in ['.png','.svg','.txt']:z.write(p,p.name)
print(OUT)
