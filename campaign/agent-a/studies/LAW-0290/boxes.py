from flint import arb as A, ctx
ctx.prec=224
pi=A.pi()
def show(*args):
    print(*(x.str(12) if isinstance(x,A) else x for x in args))
def branch(k):
    ts=[i*i for i in k]
    def f(y):
        return y-sum(t/(y+2)+t*(y-3)/((y-2)*(y-3)-t) for t in ts)
    lo,hi=A(-1),A(0)
    assert max(ts)<6 and f(lo)<0 and f(hi)>0
    for _ in range(160):
        m=(lo+hi)/2
        if f(m)<0:lo=m
        else:
            assert f(m)>0
            hi=m
    y=lo.union(hi)
    D=[(y-2)*(y-3)-t for t in ts]
    Z=1/(1+sum(t*((y+2)**-2+((y-3)**2+t)/d**2) for t,d in zip(ts,D)))
    J=[i*(1+Z*(1/(y+2)+(y-2)*(y-3)**2/d**2)) for i,d in zip(k,D)]
    E=(4+sum(ts)+y).sqrt()
    assert sum(i*i for i in J)<E*E
    return E,Z,J
# Bright channel. Bound each weighted average by a range on all n_i².
def bc(q,u):
    D=(2+4*q)*(3+4*q)-q*q*u
    return (3+4*q)/D,1/(4*q-2),q*q*u/D,D
U=A(0).union(1)
l,r=A('0.5345'),A('0.5346')
for q,sgn in [(l,1),(r,-1)]:
    b,c,_,_=bc(q,U)
    assert sgn*(q*(b+c)-4)>0
q=l.union(r)
b,c,d,D=bc(q,U)
Z=1/(1+q*q*(c*c+b*b+d/D))
M2=q*q*Z*(2*q*(b+c)-1-d/2)**2
der=-2*Z*(4+q*b*d)
assert 2+der/2>0
B=q*M2/(16*pi*(2+der/2))
T=1/(32*pi)
show('F² transverse bright combined',T,B,T+B)
assert T+B>A('0.0152') and T+B<A('0.01532')
x=16/(193+A(193**2-1024).sqrt())
show('sharp lower x, transverse infimum',x,T*x)
print('L Ea Eb Za Zb delta delta/u³ latticeDelta fixedQuartic/lambda recoil*F² axialShift axialShift/GammaRest@F=1')
for L in (8,12,16,24,32,48,64):
    u=2*pi/L
    e,z,j=branch([2*u,u])
    f,w,i=branch([A(0),u])
    delta=j[1]+i[1]-j[0]
    bare=2*u.sin()-(2*u).sin()
    shift=(4+u*u).sqrt()-f
    assert 0<delta and delta<bare and 0<shift and shift<T
    show(L,e,f,z,w,delta,delta/u**3,bare,z*w/(4*L**3*e*f),delta**2/L**3,shift,shift/(T+B))
