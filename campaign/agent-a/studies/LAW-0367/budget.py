"""Finite canonical sums, rigorous balls and conditional root brackets."""
from flint import arb as R,ctx
from math import comb
ctx.prec=384
L=64
N=512
B=R(1)/25
def gate(k):return R(1) if k<4 else R(4)/(k+1)
def probs(n,l):
    v=(1-R(1)/l)**n
    for k in range(n+1):
        yield v
        v=v*(n-k)/((l-1)*(k+1))
def avg(v,p):return sum(a*b for a,b in zip(v,p))
P=[gate(i) for i in range(N+1)]
w=list(probs(N,L))
A=avg(P,w)
V=avg([x*(1-x) for x in P],w)
S=sum(w[4:])
d=avg([y-x for x,y in zip(P,P[1:])],probs(N-1,L))
diag=A*(1-A)-V
off=avg([(x-A)*(avg(P,probs(N-k,L-1))-A) for k,x in enumerate(P)],w)
flat=diag+63*off
mobile=diag-off
b=B-mobile
def show(label,*row):print(label,*[x.str(18) if isinstance(x,R) else x for x in row])
def phi(y):return y.tanh()/y
def demo(D):
    y=D/2
    t=y.tanh()
    r=(V-S*(1-t*t)/4)/(t*t)
    heat=2*D*t*r
    chi=V-(1-phi(y))*r
    assert chi.overlaps(phi(y)*V+(1-phi(y))*(S/4-V)/y.sinh()**2)
    return heat,chi
def threshold(f,lo,hi,name):
    lo=R(lo)
    hi=R(hi)
    assert f(lo)<0<f(hi)
    for _ in range(88):
        mid=(lo+hi)/2
        if f(mid)<0: lo=mid
        else:
            assert f(mid)>0
            hi=mid
    assert f(lo)<0<f(hi)
    result=lo.union(hi)
    show(name,result)
    return result
show('A V S d',A,V,S,d)
show('flat mobile available',flat,mobile,b)
show('rational floor',4*V**2/b-4*V)
y=threshold(lambda y:b-V*phi(y),1,48,'necessary y')
show('necessary spectral diameter and injection',2*y,4*V*y*y.tanh())
for C in (flat,mobile):
    threshold(lambda D:B-C-demo(D)[1],6,64,'qubit gap crossing')
show('first admissible gap',(R(N+1)/4-1).log())
print('D  W  chi  flat stiffness  mobile stiffness')
for gap in [4,6,12,24,40,48,64]:
    D=R(gap)
    u=1/(1+D.exp())
    if gap==4:
        assert P[-1]<u
        show('infeasible',D,u,P[-1])
        continue
    assert P[-1]>u and P[4]<1-u
    W,H=demo(D)
    show(gap,W,H,B-flat-H,B-mobile-H)
    assert (B-flat-H>0)==(gap>=24) and (B-mobile-H>0)==(gap>=48)
    assert V*V < H*(V+W/4)
show('block slope primary and reflection',-32*8*d,32*8*d)
show('a reflection',-2*d)
