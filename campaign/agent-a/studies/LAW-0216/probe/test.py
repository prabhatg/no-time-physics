from flint import arb as A,ctx
import z3 as z
import numpy as np
from scipy.special import roots_legendre,j0,j1

ctx.prec=180
pi=A.pi()
B=8*A(2).log()/3
print('continuum upper ratio, ±5% detuning cap, SU(3) symmetric cap')
eps=A(49)/192
cap=eps/(1-eps)
detuned=(eps+A(1)/19)/(1-eps)
print(*(v.str(12) for v in (cap,detuned,(1+2*cap)/3)))
assert cap<A('.35') and detuned<A('.42')
for name,m3 in [('tower photon floor',1/(12*B)),('unit',A(1))]:
    lo=4*pi/3/8**3/12 * (7*m3/(64*pi))**2
    print('early window lower bound',name,lo.str(12))
    assert lo>A('1.6e-9')
three=A(1)/64-((1+A(1)/400)**3-1)
print('three-hop lower bound per cubed null mass',three.str(12))
assert three>A('.008')

def solve(tag,expected,*conds):
    q=z.Solver()
    q.add(*conds)
    answer=q.check()
    assert answer==expected
    print(tag,answer)

t,u,a,b,s=z.Reals('t u a b s')
first=t*t-a
second=(u-t)**2-b
window=[4*t>=1,3*t<=1,16*u>=15,16*u<=17,64*a<=1,a>=0,256*b<=9,b>=0]
solve('null or common-unit steps hit early patch',z.unsat,*window,s>0,
      z.Or(first==0,first==s),z.Or(second==0,second==s))
# At X=(1,0) the midpoint lies in the null plus common-unit model.
solve('midpoint control',z.sat,t==z.Q(1,2),u==1,a==0,b==0,s>0,first==s,second==s)
solve('arbitrary timelike step lengths hit early patch',z.sat,*window,t==z.Q(1,4),
      u==1,a==0,b==0,first==s,second==9*s)
A1,B1,C1,x,y=z.Reals('A1 B1 C1 x y')
solve('angular cap fails pair imbalance',z.unsat,A1>=z.Q(1,2),A1<=1,
      B1>=z.Q(1,2),B1<=1,C1>=z.Q(1,2),C1<=1,x<z.Q(-1,2),x>=-1,
      y>z.Q(7,8),y<=1,2*B1*(A1*(1-x)-C1*(1-y))<=z.Q(1,2))

def unit(N,q):
    x,w=roots_legendre(N)
    t=(x+1)/4
    v=(x+1)/2
    z=t[:,None]*v[None,:]
    def h(y):
        a=np.sqrt(y)
        return j1(a)/a
    nn=np.sinc(q)
    cross=-4*np.sum(w/4*t*h(1-2*t)*np.sinc(2*q*t))
    tt=4*np.sum(w[:,None]/4*w[None,:]/2*t[:,None]*z**2*np.sinc(2*q*z)
             *h(t[:,None]**2-z*z)*h((1-t[:,None])**2-z*z))
    return np.array([nn,cross,tt])
for N in [12,24,48]:
    base=unit(N,0).sum()
    assert abs(base-j0(1))<1e-12
    for q in (0,.95,1,1.05,2):
        result=unit(N,q)
        ratio=result.sum()/base
        print('order, phase/pi, NN mixed TT, normalized',N,q,
              *('%.9f'%v for v in (*result,ratio)))
        if q==1:assert abs(ratio)<.35
        elif q>0:assert abs(ratio)<.42
# Signed alternate path ensemble with the same first harmonic using two symmetric bins
R=unit(48,1).sum()/unit(48,0).sum()
b=(1-R)/2
assert 0<b<1 and abs((1-b)+b*np.cos(np.pi)-R)<1e-12
print('two-bin side fraction, second harmonic', '%.8f'%b,'1')
