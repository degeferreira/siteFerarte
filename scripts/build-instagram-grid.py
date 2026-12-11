"""Generate a continuous three-post panel from the original outlined signature."""
from pathlib import Path
import ctypes, xml.etree.ElementTree as ET, zipfile
from copy import deepcopy
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/instagram';OUT.mkdir(parents=True,exist_ok=True)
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
r=el('svg',width=3240,height=1440,viewBox='0 0 3240 1440')
r.append(el('rect',width=3240,height=1440,fill=BG))
text(r,'ITAIPAVA · PETRÓPOLIS · RIO DE JANEIRO',1620,155,38,SUPPORT)
source=ET.parse(ROOT/'static/images/ferarte-logo.svg').getroot()
defs=source.find('{'+NS+'}defs')
groups=source.findall('{'+NS+'}g')
# Treat the three posts as separate safe areas: no letter crosses a tile edge.
# Keep the original outlined glyphs rather than retyping the wordmark.
def piece(items,box,x,y,w):
 v=el('svg',viewBox=' '.join(map(str,box)),x=x,y=y,width=w,height=w*box[3]/box[2])
 v.append(deepcopy(defs))
 for item in items:v.append(deepcopy(item))
 r.append(v)
symbols=[e for e in source if e.tag.endswith('path') and e.get('fill')!='none']
piece(symbols,[66,211,79.4,39.3],170,405,710)
# FER and ARTE have generous margins at the centre/right boundary.
word=list(groups[0]);left=deepcopy(groups[0]);right=deepcopy(groups[0])
for item in list(left):left.remove(item)
for item in list(right):right.remove(item)
for item in word[:3]:left.append(deepcopy(item))
for item in word[3:]:right.append(deepcopy(item))
piece([left],[181,209,76,29],1320,405,684)
piece([right],[259,209,105,29],2220,405,945)
# Keep the supporting line as whole words within each post, away from edges.
text(r,'CARPINTARIA',1662,810,62)
text(r,'& MARCENARIA',2690,810,62)
for x in [150,1230,2310]:r.append(el('line',x1=x,y1=1030,x2=x+780,y2=1030,stroke=SUPPORT,**{'stroke-width':2}))
text(r,'CARLOS AUGUSTO',540,1115,35,SUPPORT);text(r,'(24) 98852-5138',540,1195,62);text(r,'WhatsApp',540,1260,32);text(r,'marcenariaferarte.com.br',540,1360,32,SUPPORT)
text(r,'ESTRADA UNIÃO E INDÚSTRIA, 13323',1620,1115,34)
text(r,'Petrópolis · Rio de Janeiro · Brasil',1620,1170,35)
text(r,'CEP 25740-360',1620,1225,35)
text(r,'@marcenariaferarte',1620,1325,40,SUPPORT)
text(r,'LUIZ CLÁUDIO “DEDECO”',2700,1115,35,SUPPORT);text(r,'(24) 98839-7670',2700,1195,62);text(r,'WhatsApp',2700,1260,32)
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
render(master,3240,1440)
for i,name in enumerate(['01-esquerda','02-centro','03-direita']):
 r.set('width','1080');r.set('height','1440');r.set('viewBox',f'{i*1080} 0 1080 1440');p=OUT/f'ferarte-{name}.svg';ET.ElementTree(r).write(p,encoding='utf-8',xml_declaration=True);render(p,1080,1440)
# A compact visual preview with the real grid gaps.
im=Image.new('RGB',(3256,1440),'#ffffff')
for i,name in enumerate(['01-esquerda','02-centro','03-direita']):im.paste(Image.open(OUT/f'ferarte-{name}.png'),(i*1088,0))
im.resize((1628,720)).save(OUT/'PREVIA-grid.png')
(OUT/'LEIA-ME.txt').write_text('''FERARTE — PAINEL DE TRÊS PUBLICAÇÕES

Arquivos finais: ferarte-01-esquerda.png, ferarte-02-centro.png e ferarte-03-direita.png.
Cada imagem mede 1080 × 1440 px (3:4). Os SVGs são as matrizes vetoriais.
A prévia mostra as três imagens na posição final, com pequenos intervalos.
Versão corrigida: letras e palavras ficam dentro de cada post, sem cortes nas divisões.
Substitua os três posts anteriores para manter a mesma escala e composição.

Publique como TRÊS POSTS SEPARADOS, não como carrossel. Preserve o enquadramento 3:4, sem zoom ou recorte.
Para a ordem cronológica padrão: publique direita (03), centro (02), esquerda (01).
Ao fixar ou reordenar, confira a posição final da esquerda para a direita: 01 / 02 / 03.
Se o aplicativo alterar a ordem de fixação ou o recorte da prévia, ajuste-os no próprio perfil para recompor o painel.
Não publicar o arquivo PREVIA-grid nem o painel completo como um dos três posts.

Carlos Augusto: (24) 98852-5138
Luiz Cláudio “Dedeco”: (24) 98839-7670
Estrada União e Indústria, 13323, Petrópolis, Rio de Janeiro, Brasil, CEP 25740-360
Instagram: @marcenariaferarte
Site planejado: marcenariaferarte.com.br (domínio registrado; ativação em andamento)

Legenda sugerida:
Ferarte — carpintaria e marcenaria sob medida desde 1988.
Em Itaipava e Petrópolis, com atendimento também à cidade do Rio de Janeiro.
WhatsApp: Carlos Augusto (24) 98852-5138 | Dedeco (24) 98839-7670.
Estrada União e Indústria, 13323, Petrópolis — RJ, CEP 25740-360.
@marcenariaferarte
Site: marcenariaferarte.com.br

Texto alternativo: descrever em cada post a parte da assinatura Ferarte e os dados que nele aparecem. As três publicações, lado a lado, formam a marca completa.
''')
with zipfile.ZipFile(OUT/'Ferarte_Instagram_3_Posts.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(OUT.iterdir()):
  if p.suffix in ['.png','.svg','.txt']:z.write(p,p.name)
print(OUT)
