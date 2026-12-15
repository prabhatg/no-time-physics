"""Actual transverse pole check. Independent of optimizer."""
from low import *
import numpy as np
def check(d,beta):
    K,H,U,jets,a=soft(d)
    n=len(jets)-1
    V=(2*n*a)**3
    idx=lambda i:min(i%(2*n),(-i)%(2*n))
    def ix(j):return jets[idx(j)][0]
    C=D=A(0)
    rows=[]
    for i,(f,dd,v) in enumerate(jets):
        dd0=sum(k*k*b*(A.pi()*i*k/n).cos() for k,b in enumerate(d,1))
        for h,_,w in jets:
            x=[(1+f+h+t).sqrt() for t,_,l in jets]
            for m,(_,_,l) in enumerate(jets):
                C+=v*w*l*dd0/(2*x[m])
                D+=v*w*l*dd/(4*x[m]**3)
            if i not in [0,n]:
                rows.append((v*w*dd/(2*V),x))
    twist=(C-D)/V
    print('twist',twist.str(6))
    for p in (1,4,8,12):
        mom=A(p)/4
        charge=ix(p).sqrt()/mom
        k2=(2*(a*mom/2).sin()/a)**2
        levels=[((1+ix(l)).sqrt()+(1+ix(l+p)).sqrt())**2 for l in range(2*n)]
        edge=min(t.lower() for t in levels).union(min(t.upper() for t in levels))
        s2=[];res=[]
        for v,x in rows:
            for l in range(2*n):
                f=x[idx(l)];h=x[idx(l+p)]
                s2.append((f+h)**2)
                res.append(v/(f*h*(f+h)))
        assert all(t>edge for t in s2)
        E,F=np.asarray(s2,float),np.asarray(res,float)
        def shift(z):
            return sum(r*z/(t-z) for t,r in zip(s2,res))
        lim=shift(edge)
        M=C/V-sum(res)+beta*a*a*U/V*k2
        for sub in (0,1):
            t=M-sub*twist
            print('index,sub,charge',p,sub,tick(charge),end=' ')
            if t<0:print('unstable');continue
            assert t>0
            if lim<t:print('no low pole');continue
            assert t<lim
            lo,hi=0,float(edge)
            for _ in range(50):
                z=(lo+hi)/2
                if np.sum(F*z/(E-z))<float(t):lo=z
                else:hi=z
            mid=round(lo**.5/float(mom)*10**6)
            l=A(mid-2)/10**6;h=A(mid+2)/10**6
            assert 0<l and (h*mom)**2<edge and shift((l*mom)**2)<t<shift((h*mom)**2)
            def gate(x,y):
                if x<y*A('1.01') and y<x*A('1.01'):return 1
                assert x>y*A('1.01') or y>x*A('1.01')
                return 0
            speed=l.union(h)
            good=1 if abs(speed-1)<A('.01') else 0
            if not good:assert abs(speed-1)>A('.01')
            print(mid,good,gate(speed,charge))
print('K16')
check(box(fitted('phase')),A(0))
print('elementary + commutator')
K,H,U,jets,a=soft([A(2)])
check([A(2)],(K-H)/(U*a*a))
