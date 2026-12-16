# Genera src/assets/projects/graphext-1-mockup.webp: la pantalla original de Graphext
# (Add Data From) dentro de un monitor sobre una mesa, dibujado con Pillow.
# Uso: git show 69c11e4:src/assets/projects/graphext-1.webp > old.webp
#      python3 scripts/mockups/graphext-1.py old.webp salida.png
import sys, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
random.seed(7)
K=2                      # supersampling
W,H=2400*K,1800*K
def s(*v): return tuple(int(x*K) for x in v)
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(len(a)))

old=Image.open(sys.argv[1]).convert('RGB')
scr=old.crop((562,466,1826,1294))
ImageDraw.Draw(scr).rectangle((1122-562,0,1278-562,495-466),fill=(31,33,39))  # tapa el notch

def vgrad(size,c0,c1):
    w,h=size; g=Image.new('RGB',(1,h))
    for y in range(h): g.putpixel((0,y),lerp(c0,c1,y/(h-1)))
    return g.resize((w,h))
def hgrad(size,c0,c1):
    return vgrad((size[1],size[0]),c0,c1).rotate(90,expand=True).transpose(Image.FLIP_TOP_BOTTOM)
def blur_layer(draw_fn,radius,size=(W,H)):
    L=Image.new('RGBA',size,(0,0,0,0)); draw_fn(ImageDraw.Draw(L)); return L.filter(ImageFilter.GaussianBlur(radius*K))

DESK=1420
# ---- pared
c=vgrad((W,H),(186,178,169),(150,142,134)).convert('RGBA')
# luz cálida desde la izquierda y viñeta
c.alpha_composite(blur_layer(lambda d:d.ellipse(s(-600,-500,1500,1500),fill=(255,236,214,70)),260))
c.alpha_composite(blur_layer(lambda d:d.rectangle(s(1900,0,2400,1800),fill=(40,32,28,70)),260))
# haces de luz de ventana en diagonal
def shafts(d):
    for x0 in (180,520):
        d.polygon(s(x0,0, x0+220,0, x0+760,DESK, x0+540,DESK),fill=(255,244,228,34))
c.alpha_composite(blur_layer(shafts,18))
# juntas de los paneles
d=ImageDraw.Draw(c)
for x in (470,1980):
    d.line(s(x,0,x,DESK),fill=(120,112,104,255),width=2*K)
    d.line(s(x+2,0,x+2,DESK),fill=(205,198,190,140),width=1*K)

# ---- mesa
desk=vgrad((W,H-DESK*K),(222,198,168),(196,168,134)).convert('RGBA')
g=Image.new('RGBA',desk.size,(0,0,0,0)); gd=ImageDraw.Draw(g)
for _ in range(420):
    y=random.randint(0,desk.height); x=random.randint(-400*K,W); l=random.randint(300,1400)*K
    col=random.choice([(150,112,74,26),(255,240,220,22)])
    gd.line((x,y,x+l,y+random.randint(-3,3)*K),fill=col,width=random.randint(1,3)*K)
desk.alpha_composite(g.filter(ImageFilter.GaussianBlur(1.2*K)))
c.alpha_composite(desk,(0,DESK*K))
c.alpha_composite(blur_layer(lambda d:d.ellipse(s(-500,DESK-200,1400,DESK+500),fill=(255,240,220,60)),200))
# sombra de contacto pared/mesa y canto
c.alpha_composite(blur_layer(lambda d:d.rectangle(s(0,DESK-40,2400,DESK),fill=(60,48,40,90)),14))
ImageDraw.Draw(c).line(s(0,DESK,2400,DESK),fill=(236,216,190,255),width=2*K)

# ---- monitor
SW=1420; SH=round(SW*scr.height/scr.width)
sx0,sy0=560,250
bez=20; rim=9
fx0,fy0,fx1,fy1=sx0-bez-rim,sy0-bez-rim,sx0+SW+bez+rim,sy0+SH+bez+rim
cx=(fx0+fx1)//2
# brazo y base
base=(cx-230,DESK+60,cx+230,DESK+96)
c.alpha_composite(blur_layer(lambda d:d.ellipse(s(base[0]-60,base[1]-10,base[2]+120,base[3]+40),fill=(70,50,35,150)),22))
c.alpha_composite(blur_layer(lambda d:d.polygon(s(fx1+30,fy0+60,fx1+140,fy0+130,fx1+140,fy1+120,fx1+30,fy1+40),fill=(60,48,40,110)),60))
arm=Image.new('RGBA',(W,H),(0,0,0,0)); ad=ImageDraw.Draw(arm)
ad.polygon(s(cx-120,fy1-40, cx+120,fy1-40, cx+135,base[1]+8, cx-135,base[1]+8),fill=(255,255,255,255))
armfill=hgrad((W,H),(150,152,156),(226,228,231)); am=arm.split()[3]
c.paste(armfill,(0,0),am)
# sombra del monitor sobre el brazo
c.alpha_composite(blur_layer(lambda d:d.rectangle(s(cx-150,fy1-40,cx+150,fy1+50),fill=(30,30,34,120)),20))
basel=Image.new('L',(W,H),0); ImageDraw.Draw(basel).rounded_rectangle(s(*base),radius=24*K,fill=255)
c.paste(vgrad((W,H),(238,239,241),(170,172,176)),(0,0),basel)
ImageDraw.Draw(c).line(s(base[0]+30,base[1]+2,base[2]-30,base[1]+2),fill=(255,255,255,220),width=2*K)
# sombra del cuerpo sobre la pared (luz desde la izquierda)
c.alpha_composite(blur_layer(lambda d:d.rounded_rectangle(s(fx0+70,fy0+50,fx1+70,fy1+60),radius=40*K,fill=(45,36,30,120)),55))
# marco de aluminio
fr=Image.new('L',(W,H),0); ImageDraw.Draw(fr).rounded_rectangle(s(fx0,fy0,fx1,fy1),radius=30*K,fill=255)
c.paste(hgrad((W,H),(205,207,211),(150,152,157)),(0,0),fr)
bz=Image.new('L',(W,H),0); ImageDraw.Draw(bz).rounded_rectangle(s(fx0+rim,fy0+rim,fx1-rim,fy1-rim),radius=22*K,fill=255)
c.paste((12,12,14),(0,0),bz)
# pantalla
sc=scr.resize(s(SW,SH),Image.LANCZOS)
c.paste(sc,s(sx0,sy0))
# reflejo sutil
gl=Image.new('RGBA',(W,H),(0,0,0,0))
ImageDraw.Draw(gl).polygon(s(sx0,sy0, sx0+700,sy0, sx0+260,sy0+SH, sx0,sy0+SH),fill=(255,255,255,14))
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle(s(sx0,sy0,sx0+SW,sy0+SH),fill=255)
gl.putalpha(ImageChops.multiply(gl.split()[3],m))
c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40*K)))
# brillo del canto superior
ImageDraw.Draw(c).line(s(fx0+30,fy0+1,fx1-30,fy0+1),fill=(245,246,248,255),width=2*K)

# ---- libros apilados con una esfera de cerámica a la izquierda
bx=150
c.alpha_composite(blur_layer(lambda d:d.rectangle(s(bx-10,DESK+40,bx+520,DESK+100),fill=(70,50,35,130)),24))
y=DESK+80
for w_,h_,col,off in ((460,64,(58,66,84),0),(420,52,(196,92,64),24),(380,46,(232,226,214),12)):
    d=ImageDraw.Draw(c)
    d.rounded_rectangle(s(bx+off,y-h_,bx+off+w_,y),radius=6*K,fill=col+(255,))
    # páginas en el canto
    d.rectangle(s(bx+off+w_-16,y-h_+8,bx+off+w_-4,y-8),fill=(246,242,232,255))
    d.line(s(bx+off+8,y-h_+2,bx+off+w_-20,y-h_+2),fill=tuple(min(255,v+40) for v in col)+(255,),width=2*K)
    y-=h_
# esfera
r=95; ex=bx+230
c.alpha_composite(blur_layer(lambda d:d.ellipse(s(ex-r+30,y-24,ex+r+60,y+12),fill=(60,40,30,150)),14))
sp=Image.new('L',(W,H),0); ImageDraw.Draw(sp).ellipse(s(ex-r,y-2*r+6,ex+r,y+6),fill=255)
c.paste(hgrad((W,H),(246,240,232),(170,160,150)),(0,0),sp)
c.alpha_composite(blur_layer(lambda d:d.ellipse(s(ex-r+30,y-2*r+30,ex-10,y-2*r+110),fill=(255,255,255,120)),20))

# ---- teclado en primer plano
kx0,kx1,ky0=820,1820,1660
kb=Image.new('RGBA',(W,H),(0,0,0,0)); kd=ImageDraw.Draw(kb)
c.alpha_composite(blur_layer(lambda d:d.polygon(s(kx0+10,ky0+30,kx1+30,ky0+30,kx1+90,1800,kx0-60,1800),fill=(70,50,35,120)),16))
kd.polygon(s(kx0,ky0,kx1,ky0,kx1+50,1800,kx0-50,1800),fill=(255,255,255,255))
c.paste(vgrad((W,H),(214,216,219),(236,237,239)),(0,0),kb.split()[3])
kd=ImageDraw.Draw(c)
rows=4

for r in range(rows):
    yA=ky0+16+r*36; yB=yA+28
    t=(yA-ky0)/140
    l=kx0+18-50*t; rr=kx1-18+50*t
    n=18; kw=(rr-l)/n
    for i in range(n):
        kd.rounded_rectangle(s(l+i*kw+4,yA,l+(i+1)*kw-4,yB),radius=4*K,fill=(246,246,247,255),outline=(196,198,202,255),width=1*K)
ImageDraw.Draw(c).line(s(kx0,ky0,kx1,ky0),fill=(250,250,251,255),width=2*K)

out=c.convert('RGB').resize((2400,1800),Image.LANCZOS)
out.save(sys.argv[2])
