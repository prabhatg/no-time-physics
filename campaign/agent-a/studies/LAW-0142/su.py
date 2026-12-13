"""SU(n), trace-one generator norm, comparing the hyper sectors.
A=(n-1)^2, B=1, C=n^2. W and Z are A^-eps and C^-eps.
All double integrals have Gamma(eps)^2 removed.
"""
import sympy as S
from math import factorial as fac
from functools import lru_cache
import heat141 as h
a,b,c,U=h.a,h.b,h.c,h.U
F=S.QQ.frac_field('eps','W','Z')
E,W,Z=F.gens
ep,w,z=S.symbols('eps W Z')
def gamma(k):
    if k<0:return 1/S.prod(E-i for i in range(1,1-k))
    return S.prod(E+i for i in range(k))
def const(v):return F.from_sympy(S.sympify(v))
def expr(v):return S.factor(F.to_sympy(v))
def make(n):
    A,B,C=(n-1)**2,1,n*n
    mass=(A,B,C)
    weights=(W,1,Z)
    D0=A+B-C
    jac=(2*(B+C-A),2*(A+C-B),2*D0)
    assert 4*A*C==(A+C-B)**2
    @lru_cache(None)
    def J(i,power,d,order):
        j=power-2-d+order
        return const(S.Integer(mass[i])**(-j))*weights[i]*gamma(j)*(-1)**order/fac(order)
    @lru_cache(None)
    def rhs(t,d):
        # 2A(JB-JC)J2A - (A+C-B)(JB-JA)J2C
        i,j,k=t
        return (2*(J(1,1,d,j)*int(k==0)-J(2,1,d,k)*int(j==0))*J(0,2,d,i),
                (J(1,1,d,j)*int(i==0)-J(0,1,d,i)*int(j==0))*J(2,2,d,k))
    def drop(t,i):return tuple(x-int(i==j) for j,x in enumerate(t))
    @lru_cache(None)
    def I(t,d):
        i,j,k=t
        p=1+2*d-2*E
        u,v=rhs(t,d)
        q=-A*u+(A+C-B)*v
        for l in range(3):
            if not t[l]:continue
            r=drop(t,l)
            u,v=rhs(r,d)
            q+=-int(l==0)*u+(1 if l!=1 else -1)*v
            q+=(1 if l!=2 else -1)*p*I(r,d)
            if l!=2:q-=jac[l]*(r[2]+1)*I((r[0],r[1],r[2]+1),d)
            for m in range(3):
                if not r[m]:continue
                o=drop(r,m)
                q-=(1 if l!=m else -1)*(o[2]+1)*I((o[0],o[1],o[2]+1),d)
        return q/(k*jac[2]-p*D0)
    def moment(t,d):
        return I(t,d)*(-1)**sum(t)*S.prod(fac(i) for i in t)
    def integrate(poly,pinch=None):
        total=0
        for powers,val in S.Poly(S.expand(poly*U**3),a,b,c,U).terms():
            i,j,k,r=powers
            assert r<=3
            if pinch is None:v=moment((i,j,k),3-r)
            else:
                v=1
                for l,p in enumerate((i,j,k)):
                    if l!=pinch:v*=J(l,1,0,p)*(-1)**p*fac(p)
            total+=v*const(val.subs(h.e,ep))
        return total
    if n==2:
        for d in [0,1,2]:
            for t in [(0,0,0),(1,0,1),(3,0,2),(2,2,1)]:
                target=h.Qfield.to_sympy(h.sun(*t,d,4)).subs({'L':z})
                assert S.cancel(expr(moment(t,d)).subs(w,1)-target)==0
    return integrate
def component(charges,integ):
    su,pins=h.kernel(charges,charges,[0]*3,True)
    q=integ(su[2].subs(h.y,0))
    for p,v in pins:q+=integ(v[2],p)
    def scalar(x):return (1,-x*x/6,7*x**4/360)
    tad=h.mul(scalar(a*charges[0]),scalar(b*charges[1]))
    return q/2+3*integ(tad[2],2)
def light(charges,mode):
    def integ(f,k=None):return h.moments(f,mode,k)
    return h.Qfield.to_sympy(component(list(map(S.Integer,charges)),integ))
def old(poly):return h.Qfield.to_sympy(h.moments(poly,0))
def run(n):
    integ=make(n)
    comp=expr(component([S.Integer(n-1),S.Integer(1),S.Integer(-n)],integ))
    # KM 5.23, 5.31 with s1=c,s2=a,s3=b
    P=(n*c+b)**2*(n*c+(n-1)*a)**2
    ij=expr(integ(c*P/U));iii=expr(integ(P))
    print('n',n,'Qdifferent',comp,flush=True)
    return comp,ij,iii

if __name__=='__main__':
    neutral=S.factor(light([1,-1,0],0))
    second=S.factor(light([1,0,-1],1))
    assert S.cancel(neutral-ep**2*(ep+1)/(ep-1))==0 and second==-3*neutral
    print('neutral, adjoint other',neutral,second)
    h.sqed()
    assert all(x==0 for x in h.run(0,True))
    hat=S.factor(old(a**3*(a+b)**2/U))
    print('hat',hat)
    def series(f):
        p,q=S.fraction(S.cancel(f))
        assert q.subs(ep,0)!=0 and p.subs(ep,0)==0
        r=S.cancel(p.coeff(ep,1)/q.subs(ep,0))
        return r,S.cancel((p.coeff(ep,2)-r*q.coeff(ep,1))/q.subs(ep,0))
    # coincident vector integral times the simple tadpole / Gamma(eps)^2
    iv=ep*(ep+1)*(ep+2)/(2*(ep-1))
    adj=8*(1-ep/2)*hat-4*iv
    assert series(adj)==(0,-6)
    for n in (2,3,4,6,10,30):
        x=n-1
        q,i,j=run(n)
        j*=n*x
        p1=series(i)[0].subs({w:1,z:1})
        p3=series(j)[0].subs({w:1,z:1})
        print('pole I,III',p1,p3)
        assert p1==S.Rational(-(n-2)**2,2*n**2) and p3==S.Rational(2*x,n)
        restored=8*n*(1-ep/2)*i-4*j-4*(x*x*w+1)*z*iv/n
        assert S.cancel(restored+2*n*q)==0
        # Global scale cancels between all double integrals.
        r,f=series(restored)
        assert r.subs({w:1,z:1})==0
        finite=S.expand(f.subs({w:1,z:1})-2*S.log(x)*r.diff(w).subs({w:1,z:1})-2*S.log(n)*r.diff(z).subs({w:1,z:1}))
        print('restored pole before exponential substitution, finite per n-1',r,finite)
        fundamental=n*x*x+x*finite
        cmp=-n*(x*x*series(neutral)[1]+2*x*series(q)[1].subs({w:1,z:1}))
        adjoint=n*x*(1+series(adj)[1])
        cmpadj=-n*x*(series(neutral)[1]+2*series(second)[1])
        print('KM restored F,adj and component F,adj; difference',fundamental,adjoint,cmp,cmpadj,fundamental-adjoint,flush=True)
        assert cmp==n*x*(n-7) and cmpadj==-5*n*x
        assert fundamental==cmp and adjoint==cmpadj
