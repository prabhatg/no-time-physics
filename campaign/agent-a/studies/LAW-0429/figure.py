from math import sqrt,pi,sin,cos
from pairs import *
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="Several geometries have the same minimum energy. Pairs can resolve them while single particles remain confined."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
txt(40,44,'Equal ground energy, different reach',28,b=700)
txt(40,77,'Each site has 16 neighbors. A single particle stays within one hop in every example.',19)
line(558,111,558,478)
txt(40,138,'Sites within six hops',21,b=700)
txt(40,166,'Count from the same launch index',16)
for i,(name,val) in enumerate([('Cells',32),('Line',158),('Plane',458),('Space',1118),('Mixed',2048)]):
 y=201+47*i
 txt(42,y+17,name,16)
 line(126,y+10,444,y+10,G,18)
 line(126,y+10,126+318*val/2048,y+10,C,18)
 txt(520,y+17,f'{val:,}',17,I,700,'end')
txt(40,454,'2,048 sites per example except the plane (2,304).',15)
txt(40,477,'Mixed uses one sample of permuted links.',15)
txt(596,138,'Detection together on a different left site',20,b=700)
txt(596,166,'32-site cell at Jt/ℏ = 1',16)
for i in range(5):
 y=405-51*i
 line(652,y,1094,y)
 txt(642,y+5,str(i*3)+'%',15,I,400,'end')
A=abs(cells(32).toarray())
q=[]
for j in range(121):
 u=j/10
 a=exact(A,u,.1,1.)[0]
 p=float(sum(abs(a[1:16])**2))
 x=652+442*j/120
 y=405-p*1700
 q.append((round(x,3),round(y,3)))
 if j%20==0:txt(x,430,str(j//10),15,I,400,'middle')
for a,b in zip(q,q[1:]):line(*a,*b,P,3)
dot(*q[80],C,6)
txt(969,212,'11.01%',17,C,700)
txt(873,471,'Attraction strength / J',16,I,400,'middle')
open('geometry.svg','w').write('\n'.join(s+['</svg>'])+'\n')
