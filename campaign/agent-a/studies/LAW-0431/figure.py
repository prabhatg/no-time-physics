from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="The spatial exponent converges to three at four ports. The two return probabilities merge under permanent route marking."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
from math import comb,log2
from fractions import Fraction
def ball(m,r):
 return sum(comb(m-1,j)**2*comb(r+m-1-j,m-1) for j in range(m))
txt(38,46,'What fusion builds and what route records erase',28,b=700)
txt(38,79,'Exact predictions for a family of growing graphs and a four-step wave test',18)
line(563,110,563,478)
txt(37,132,'Dimension of a spatial layer',22,b=700)
txt(37,160,'Volume exponent between radii R and 2R',16)
txt(599,132,'Return to the launch position',22,b=700)
txt(599,160,'Equal route overlap v at each marked step',16)
warm='#ab4d18'
for j in range(6):
 y=398-41*j
 line(655,y,1083,y)
 txt(644,y+5,str(10*j)+'%',14,anchor='end')
 txt(655+85.6*j,422,'%g'%(j*.2),15,anchor='middle')
for j in range(2,5):
 y=398-84*(j-1.75)
 line(70,y,520,y);txt(59,y+6,str(j),16,anchor='end')
for m,col in [(3,P),(4,C),(5,warm)]:
 last=None
 for j in range(9):
    r=4<<j
    x=75+55*j
    y=398-84*(log2(ball(m,2*r)/ball(m,r))-1.75)
    if last:line(*last,x,y,col,3)
    dot(x,y,col,4);last=x,y
    if m==3:txt(x,422,str(r),14,anchor='middle')
 txt(446,y-13,str(m)+' ports',16,col,700)
txt(292,467,'Radius R in neighbor transfers',16,anchor='middle')
for col,b in [(C,2),(P,-1)]:
 last=None
 for i in range(101):
    v=i/100
    x=655+428*v;y=398-410*(2+b*v*v)/9
    if last:line(*last,x,y,col,3)
    last=x,y
 dot(x,y,col,5)
dot(655,398-410*2/9,I)
txt(666,288,'2/9',16,I,700)
txt(908,211,'Aligned    4/9',16,C,700)
txt(892,377,'Phase shift    1/9',16,P,700)
txt(655,467,'Route recorded',16)
txt(1083,467,'Coherent',16,anchor='end')
open('fusion.svg','w').write('\n'.join(s+['</svg>'])+'\n')
