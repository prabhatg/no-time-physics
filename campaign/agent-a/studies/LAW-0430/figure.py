from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="The apparent dimension rises with size, and more spacelike pairs pass inclusion at higher boosts."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
from math import comb, log2, exp
import numpy as np
rng=np.random.default_rng(43012)
txt(36,46,'When can a growing record mislead us?',29,b=700)
txt(36,80,'Two tests of the model   /   simulated histories and analytic probabilities',18)
line(564,105,564,478)
txt(36,134,'A small tree can look three-dimensional',21,b=700)
txt(36,163,'Mean doubling exponent  •  split probability 5%',16)
txt(595,134,'A finite record can hide separation',21,b=700)
txt(595,163,'False inclusion  •  fixed spacelike length, ρℓ = 16',16)
for j in range(6):
 y=404-40*j
 line(76,y,515,y);line(659,y,1088,y)
 txt(64,y+6,str(2*j),14,anchor='end')
 txt(647,y+6,str(20*j)+'%',14,anchor='end')
def grid(r):return sum(2**k*comb(3,k)*comb(r,k) for k in range(4))
N=np.ones(20000,dtype=np.int64)
B=N.copy();A={};last=None
for j in range(1,289):
 N+=rng.binomial(N,.05);B+=N
 if j%12==0 and j<=144:A[j]=B.copy()
 if j%24:continue
 r=j//2;x=76+439*r/144
 y=404-20*np.log2(B/A[r]).mean()
 z=404-20*log2(grid(2*r)/grid(r))
 if last:
    X,Y,Z=last
    line(X,Y,x,y,C,3);line(X,Z,x,z,P,3)
 dot(x,y,C,4);last=x,y,z
 if r%24==0:txt(x,427,str(r),14,anchor='middle')
txt(403,233,'tree',17,C,700)
txt(365,369,'cubic grid',17,P,700)
txt(292,469,'Graph radius R',17,anchor='middle')
last=None
for j in range(301):
 u=1+j/100;x=659+429*j/300
 p=exp(-8/(u*(u**2+1)));y=404-200*p
 if last:line(*last,x,y,P,3)
 last=x,y
 if j%100==0:txt(x,427,str(int(u)),14,anchor='middle')
 if j in (0,100,300):
    dot(x,y,P,5)
    txt(x+(11 if j<300 else -8),y+(26 if j==100 else -14),'%.1f%%'%(p*100),16,P,700,'start' if j<300 else 'end')
txt(869,469,'Boost factor u',17,anchor='middle')
open('records.svg','w').write('\n'.join(s+['</svg>'])+'\n')
