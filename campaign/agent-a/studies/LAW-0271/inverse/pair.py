"""Candidate 2<->2 interaction. Algebra only. No kinetic fit."""
import sympy as sp
r,a,s,t,u=sp.symbols('r a s t u')
V=(((1+r)**2+a**2)**2-1)**2/32
def coupling(h,p):
    return sp.diff(V,r,h,a,p).subs({r:0,a:0})
m2,g,h,c=[coupling(*q) for q in [(2,0),(3,0),(1,2),(2,2)]]
print('mass^2 radial3 mixed3 mixed4',m2,g,h,c)
cart=-c-g*h/(s-1)-h**2*(1/t+1/u)
pol=-s-g*s/(s-1)-(1-t)**2/t-(1-u)**2/u
assert sp.cancel((cart-pol).subs(u,2-s-t))==0
M=cart.subs({s:4,t:-1,u:-1})
assert M==-8
print('threshold amplitude',M)
# A real angular scalar pair in the final state has factor 1/2.
# sigma*v = |M|²/(64 pi m²). J is m n_sigma/rho.
from balance import data,m,pi,M as Mpl
for tag in ['fine640','fine1600','fine4800']:
    p,E,R,x,A=data(tag)
    v=R.sum()/pi*(m*m/(Mpl*.938272))**2
    print('rest approximation n_sigma*sigma*v/m',tag,'%.7g'%v)
