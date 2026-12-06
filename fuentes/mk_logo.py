"""Genera los logos de Óptica Salta (logo_menu.png cuadrado azul noche y logo_ticket.png en negro sobre blanco para la térmica)."""
import os,glob
from PIL import Image,ImageDraw,ImageFont
here=os.path.dirname(os.path.abspath(__file__))
def find(*pats):
    for p in pats:
        g=glob.glob(p)
        if g:return g[0]
    return None
SAN=find('/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans*.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/**/*.ttf')
def font(n):
    f=ImageFont.truetype(SAN,n)
    try:f.set_variation_by_axes([14,700])
    except Exception:pass
    return f
N=400;S=4;im=Image.new('RGBA',(N*S,N*S),(0,0,0,0));d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,N*S-1,N*S-1),radius=86*S,fill='#10284A')
# anteojos redondos
w=14*S
for cx in (128,272):
    d.ellipse(((cx-66)*S,(150-66)*S,(cx+66)*S,(150+66)*S),outline='#FFFFFF',width=w)
d.arc((176*S,118*S,224*S,166*S),200,340,fill='#FFFFFF',width=w)
d.ellipse((92*S,112*S,124*S,144*S),fill='#5BB8E8')
f=font(78*S);t='ÓPTICA';bb=d.textbbox((0,0),t,font=f);d.text(((N*S-(bb[2]-bb[0]))/2-bb[0],262*S),t,font=f,fill='#FFFFFF')
d.rounded_rectangle((150*S,362*S,250*S,370*S),radius=4*S,fill='#5BB8E8')
im=im.resize((N,N),Image.LANCZOS);im.save(os.path.join(here,'logo_menu.png'),optimize=True)
T=Image.new('RGB',(432,214),'white');d=ImageDraw.Draw(T)
for cx in (176,256):d.ellipse((cx-34,30,cx+34,98),outline='black',width=7)
d.arc((198,46,234,82),200,340,fill='black',width=7)
f1=font(44);f2=font(20)
for txt,fn,y in [('ÓPTICA SALTA',f1,112),('anteojos · cristales · contacto',f2,170)]:
    bb=d.textbbox((0,0),txt,font=fn);d.text(((432-(bb[2]-bb[0]))/2-bb[0],y),txt,font=fn,fill='black')
T.save(os.path.join(here,'logo_ticket.png'),optimize=True)
print('logos ok',SAN)
