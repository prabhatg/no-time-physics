"""Separate Arb checker. Read only the submitted ticks, not predict.py."""
import csv
from itertools import product
from functools import lru_cache
from flint import arb as A, acb as C, acb_mat as M, ctx
ctx.prec=160
def rows(name,items):
    seen=set()
    with open(name) as h:
        data=csv.reader(h);next(data)
        for row in data:
            n=list(map(int,row))
            k=tuple(n[:len(items)])
            assert k not in seen
            seen.add(k)
            yield k,n[len(items):]
    assert seen==set(product(*items))-({(8,-1,2),(16,-1,2)} if name=='currents.csv' else set())
def certified(X,t):
    assert len(X)==len(t)
    return all(abs(x*10**15-y)<A(1)/2 for x,y in zip(X,t))
def leg(a,p):
    x=(p/2).cos()
    B=(1+2*x*x)/3
    w=((a.cosh()+2)/B-2).acosh()
    return w,(w/2).cosh(),x,B*w.sinh()
for (W,k,l),submitted in rows('currents.csv',((8,16),(-1,0,1),(1,2))):
    if (k,l)==(-1,2): continue
    a=2*A.pi()/W
    p,r=k*a,l*a
    E,u,x,U=leg(a,p)
    F,v,y,V=leg(a,r)
    d=2*((r-p)/2).sin()
    def rho(s):
        delta=F-s*E
        start=((F+s*E)/4).sinh()*(u+v+(x*u+y*v)*(x+y))/(3*(U*V).sqrt())
        return start if abs(k)==l and s==1 else start*4*(delta/4).sinh()/delta
    if k!=l:
        J=(F+E)*rho(-1)/d
        old=(F-E)/d
        Jc=(F**2-E**2)/(2*d*(E*F).sqrt())
    else:
        old=J=Jc=p.sin()*(2+a.cosh())/(3*(U/E.sinh())*U)
    cp=((F/E).sqrt()+(E/F).sqrt())/2
    cm=((F/E).sqrt()-(E/F).sqrt())/2
    values=[old,J,rho(1),rho(-1),Jc,cp,cm]
    assert certified(values,submitted)
    for i in range(7):
        mutant=submitted.copy();mutant[i]+=1
        assert not certified(values,mutant)
    assert abs(d*J-(F-E)*rho(1))<A('1e-30')
    assert abs(d*Jc-(F+E)*cm)<A('1e-30')
    if k==0 and l==2:
        assert Jc>old*A('1.08')
        assert (Jc-J)*(12-W)>0
print('10 rays, both signs, 70 forged ticks rejected')

@lru_cache(None)
def angle(j,sign,model):
    b=A.pi()*sign/8
    def link(x,y,z,i):
        zfactor=(1,(-1)**z,[1,0,-1,0][z%4])[j]
        return b*(-1)**(x+y)*zfactor*(1,-1,0)[i]
    def step(r,d,n=1):
        return tuple(x+(n if i==d else 0) for i,x in enumerate(r))
    def f(r,i):
        F=link(*r,0)+link(*step(r,0),i)-link(*step(r,i),0)-link(*r,i)
        return F.sin()*(1 if model=='L' else 1-F.cos())
    def div(r):
        return sum(f(r,i)-f(step(r,i,-1),i) for i in (1,2))
    def chi(r):
        return (div(r)-div(step(r,0,-1)))/32
    def lap(g,r):
        return sum(g(step(r,i,n)) for i in (1,2) for n in (-1,1))-4*g(r)
    def plus(r):
        return lap(chi,r)+4*chi(r)
    def transform(r):
        if model=='B': return 0
        if model=='Z': return -plus(r)/4
        if model=='Q': return (lap(plus,r)+8*plus(r))/32
        return chi(r)
    def actual(x):
        return link(x,0,0,0)+transform((x+1,0,0))-transform((x,0,0))
    theta=actual(0)
    assert abs(actual(1)+theta)<A('1e-40')
    return theta

def blocks(W,L,t):
    a=2*A.pi()/W
    for i in range(L//2):
        w=[leg(a,2*A.pi()*k/L)[0]/a for k in (i,i+L//2)]
        d,e=[v/(t*v).tanh() for v in w]
        f,g=[-v/(t*v).sinh() for v in w]
        H=M([[d,0,f,0],[0,e,0,g],[f,0,d,0],[0,g,0,e]])
        yield H,(H+H).det()

def logratio(H,theta):
    u=(theta/2).cos();v=C(0,(theta/2).sin())
    R=M([[u,v,0,0],[v,u,0,0],[0,0,u,v],[0,0,v,u]])
    S=M([[u,-v,0,0],[-v,u,0,0],[0,0,u,-v],[0,0,-v,u]])
    total=A(0)
    for h,base in H:
        D=(h+R*h*S).det()/base
        assert D.imag.contains(0) and D.real>0
        total+=D.real.log()
    return total
cache={}
for (W,L,t,j,sign),ticks in rows('logs.csv',((8,16),(16,64,384,512,768),(1,4,16),(0,1,2),(-1,0,1))):
    key=W,L,t
    if key not in cache:
        cache[key]=list(blocks(W,L,A(t)/4))
    logs=[logratio(cache[key],angle(j,sign,m)) for m in 'BLCZQ']
    assert certified(logs,ticks),(key,j,sign,logs,ticks,[angle(j,sign,m) for m in "BLCZQ"])
    for i in range(5):
        mutant=ticks.copy();mutant[i]-=1
        assert not certified(logs,mutant)
    b,l,c,z,q=logs
    if sign:
        assert l<b and c<b and b>0
        if j==0:assert ticks[3]==ticks[0]
        else:assert z<b
        if j==2:assert q>b
        else:assert ticks[4]==ticks[0]
        if key==(8,384,4):assert (b-c).exp()>A('1.01')
    else:
        assert not any(ticks)
print('270 two-slab rows, 1350 direct trace checks, 1350 forged ticks rejected')
