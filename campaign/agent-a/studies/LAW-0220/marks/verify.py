from itertools import product
from fractions import Fraction as F
from flint import arb as A,ctx
from z3 import Ints, Solver, unsat
ctx.prec=160

def dot(u,v):
    return u[0]*v[1]+u[1]*v[0]+u[2]*v[2]-sum(a*b for a,b in zip(u[3:],v[3:]))
vectors=list(product(range(3),repeat=6))
S=[u for u in vectors if dot(u,u)%3==1]
B=next(u for u in vectors if u==(1,0,0,0,0,0))
v=(0,0,1,1,0,0)
w=(0,0,1,0,1,0)
assert dot(v,w)==1
frames=[(u,y) for u,y in product(S,repeat=2) if dot(u,y)%3==0]
for k,orders in [(1,[(u,) for u in S]),(2,frames)]:
    ok=[f for f in orders if all(dot(x,B)%3==0 for x in f)]
    both=[f for f in ok if all(dot(x,v)%3==dot(x,w)%3==0 for x in f)]
    print('frame size, frames, single kernel, primitive triple kernel',k,len(orders),len(ok),len(both))
    assert both
    R=F(3**(6*k),len(orders))*max(1,F(len(orders),len(ok)*3**k))**3
    print('global factor R',R)
    for j in range(1,7):
        e=20*j
        r=F(len(both),len(orders))*3**(2*k*j)*F(len(orders),len(ok))**3
        assert r<=R*3**(2*k*j)
        # e-j ≥ 1, rank of the three constraints per vector.
        assert F(len(both),len(orders))*F(1,3**(k*(3*e-2*j-3)))==r*(F(len(ok),len(orders))*F(1,3**(k*(e-1))))**3
        print('j, gain over independent',j,r)
# Exact generators over the finite field. Action by 4 basis shears fixing B or C.
def shear(x,i):
    a,b,*s=x
    d=1 if i==0 else -1
    b=b-d*s[i]-2*d*a
    s[i]+=a
    return tuple(n%3 for n in (a,b,*s))
def move(x,i,r):
    def swap(z):return (z[1],z[0],*z[2:])
    return swap(shear(swap(x),i)) if r else shear(x,i)
seen={frames[0]}; todo=list(seen)
while todo:
    f=todo.pop()
    for i,r in product(range(4),range(2)):
        g=tuple(move(x,i,r) for x in f)
        if g not in seen:
            seen.add(g); todo.append(g)
assert seen==set(frames)
print('orbit under eight elementary shears',len(seen))
# D coprime to units is unnecessary for this identity.
x,y,z,t,d=Ints('x y z t d')
# finite levels; keep x unbounded by linear congruence at fixed d.
for j in range(1,7):
    s=Solver()
    a=3**j
    s.add(2*x==a*a*(y-z+2*t),x%(a*a)!=0)
    assert s.check()==unsat
    print('divisibility level',j,'unsat')
# Exact arithmetic certificates on the geometric factors
for n in range(10):
    assert sum(F(1,9**h) for h in range(n+1))==F(9,8)*(1-F(1,9**(n+1)))
    assert sum(F(1,3**h) for h in range(n+1))==F(3,2)*(1-F(1,3**(n+1)))
for d in range(1,4):
    assert any((sum(i*i for i in v)-d)%3==0 and any(v) for v in product(range(3),repeat=3))
C0=3/(2*A.pi()*A.const_catalan())
for k in [1,2]:
    M=A(3).zeta()*(1-A(1)/27)/(1-A(3)**(k-3))
    H=1/(1-A(3)**(k-4))
    print('k, multiplier, index, long constant per R W Z',k,*[a.str(11) for a in (M,H,96*A.pi()*C0*M*M*H)])
