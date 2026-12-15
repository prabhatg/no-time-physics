from fractions import Fraction as F
from math import comb
from pathlib import Path
from z3 import *
# Recompute by integrating v and τ first, then binomially in r²/(1-u²).
def moment(n,p,q):
    # ∫ dV/π dτ τ^n (r_perp^2)^p u^(2q)
    coef=F(1,(n+1)*(n+2))
    radial=sum(F((-1)**j*comb(n+2,j),j+p+1) for j in range(n+3))
    axial=sum(F(2*(-1)**j*comb(p+1,j),2*(j+q)+1) for j in range(p+2))
    return coef*radial*axial
a,b,c=moment(2,0,0),moment(4,1,0)/12,moment(4,0,1)/12
e=b+c
s=F(1,10)-15*e/a
t=F(1,5)-15*b/a
rows=Path('continuum.log').read_text().splitlines()
assert list(map(F,rows[0].split()))==[a,e,b,e/b]==[F(1,45),F(1,6300),F(1,18900),3]
assert list(map(F,rows[1].split()[-2:]))==[-e/a,-b/a]
assert list(map(F,rows[2].split()[-3:]))==[s,t,s/t]==[-F(1,140),F(23,140),-F(1,23)]
def prove(name,*hs,expected=unsat):
    m=SolverFor('QF_NRA');m.set(timeout=10000)
    m.add(*hs)
    v=m.check()
    print(name,v)
    assert v==expected
x,y,z,a,b,c,d,h,w,t,r,e,s=Reals('x y z a b c d h w t r e s')
prove('same difference',a-b==c-d,a+d!=b+c)
prove('pure gradient',a+b+c+d==0,a+(x-y)+b+(y-z)+c+(z-t)+d+(t-x)!=0)
prove('trace test',b>=0,a<=b,a>=-b,x*a>If(x>=0,x,-x)*b)
prove('curvature contradiction',a>0,b>=0,c>=0,h>0,(b+c)*h<a,y>=a*h-b*h*h,y<=c*h*h)
prove('lapse',a>0,a!=1,e>0,t>0,h>0,e*t==h,a*e*t==h)
prove('SJ oscillator inverse',w>0,x>0,y>0,r>0,x*r*r==y,t*w==2*x*r,4*h*r==w*(r*r+1),2*h*t!=x+y)
prove('stress contact',140*x==1,420*y==1,Or(140*(1/RealVal(10)-15*x)!=-1,140*(1/RealVal(5)-15*y)!=23))
prove('equal variance free mass witness',x==1,y==2,t==1,h==1,2*x*t==2,2*y*h==4,expected=sat)
