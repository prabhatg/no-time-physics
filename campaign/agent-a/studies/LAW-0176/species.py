from fractions import Fraction as F
from math import pi
import numpy as np
import sympy as sy
from scipy.special import exp1
A=sy.Matrix([[1,1,-4],[1,3,12],[2,11,124]])
print('det',A.det(),'inverse',A.inv())
def counters(g,s,w):
    S=4+s
    Y=15*g+w
    V=12
    return (S+Y-4*V,F(S+3*Y+12*V,120),F(2*S+11*Y+124*V,720),F(S,72))
for g in range(3,9):
    h=40-5*g
    print('generation,h,W,c,a,R²,b0,b1',g,h,*counters(g,2*h,h),11-F(4*g,3),102-F(76*g,3))
for N in (74,75):
    for w in (0,25,N):
        print('s,w,W,c,a,R²',N-w,w,*counters(3,N-w,w))
print('one percent target',.99*24*pi,1.01*24*pi)
print('T, active modes, projected W, missing net, integer additions within one percent')
rows=[tuple(map(int,s.split()[:5])) for s in open('paths.dat')]
for T in (20,30,40):
    m=np.array([sum(r[4]//2 for r in rows if r[:2]==(T,j)) for j in range(32)])
    i=m.mean()/(pi*T*T)
    vg=2-6*i*exp1(1/(2*pi))
    total=49+12*vg
    print(T,m.sum(),'%.7f %.7f'%(total,24*pi-total),[j for j in range(100) if abs((total+j)/(24*pi)-1)<=.01])
print('count shifts at fixed W',F(2,120),F(9,720))
