# Genera src/assets/projects/graphext-1-mockup.webp a partir de capturas reales
# de data-integration/. Uso: python3 scripts/mockups/graphext-1.py salida.png  (requiere Pillow)
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import os
R=os.path.join(os.path.dirname(__file__),'..','..','src','assets','projects')+'/'
S=2  # supersample-free; work at final res
W,H=2400,1800

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
# background: soft cool gradient
bg=Image.new('RGB',(W,H))
top,bot=(244,245,250),(226,230,243)
d=ImageDraw.Draw(bg)
for y in range(H): d.line([(0,y),(W,y)],fill=lerp(top,bot,y/H))
# brand glows
def glow(img,box,color,alpha,blur):
    layer=Image.new('RGBA',img.size,(0,0,0,0))
    ImageDraw.Draw(layer).ellipse(box,fill=color+(alpha,))
    layer=layer.filter(ImageFilter.GaussianBlur(blur))
    img.paste(layer,(0,0),layer)
glow(bg,(1000,500,2600,1700),(39,72,255),95,280)
glow(bg,(-200,1000,1200,2100),(39,72,255),45,300)
bg=bg.convert('RGBA')

def rounded(im,r):
    m=Image.new('L',im.size,0)
    ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=255)
    im=im.convert('RGBA'); im.putalpha(m); return im

def shadow(canvas,box,r,offset,blur,alpha,color=(16,22,60)):
    layer=Image.new('RGBA',canvas.size,(0,0,0,0))
    x0,y0,x1,y1=box
    ImageDraw.Draw(layer).rounded_rectangle((x0,y0+offset,x1,y1+offset),r,fill=color+(alpha,))
    layer=layer.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(canvas,layer)

def window(canvas,im,pos,width,r=26,border=(255,255,255,40)):
    h=round(im.height*width/im.width)
    im=im.convert('RGB').resize((width,h),Image.LANCZOS)
    x,y=pos
    canvas=shadow(canvas,(x,y,x+width,y+h),r,60,90,120)
    canvas=shadow(canvas,(x,y,x+width,y+h),r,14,22,70)
    w=rounded(im,r)
    canvas.alpha_composite(w,(x,y))
    o=Image.new('RGBA',canvas.size,(0,0,0,0))
    ImageDraw.Draw(o).rounded_rectangle((x,y,x+width-1,y+h-1),r,outline=border,width=2)
    return Image.alpha_composite(canvas,o),(x,y,x+width,y+h)

back=Image.open(R+'data-integration/project-created.webp')
front=Image.open(R+'data-integration/connections-1.webp').crop((341,262,1957,1196))

c=bg
c,bb=window(c,back,(760,170),1460)
# dim back window slightly for depth
c,fb=window(c,front,(180,640),1500)

def chip(canvas,logo,center,size=168,pad=0.26):
    cx,cy=center; x0,y0=cx-size//2,cy-size//2
    canvas=shadow(canvas,(x0,y0,x0+size,y0+size),40,30,40,80)
    card=Image.new('RGBA',(size,size),(255,255,255,255))
    card=rounded(card,40)
    lg=logo.convert('RGBA'); inner=int(size*(1-2*pad))
    lg.thumbnail((inner,inner),Image.LANCZOS)
    card.alpha_composite(lg,((size-lg.width)//2,(size-lg.height)//2))
    canvas.alpha_composite(card,(x0,y0))
    return canvas

L=R+'data-integration/logos/'
c=chip(c,Image.open(L+'snowflake.webp'),(1700,1580),size=176)
c=chip(c,Image.open(L+'bigquery.webp'),(2215,1010),size=148)
c=chip(c,Image.open(L+'databricks.webp'),(640,300),size=148)
c.convert('RGB').save(sys.argv[1],quality=92)
