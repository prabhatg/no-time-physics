from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="An isolated wave is exponentially suppressed beyond one third while a tuned prepared relay carries an occupation bit at unit speed."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
from math import exp,log,asinh
O='#af451e'
txt(35,44,'A particle front and a message front can differ',28,b=700)
txt(36,78,'One four-port rule   /   unit edge length and one generation per step',18)
line(565,107,565,473)
txt(36,129,'Transport from a localized source',21,b=700)
txt(36,159,'Probability bound at 128 steps, one particle',16)
txt(590,129,'Message on a prepared edge',21,b=700)
txt(590,159,'Best occupation contrast at unit edge speed',16)
for i in range(5):
    y=392-48*i
    line(95,y,526,y);line(649,y,1081,y)
    txt(82,y+5,['10⁻⁶⁰','10⁻⁴⁵','10⁻³⁰','10⁻¹⁵','1'][i],15,anchor='end')
    txt(637,y+5,['0','.25','.50','.75','1'][i],15,anchor='end')
    txt(649+108*i,419,str(i*8),15,anchor='middle')
def xx(v):return 95+(v-1/3)*431/(1/sqrt(3)-1/3)
for u,t in [(1/3,'⅓'),(.4,'0.40'),(.5,'0.50'),(1/sqrt(3),'1/√3')]:
    txt(xx(u),419,t,16,anchor='middle')
last=None
for i in range(201):
    v=1/3+i*(1/sqrt(3)-1/3)/200;h=sqrt(3)*v
    y=(3*h*h-1)/(1-h*h) if i<200 else 0
    rate=2*(h*asinh(sqrt(max(y,0)))-asinh(sqrt(max(y,0)/3))) if i<200 else log(3)
    here=(xx(v),200+128*rate*3.2/log(10))
    if last:line(*last,*here,C,3)
    last=here
dot(xx(.4),200+128*.123477323*3.2/log(10),C)
txt(110,260,'≤ 1.37 × 10⁻⁷ at 0.40',15,C,700)
txt(307,465,'Projected midpoint speed',17,anchor='middle')
for curve,col in [(lambda n:1,C),(lambda n:(8/9)**(n/2),P),(lambda n:min(1,4/max(1,n)),O)]:
    last=None
    for j in range(33):
        p=(649+432*j/32,392-192*curve(j))
        if last:line(*last,*p,col,3)
        last=p
txt(1076,190,'Tuned, one particle per step',15,C,700,'end')
txt(1068,315,'Phase π/2, full supply',15,P,700,'end')
txt(1068,388,'Tuned, four on average',15,O,700,'end')
txt(860,465,'Number of relay stages',17,anchor='middle')
open('cones.svg','w').write('\n'.join(s+['</svg>'])+'\n')
