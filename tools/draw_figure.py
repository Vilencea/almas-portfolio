"""Draw an original schematic of a Dobsonian telescope for the portfolio."""
from math import cos, sin, radians, hypot
from pathlib import Path
import random
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / 'site' / 'assets'
OUT.mkdir(parents=True, exist_ok=True)
S = 2
im = Image.new('RGB', (640*S, 410*S), '#18342f')
d = ImageDraw.Draw(im)
def pts(c): return [(round(x*S), round(y*S)) for x,y in c]
def line(c, fill, width=1): d.line(pts(c), fill, width=round(width*S), joint='curve')
def poly(c, fill): d.polygon(pts(c), fill)
def circle(x,y,r, ink, outline=None, width=1):
    d.ellipse((int((x-r)*S),int((y-r)*S),int((x+r)*S),int((y+r)*S)), fill=ink,outline=outline,width=round(width*S))
rng=random.Random(17)
for _ in range(105):
    x,y=rng.uniform(7,633),rng.uniform(7,389)
    circle(x,y,rng.choice([.45,.6,.8,1.05]),rng.choice(['#63807b','#9ba99a','#75958a']))
for x,y in [(72,75),(530,150),(546,258),(139,217),(240,65)]:
    line([(x-3,y),(x+3,y)],'#becabb',.65)
    line([(x,y-3),(x,y+3)],'#becabb',.65)
# A drafting plate: ground rules, cast shadow and the low rotating base.
for i in range(3):
    line([(82+i*18,350+i*5),(549-i*18,350+i*5)],['#567266','#49665d','#37594f'][i],.6)
d.ellipse((*pts([(206,326)])[0],*pts([(405,351)])[0]),fill='#112a24')
poly([(222,314),(340,302),(391,322),(274,339)],'#dca563')
poly([(222,314),(274,332),(391,318),(391,327),(275,342),(222,324)],'#af7c42')
poly([(235,310),(342,298),(378,310),(274,326)],'#c9b08b')
poly([(247,304),(253,238),(269,215),(288,221),(313,301),(271,315)],'#a7b5a2')
poly([(270,314),(268,254),(283,233),(306,225),(328,236),(346,303)],'#d1d3b8')
line([(276,304),(276,258),(286,245)],'#839a87',2)
# The optical tube is drawn in longitudinal and transverse coordinates.
dx,dy=145,-155
norm=hypot(dx,dy)
u,v=(dx/norm,dy/norm),(-dy/norm,dx/norm)
def t(a,b): return 272+u[0]*a+v[0]*b,249+u[1]*a+v[1]*b
def strip(a,b,c,e,ink):
    poly([t(a,c),t(b,c),t(b,e),t(a,e)],ink)
strip(-37,194,-33,33,'#dbdfc8')
for lo,hi,ink in [(-33,-27,'#96a997'),(-27,-18,'#b4c2ac'),(-18,-11,'#c8d1b8'),(7,16,'#e3e5cd'),(22,33,'#a8b9a1')]:
    strip(-37,194,lo,hi,ink)
for lo,hi in [(-38,-29),(14,18),(179,185)]:
    strip(lo,hi,-34,34,'#657e70')
    line([t(hi,-32),t(hi,32)],'#f2eacb',1)
def rim(a,p,q,color):
    poly([t(a+q*cos(radians(i)),p*sin(radians(i))) for i in range(360)],color)
rim(193,34,8,'#ebe5c7')
rim(194,29,5.5,'#1d3832')
line([t(54,-31),t(54,-50),t(79,-50)],'#a0af97',4)
strip(55,99,-57,-48,'#ccd3b9')
strip(89,99,-60,-46,'#849a84')
strip(136,152,-42,-30,'#6b8272')
strip(133,155,-49,-41,'#d9b783')
# Near altitude bearing and curved side wall.
circle(291,251,27,'#6f8878','#b0bda7',2)
circle(291,251,21,'#96a991','#d3d2b3',1)
poly([(272,251),(282,266),(300,272),(317,262),(322,248),(335,266),(347,306),(277,320)],'#d8c5a0')
line([(274,254),(283,268),(300,274),(317,265),(324,251)],'#a57d4d',3)
line([(282,311),(336,301)],'#b7a47c',1)
circle(293,251,4,'#c39354','#e1bf84',1)
# A small phase diagram in the margin of the plate.
circle(512,67,18,'#dddfc0')
circle(520,63,16,'#18342f')
for x,y,rx,ry in [(60,48,12,12),(580,48,-12,12),(60,368,12,-12),(580,368,-12,-12)]:
    line([(x+rx,y),(x,y),(x,y+ry)],'#6e8a7c',1)
im.resize((960,615),Image.Resampling.LANCZOS).save(OUT/'dobsonian.webp',quality=88,method=6)
