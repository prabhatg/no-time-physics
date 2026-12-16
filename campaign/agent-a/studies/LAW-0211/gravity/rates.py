from model import *
from flint import arb_mat
from math import prod
def independent(a,b,n):
    # Integral t beta^n dt by two integrations by parts.
    y=(1-a/b).sqrt()
    integ=2*y.atanh()
    for k in range(1,n-2,2):
        integ-=2*y**k/k
    return b*b*y**n/2-n*a*(b*y**(n-2)-(n-2)*a*integ/2)/4
def benchmark():
    m,g,R,c,W,m0,m1=inputs()
    exact=P/2
    for a,b,h,j in stressrows(5,m,g):
        exact+=h*independent(a,b,3)+j*independent(a,b,5)
    assert exact.overlaps(lum(5,m,g))
    readings={}
    for i in range(-6,7):
        q=A(2)**i
        F=shear(5,m,g,q)
        D=1/current(q,R)-q*c
        assert D>1 and 0<F<1
        readings[i]=F,D
    return readings,m0,m1,exact,cross(5,m,g,True)

def stieltjes(Q,X,D,m0):
    # G=T_g - T_ph is the matter measure, H=9J/8-G is positive
    G=[B-P]+[B*(1-x)/q-P*((1+q)/q).log() for q,x in zip(Q,X)]
    J=[m0]+[Z/(d+q*Z/m0) for q,d in zip(Q,D)]
    H=[9*j/8-g for j,g in zip(J,G)]
    return G,H

def lower(Q,G):
    # Fit the numerator at the central readings. All later bounds apply
    # unchanged to the entire data box, including off-center measures.
    n=len(Q)
    m=(n+1)//2
    a=[1/prod((k-q for k in Q if k!=q),start=A(1)) for q in Q]
    def moment(k):
        return (G[0] if k==n else 0)+sum((-q)**k*u*g for q,u,g in zip(Q,a,G[1:]))
    mom=[moment(k) for k in range(n+1)]
    L=arb_mat([[mom[i+j] for j in range(m)] for i in range(m)])
    y=arb_mat([[-mom[m+i]] for i in range(m)])
    assert L.det()>0
    sol=L.solve(y)
    p=[sol[i,0].mid() for i in range(m)]+[A(1)]
    assert all(sum(sol[i,0]*mom[i+j] for i in range(m)).overlaps(-mom[m+j]) for j in range(m))
    C=[sum(Q)-2*p[-2]]
    for q,u in zip(Q,a):
        C.append(-u*sum(v*(-q)**j for j,v in enumerate(p))**2)
    return C

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def causal(r):
    return A('.0652038379215')*r.sqrt().sqrt()/MP
def score(exps,R,m0,benchmark,pk):
    print('exponents',*exps)
    X,D=map(list,zip(*(R[i] for i in exps)))
    Q=[A(2)**i for i in exps]
    G,H=stieltjes(Q,X,D,m0)
    a,b=lower(Q,G),lower(Q,H)
    pr('G coeff',*a)
    pr('H coeff',*b)
    for i in [0,2,4,6,8,10,12]:
        e=A(0) if i==0 else A(10)**(-i)
        o=A(1).union(1+e).union(1-e) if i else A(1)
        g,h=stieltjes(Q,[x*o for x in X],[d*o for d in D],m0*o)
        r=(P/2+dot(a,g)).lower()
        s=(P/2+9*(m0*o)**2/(8*pi**2)-dot(b,h)).upper()
        assert r<benchmark<s
        l=causal(r) if r>0 else A(0)
        u=causal(s)
        reject=99*l>101*pk
        narrow=99*u<101*l
        pr('box '+str(i)+' reject '+str(reject)+' 1pct '+str(narrow),r,s,l,u)
if __name__=='__main__':
    R,m0,m1,truth,pk=benchmark()
    pr('M0 M1 B rho causal paired rho-ceiling',m0,m1,B,truth,causal(truth),pk,
       (pk*101*MP/(99*A('.0652038379215')))**4)
    for i,(x,d) in R.items():
        pr('Q Xg QD_P',A(2)**i,x,d)
    for exps in [[0],[-2,0,2],list(range(-2,3)),list(range(-3,4)),list(range(-4,5)),list(range(-6,7,2))]:
        score(exps,R,m0,truth,pk)
