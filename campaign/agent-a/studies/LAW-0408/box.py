"""Directed intervals for all admissible solutions, no uniqueness assumption.
Coefficients are rationalized back to small denominators from the checked tables.
"""
from mpmath import iv
from fractions import Fraction
from flow import Spec,B,b
import numpy as np
iv.dps=32
F=iv.mpf
pi=iv.pi
def box(x,y):return F([x,y])
def meet(a,b):return box(max(a.a,b.a),min(a.b,b.b))
def rational(x):
    v=Fraction(float(x)).limit_denominator(10000)
    assert abs(float(v)-x)<1e-11
    return F(v.numerator)/v.denominator
def R(x):return np.vectorize(rational,otypes=[object])(x)
def mat(a,v):return np.array([sum(u*t for u,t in zip(row,v)) for row in a],object)
def average(start,step,slopes,C,amin):
    # All points have inverse coupling >= amin, by the declared domain.
    low=F(amin)
    path=[box(0,1)/low]*len(start)
    for _ in range(4):
        dx=[step*(a+c/(4*pi)) for a,c in zip(slopes,mat(C,path))]
        path=[1/box(max(low,(u+box(0,1)*t).a),(u+box(0,1)*t).b) for u,t in zip(start,dx)]
    # enclose normalized path integral by 32 interval rectangles
    return [sum(1/box(max(low,(u+box(j,j+1)/32*t).a),(u+box(j,j+1)/32*t).b)
                for j in range(32))/32 for u,t in zip(start,dx)]

def certify(name,free,z,extra=0):
    m=Spec(name)
    E=F('127.930')+box(-z,z)*F('.008')
    s=F('.23122')+box(-z,z)*F('.00006')
    q=F('.1183')+box(-z,z)*F('.0007')
    A=[F('.6')*(1-s)*E,s*E,1/q]
    P,inv=R(m.P),R(m.inv)
    assert all((a.b-a.a)<F('1e-25') and (i==j) in a for i,row in enumerate(inv@R(m.M)) for j,a in enumerate(row))
    S,V,W,T,J=map(R,[m.S,m.V,m.W,m.T,m.J])
    both=np.vstack([S@P.T,T])
    if not free:both=np.array([both.sum(0)])
    vc=mat(P,[v-21*iv.ln(2)*w for v,w in zip(V,W)])+J
    L=box(-1,1)*iv.ln(2)
    du=[-(v-21*iv.ln(2)*w+d*L)/(12*pi) for v,w,d in zip(V,W,S.sum(0))]
    # x, y, inverse alpha at unification, x+y
    D=np.vstack([inv,inv[0]+inv[1]])
    C=D@R(B)
    G=D@P@R(m.B)
    offset=mat(D,A)+np.array([i/(12*pi) for i in mat(D,vc)])
    offset+=np.array([sum(a*L for a in row)/(12*pi) for row in D@both.T])
    # nuisance on the SM-side differential matching if requested
    offset+=np.array([sum(a*box(-extra,extra) for a in row) for row in D])
    # U has no assumed upper bound. Start with only the bound on reciprocal couplings.
    X=[box(0,7),box(0,7),box(5,'+inf'),box(0,7)]
    for j in range(12):
        x,y,w,t=X
        f=average(A,-x,R(b),R(B),5)
        g=average([w+u for u in du],y,R(m.b),R(m.B),5) if j else [box(0,'.2')]*len(du)
        X=[meet(l,d-(x*sm+y*im)/(4*pi)) for l,d,sm,im in zip(X,offset,mat(C,f),mat(G,g))]
        X[3]=meet(X[3],X[0]+X[1])
        X[0]=meet(X[0],X[3]-X[1])
        X[1]=meet(X[1],X[3]-X[0])
    H=F('.159')+iv.sqrt(F('.00125'))*box(-3,3)
    RR=F('2.726')*iv.exp(box('-.6','.6'))
    M=F('91.1876')*iv.exp(2*pi*X[3])
    mp=F('.938272')
    life=(F('6.582119569e-25')/31557600*32*pi/(mp*(1-(F('.134977')/mp)**2)**2)
          *(M**2*X[2]/(4*pi*H*RR*(1+F('.974')**2)))**2)
    def show(i):
        from math import floor,ceil
        return [floor(float(i.a)*1000-1e-6)/1000,ceil(float(i.b)*1000+1e-6)/1000]
    print(name,'free' if free else 'common','SD',z,'extra',extra,'log10 MU',show(iv.log10(M)),'log10 tau',show(iv.log10(life)))
    return life

if __name__=='__main__':
    for name in ['3221','421']:
        for free in [False,True]:
            for z in [0,5]+([45 if free else 53] if name=='421' else []):
                certify(name,free,z)
    for n in ['3221','421']:
        r=certify(n,False,5,.05)
        assert r.a>F('2.4e34') if n=='3221' else r.b<F('2.4e34')
        r=certify(n,False,5,.2)
        assert r.a>F('2.4e34') if n=='3221' else r.b<F('2.4e34')
