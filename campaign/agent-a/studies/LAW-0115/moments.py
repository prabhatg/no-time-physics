"""Analytical angular coefficients by exact polynomial integration."""
import sympy as s
from itertools import product
from source import table,data
from math import log2
x,y,z=s.symbols('x y z')
v=s.Matrix([x,y,z])
D=s.eye(3)
c=[D[:,i] for i in range(3)]
b=[s.Matrix([1,i,j]) for i,j in product((-1,1),repeat=2)]
f=[c[i]+sign*c[j] for i,j in [(0,1),(0,2),(1,2)] for sign in (1,-1)]
def mean(P):
    out=0
    for idx,num in s.Poly(P,x,y,z).terms():
        if any(k%2 for k in idx):continue
        out+=num*s.prod(s.factorial2(k-1) for k in idx)/s.factorial2(sum(idx)+1)
    return s.factor(out)
def tensor(U):
    # TT power of a symmetric matrix after projection, restricted to the unit sphere
    R=s.expand(v.dot(U*v));T=s.trace(U)
    return mean(2*s.trace(U*U)-4*(U*v).dot(U*v)+R**2+2*T*R-T**2)
def go():
    file,w=table('moments','geometry power integral leadingRatio slope')
    Q=s.Rational
    assert tensor(s.diag(1,-1,0))==Q(8,5)
    for k,(name,mul) in enumerate([('three',[1,0,0]),('seven',[Q(2,5),Q(9,20),0]),('thirteen',[Q(2,7),Q(27,140),Q(8,35)])],1):
        for r in range(k+1):
            M=s.zeros(3)
            for group,a in zip((c,b,f),mul):
                for u in group:M+=a*(u*u.T)*(u.dot(v))**(2*r)/u.dot(u)**(1+r)
            M=M.applyfunc(s.expand)
            val=tensor(M)
            if r<k:
                target=3*(D*(v.dot(v))**r+2*r*v*v.T*(v.dot(v))**(r-1))/((2*r+1)*(2*r+3))
                assert (M-target).applyfunc(s.simplify)==s.zeros(3)
                assert val==0
            else:assert val>0
        coef=sum((-1)**j*(4/s.pi**2)**(k-j)/s.factorial(2*j) for j in range(k+1))
        coeff=float(coef**2*val*Q(5,8))
        def point(chi):
            return float(next(a['tensorOverShear'] for a in data('sky') if a['case']==name and float(a['chi'])==chi and a['polar']=='64'))
        slope=log2(point(.2)/point(.1))
        assert abs(slope-4*k)<.25
        w(name,4*k,val,coeff,slope);print(name,val,coeff,slope)
    file.close()
if __name__=='__main__':go()
