"""Piecewise event evaluator. Exact rational momenta, kinetic action, and final positions."""
from fractions import Fraction as F
from itertools import product
from math import pi,sin,cos,sqrt
from cmath import exp
from statistics import NormalDist
def shoot(lag,bits,init,qa,qb,private=False,skew=0):
    # two particles and two possible references. t=hbar=1.
    mass=(F(2),F(5),F(3),F(3))
    p=list(map(F,init))
    x=[F(0)]*4
    E=work=action=now=F(0)
    events=[]
    for i,(start,q,j) in enumerate(((0,qa,2),(lag,qb,2+int(private)))):
        for h,d in enumerate((1,-2,1)):
            events.append((start+h+(skew if i==1 and h==2 else 0),i,j,d*q*bits[i]))
    kinetic=lambda:sum(u*u/(2*m) for u,m in zip(p,mass))
    for at,i,j,dq in sorted(events):
        action+=kinetic()*(at-now)
        x=[a+(at-now)*u/m for a,u,m in zip(x,p,mass)]
        old=kinetic()
        p[i]+=dq
        p[j]-=dq
        assert sum(p)==sum(init)
        work+=kinetic()-old
        now=at
    assert p==list(init) and work==0
    return -action,x
def R(u):
    a=abs(u)
    return 2-3*a if a<=1 else min(0,a-2)
if __name__=='__main__':
    n=0
    for i,private,p,qa,qb in product(range(-36,37),(True,False),((0,)*4,(7,-5,3,1)),(-2,0,3),(-3,1)):
        u=F(i,12)
        out=[shoot(u,b,p,qa,qb,private) for b in product((0,1),repeat=2)]
        assert all(x==out[0][1] for a,x in out)
        a,b,c,d=[v for v,_ in out]
        assert c-a==-qa**2*F(5,6) and b-a==-qb**2*F(8,15)
        assert d-c-b+a==(-qa*qb*R(u)/3 if not private else 0)
        n+=1
    print('four-branch exact interference trials',n)
    x,y=[shoot(0,(0,b),(0,)*4,1,1,skew=F(1,10))[1] for b in (0,1)]
    print('late B residual translations',*[str(b-a) for a,b in zip(x,y)])
    assert x!=y
    # d-state seam test, including the determinant. D_j=exp(i*phi*j*(j-d)/2).
    n=0
    for d in range(3,42):
        for k in range(51):
            ph=pi*k/50
            D=[exp(.5j*ph*j*(j-d)) for j in range(d)]
            L=[D[j-1]*D[(j+1)%d]/D[j]**2 for j in range(d)]
            det=1
            for j,z in enumerate(L):
                det*=z
                assert abs(z-exp(1j*ph*(1-d*(j==0))))<1e-10
            assert abs(det-1)<1e-10
            for w in (0,.02,1/d,.5,1):
                C=w*L[0]+(1-w)*sum(L[1:])/(d-1)
                assert abs(abs(C)**2-(1-4*w*(1-w)*sin(d*ph/2)**2))<1e-10
                n+=1
    print('cyclic mixed checks',n)
    # Clock counter, history vector at each site. Forward then inverse edges.
    n=0
    for d in (5,8,21):
        for seed in (0,1,2):
            v=[exp(1j*seed*j)/sqrt(d) for j in range(d)]
            D=[exp(.16j*j*(j-d)) for j in range(d)]
            ops=[1,0,-2,0,1]
            def step(v,k,inv):
                if k:
                    s=(-k if inv else k)%d
                    return v[-s:]+v[:-s]
                return [x*(z.conjugate() if inv else z) for x,z in zip(v,D)]
            for arm in (False,True):
                hist=[v]
                for inv in (False,True):
                    for op in (reversed(ops) if inv else ops):
                        hist.append(step(hist[-1],op,inv) if arm or not op else hist[-1])
                assert max(abs(x-y) for x,y in zip(v,hist[-1]))<1e-12
                if not arm: ref=hist[5]
                else:
                    C=sum(x.conjugate()*y for x,y in zip(ref,hist[5]))
                    assert abs(C-(exp(.32j)*(1-1/d)+exp(.32j*(1-d))/d))<1e-10
                    n+=1
    print('forward and inverse history loops',n)
    # entanglement on |++>, after removing local phases.
    for u in (0,1/3,2/3,1,1.5,2):
        chi=-pi*R(u)/2
        print('lag %.7g phase/pi %+.7g concurrence %.7g'%(u,chi/pi,abs(sin(chi/2))))
    Fbell=1-.0006
    print('Ca measured fidelity %.6g margin over .5 %.6g'%(Fbell,Fbell-.5))
    # Two Ramsey Y means on A at fixed B=0,1 after local phase removal.
    # Quadrature visibility .8; u=1, independent bounded +/-1 or zero.
    # P of an error >= .4 for the difference <= exp(-n*.4^2/4).
    for n in (100,140,200):
        from math import exp as rexp
        print('per B setting %d false-positive or missed bound %.8g'%(n,rexp(-n*.4**2/4)))
