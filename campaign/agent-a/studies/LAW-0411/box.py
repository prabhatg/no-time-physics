"""Directed intervals for all admissible solutions, no uniqueness assumption.
Coefficients are rationalized back to small denominators from the checked tables.
"""
from mpmath import iv
from fractions import Fraction
from portal import Portal,B,b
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
    m=Portal(spin)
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
    M=F("91.1876")*iv.exp(2*pi*X[3])
    IR=X[2]+du[1]+X[1]*(R(m.b)[1]+mat(R(m.B),g)[1]/(4*pi))
    def show(i):
        from math import floor,ceil
        return [floor(float(i.a)*1000-1e-6)/1000,ceil(float(i.b)*1000+1e-6)/1000]
    print(name,'free' if free else 'common','SD',z,'extra',extra,'log10 MU',show(iv.log10(M)),'gR',show(iv.sqrt(4*pi/IR)))

    MI=F('91.1876')*iv.exp(2*pi*X[0])
    print('log10 MI',show(iv.log10(MI)),'portal x',show(M/F('2.435e18')))
    assert MI.a>F('1e7') and MI.b<F('1e12') and M.b<F('2.435e18')
if __name__=='__main__':
    from portal import point
    for spin in (False,True):
        label='3221+16' if spin else '3221'
        for row in Portal(spin).val: print(*row)
        print(label,'central MI MU inverse alphaU alphaU',*(f'{x:.9g}' for x in point(spin=spin)))
        for n in (0,5):certify(label,False,n)
