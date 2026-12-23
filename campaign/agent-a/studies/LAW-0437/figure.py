from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="Predicted heat deposition versus the copper heat budget."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
from physics import heat,K
def rect(x,y,w,h,c):
 s.append(f'<rect x="{x}" y="{y:.3f}" width="{w}" height="{h:.3f}" fill="{c}"/>')
txt(32,43,'How much heat would gravity records deposit in copper?',27,I,700)
txt(32,78,'Recovered power in pW/kg, assuming 90% thermalization and 99.9% nuclear mass',17)
Y=lambda p:411-p*3.15
X=lambda k:85+130*k
rect(85,Y(15),650,5*3.15,'#ffe4c2')
for k in range(6):
 x=X(k)
 line(x,116,x,411)
 txt(x,438,k,15,I,400,'middle')
for p in (0,15,45,80):
 line(85,Y(p),735,Y(p),P if p==45 else G,1.7)
 txt(66,Y(p)+6,p,16,I,400,'end')
for i in range(100):
 line(round(X(i/20),3),round(Y(heat(K*i/100)*.8991e12),3),round(X((i+1)/20),3),round(Y(heat(K*(i+1)/100)*.8991e12),3),C,3.5)
dot(735,Y(heat(K)*.8991e12),C,6)
txt(760,147,'84.03   Model floor',21,C,700)
txt(760,175,'Specified band only',16)
txt(760,268,'45   Decision threshold',19,P,700)
txt(760,297,'New 16-block experiment',16)
txt(760,365,'10–15   Published estimates',18,'#86420f',700)
txt(760,395,'No calibrated confidence interval',16)
txt(410,480,'Highest included spatial wave number  (10¹¹ per meter)',17,I,400,'middle')
open('gravity.svg','w').write(''.join(s)+'</svg>\n')
