from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="Two separated control settings and a third scan expose a response that cannot remain zero under positive energy."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
from math import atan,exp
O='#a0400e'
txt(34,45,'Testing a third independent positive setting',28,b=700)
txt(35,79,'The first two shifts have opposite signs. A frequency filter probes the third.',18)
line(564,105,564,488)
txt(34,126,'Which pairs must stay isolated?',21,b=700)
txt(34,155,'Each dot represents one scan of the third setting.',15)
def rect(x,y,w,h,c):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
X=lambda t:278+43*t
Y=lambda t:317-32*t
for x,y in [(-4,4),(1,-1)]:
 rect(X(x),Y(y),129,96,'#d7edea')
line(X(-4.4),Y(0),X(4.4),Y(0),I)
line(X(0),Y(-4.4),X(0),Y(4.4),I)
for t in [-4,-1,1,4]:
 txt(X(t),Y(0)+18,str(t),13,anchor='middle')
 txt(X(0)-10,Y(t)+4,str(t),13,anchor='end')
for t in [1+i/8 for i in range(25)]:
 for u in [t,-t]:dot(X(u),Y(-4/u),C,3.3)
txt(480,Y(0)+5,'x',17,b=700)
txt(X(0)+10,186,'y',17,b=700)
txt(320,227,'Scan along',15)
txt(320,251,'y = −4/x',18,C,700)
txt(77,397,'50 pairs',17,C,700)
txt(77,418,'in shaded regions',15)
txt(600,126,'How large must a response be?',21,b=700)
txt(600,155,'Lower bound before the time cutoff and grid losses',15)
for j in range(5):
 y=421-55*j
 line(656,y,1092,y);txt(645,y+6,'%.1f'%(j/10),14,anchor='end')
for j in range(6):
 x=656+87*j
 txt(x,445,'%.1f'%(j/10),14,anchor='middle')
h=1-4*atan(.5)/pi
last=None
for j in range(101):
 v=j/200;x=656+870*v;y=421-550*.4*exp(-2*v/h)
 if last:line(*last,x,y,P,3)
 last=x,y
y=421-550*.4*exp(-.2/h)
line(743,421,743,y,P);dot(743,y,P)
txt(766,y-12,'0.245 at E = 0.1',16,P,700)
txt(871,480,'Filtered mean frequency E, band mass 0.4',15,anchor='middle')
open('settings.svg','w').write('\n'.join(s+['</svg>'])+'\n')
