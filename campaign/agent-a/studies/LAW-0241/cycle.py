import numpy as np
from math import pi,log,exp,sqrt,sin,cos
import z3 as z
def show(label,*v):print(label,*('%.10g'%x for x in v))
def test(label,*constraints,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*constraints)
    r=s.check()
    print(label,r)
    assert r==expect
x,y,u,v,a,b,c,d,g,h,n,m,j= z.Reals('x y u v a b c d g h n m j')
test('PSD pair',x>=0,y>=0,u*u<=x*y,2*u>x+y)
test('exact reference with positive advantage',a>0,b>0,x>=0,y>=0,a*x+b*y==0,x+y>0)
test('weighted endpoints',c*c+d*d==1,(d*x+c*y)**2>x*x+y*y)
test('information with leakage',c*c+d*d==1,c>0,d>0,x>0,y>0,c*x+d*y>0,expect=z.sat)
test('nonuniform record law',x==z.Q(1,2),y==z.Q(1,4),x**2!=((x+y)**2+(x-y)**2)/2,expect=z.sat)
test('same two point but distinct triplet',a>0,b>0,c>0,d>0,2*a*a+2*b*b==1,
     c*c+d*d==1, (c*d)**3*a*a/4==0)
test('reset energy',x+y==u+v,x>=0,y>=0,x-u!=v-y)
test('finite homogeneous sink steady',u>0,v>0,d>=0,d+u*v==d)
test('horizon capacity with replacement',n==100,m==1,j==100,n<=m*j,n>m,expect=z.sat)
test('pressureless transfer accelerates',x>=0,y>=0,u>=0,x+y+u+3*(v+y/3)<0,v>=0)
test('H cutoff tracks dust',a>0,a<1,h>0,a*h*(1+g)==a*h,g!=0)
# check the two site matching independently on the open links
def panel(r,lo,hi):
    x,w=np.polynomial.legendre.leggauss(96)
    k=lo+(hi-lo)*(x+1)/2
    e=np.exp(1j*k)
    T=4*r*r*np.sin(k)**2/((1-r*r)**2+4*r*r*np.sin(k)**2)
    for a,p in zip(e,T):
        # left wave e^ikj + B e^-ikj, right wave D e^ikj.
        B,D=np.linalg.solve(np.array([[1/a,-r*a],[-r,1]],complex),[-a,r])
        assert abs(abs(D)**2-p)<1e-10 and abs(abs(B)**2+p-1)<1e-10
    return min(T),float(r==1) if r in (0,1) else w@T/2,w@((1-T)*2*k)/2
sl=+(1+1/sqrt(5))/2*sin(pi*sqrt(21))/(sqrt(21)/2)
success=(1+sl*sin(pi/3))/2
for r,lo,hi in [(1,1/3,2/3),(.92,1/3,2/3),(.92,1/12,1/6),(0,1/3,2/3)]:
    _,t,recoil=panel(r,lo*pi,hi*pi)
    show('r low/pi T correct error return mean quasi-kick',r,lo,t,t*success,t*(1-success),1-t,recoil)
# output memory reset with initially cold Gibbs spins plus a finite energy weight
p=.001
gap=log((1-p)/p)
# evaluate exact four input cases, degenerate fair data and thermal auxiliary
work=clean=0
for bit in [0,1]:
    for b,prob in [(0,1-p),(1,p)]:
        w0=256
        w1=w0+b-bit
        assert w0+b==w1+bit and 0<=w1<=512
        work+=prob*(w0-w1)*gap/2
        clean+=prob*(1-b)/2
S=-p*log(p)-(1-p)*log(1-p)
assert work>=log(2)-S
T=panel(.92,pi/3,2*pi/3)[1]
show('clean gap work/T Landauer/T ratio',clean,gap,work,log(2)-S,work/(log(2)-S))
show('T finite no retry correct wrong reflected no blank',T,T*clean*success,T*clean*(1-success),clean*(1-T),1-clean)
show('P all 256 blank, all transmitted and all correct',(clean)**256,(clean*T)**256,(clean*T*success)**256)
# cosmological saturation diagnostic
M=2.435e27
H=67.4e3/3.085677581491367e22*6.582119569e-16
S=8*pi**2*M*M/H**2
V=4*pi/(3*H**3)
Tc=H/(2*pi)
R=S*H/(V*log(2))
rho=3*M*M*H**2
assert abs(Tc*S/(V*rho)-1)<1.e-12
show('H S V T rho R ratio R^1/4',H,S,V,Tc,rho,R,R/rho,R**.25)
show('R at 1pct ring tick, ratio thermal white cap, Planck fraction',R*log(2)/(20000*log(3)),2.775132948e19/R,R/M**4)
show('steady heat critical if entire capacity reset each H, Planck mean marks rms',Tc*R*log(2)/H,3.314e-11*sqrt(R/M**4))
