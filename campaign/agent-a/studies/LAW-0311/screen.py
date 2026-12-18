"""Screening control, empty-rectangle certificates, count tests and fit calibration."""
from flint import arb as A,ctx
ctx.prec=145
p=A(1)/10000;eps=A(1)/10000
# Normalized real-trace jumps. Six from t² - conjugate t.
z=3*(1-p)
s3=A(1);s8=(1-(z*z-1)/8)/p;s6=(1-(z*z-z)/6)/p
def emit(*a):print(*(x.str(11) if isinstance(x,A) else x for x in a))
for x in [0,1,2,5,10,20]:
    for j,u,v in [(3,s3,A(1)),(8,s8,A(0)),(6,s6,A(1))]:
        a=(1-eps)*(-x*u).exp();b=eps*(-x*v).exp()
        slope=(u*a+v*b)/(a+b)
        emit('x rep small center potential force',x,j,u,v,-(a+b).log(),slope)
        if x<=2:assert abs(slope/[1,2.25,2.5][[3,8,6].index(j)]-1)<A('.05')
        if x==20:assert abs(slope-v)<A('.000001')
emit('separated octet covariance x=1',eps*(1-eps)*(1-(-s8).exp())**2)
# illustrative scale, input sigma^0.5=440 MeV, ell=1.616e-35 m
t=(A(440)*A('1.616e-20')/A('197.32698'))**2
emit('illustrative sigma ell², relative octet gap',t,t/2)
# two bad orientations in a unit-intensity corner
delta=A(1)/25
assert 4*delta*A(2).log()<A('.12')
eta=A('.002')
pattern=(-A(36)).exp()*(2*eta)**16
emit('pattern guard, successful lower bound',pattern,pattern*(1-4*delta*A(2).log()))
assert (A('.921')**64)>A('.005') and A('.9205')**64<A('.005')
emit('simultaneous upper',1-A('.005')**(A(1)/64))
for d in [A('.25')]:
    q=(1-d)**3*(1+d)
    emit('geometry q selective',q,q/(2-q))
for n in [64,128,256,512,1024,2048]:
    for k in (1,n//64):
        q=A(16)**(-2*k)
        emit('flags n repeats Helstrom',n,k,q/(2*(1+(1-q).sqrt())))
# Exact past layer comparison of two 309 controls. Only top two profiles differ.
def profiles(t):
    m=[(1<<i)-1 for i in range(4)]+[15+(b<<4) for b in (0,0,1,t)]+[255]
    out=[]
    for i,b in enumerate(m):
        a=[0]*4
        for j in range(i):
            if b>>j&1:
                d=sum((b>>k)&(m[k]>>j)&1 for k in range(j+1,i))
                if d<4:a[d]+=1
        out.append(tuple(a))
    return out
from collections import Counter
P,S=profiles(2),profiles(7)
print('profiles',P,S)
assert sum((Counter(P)-Counter(S)).values())==2
assert all(sum(x)==sum(y) for x,y in zip(zip(*P),zip(*S)))
