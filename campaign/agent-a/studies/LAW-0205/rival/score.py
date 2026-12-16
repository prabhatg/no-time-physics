from flint import arb as A,ctx
from fractions import Fraction as R
from math import factorial as f,prod
ctx.prec=200
# Independent expansion using the exact moments of g and g(1−2v)^2.
rows=[(R(1,2),64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]
def moment(n):
    j=R(f(n)**2,f(2*n+1))
    return j*sum((R(s-2*d,2*n+3)+d)/x**(n-1) for x,s,d in rows)/n/(n-1)
coeff=[A(str(moment(n))) for n in range(2,103)]
def wave(q):
    assert q>0 and q<=1
    s=sum(v*(-q)**n for n,v in enumerate(coeff[:-1],2))
    return 1+(s+A(0,coeff[-1]*q**102))/(8*A(2).log()/3)
def ticks(x,n=12):return int((x*10**n).floor().unique_fmpz())
def log(tag,*v):print(tag,*[ticks(x) for x in v])
q=[A(1)/d for d in (64,16,4,1)]
w=[wave(x) for x in q]
p1=w[2]-4*w[1]+3;p2=w[3]-4*w[2]+3
log('paired lower 1e−12',p1,p2)
assert p2>1/A(9)+A('.05')
a=lambda y:12/((y+1)*(y+4))
b=lambda y:192/((y+4)*(y+16))
def solve(eps):
    lo=1;hi=10**31
    for _ in range(120):
        if hi-lo==1:break
        j=(lo+hi)//2
        v=A(j)/10**28
        z=(1-eps)*(a(v)+b(v))-p1-p2
        if z>0:lo=j
        else:assert z<0;hi=j
    xl=A(lo)/10**28;xh=A(hi)/10**28
    assert (1-eps)*(a(xl)+b(xl))>p1+p2>(1-eps)*(a(xh)+b(xh))
    y=xl.union(xh)
    t=y/16
    E=((1-eps)*a(y)-p1)/5
    assert E>0 and E<A('.01')
    X=lambda z:(t+eps*z)/(t+z)
    s=(X(q[1])-w[1]+E)/q[1]
    log("t E slope for "+("1/20" if eps>0 else "0"),t,E,s)
    if eps>0:
        assert t/eps>2
        assert ((1-eps)/eps-19).contains(0)
        log("physical squared mass at residue 19",t/eps)
    else:
        L=32*(y+1)**2*(y+10)
        M=(y+16)**2*(2*y+5)
        lower=(M*p2-L*p1-2880)/(5*(L+M))
        assert abs(E-lower)<A('1e-25')
        log('dual',L/M,2880/M,lower)
    for j,(z,u) in enumerate(zip(q,w)):
        target=u+s*z; r=X(z)-target
        assert target>0
        if j:assert (r-(-1)**j*E).contains(0) and abs(r-(-1)**j*E)<A('1e-25')
        else:assert abs(r)<E
        log('wave X tower error relative',X(z),target,r,r/target)
    return t,s
for eps in (A(0),1/A(20)):t,s=solve(eps)
log('zero slope excess at Q=1',w[-1]-1)
assert w[-1]>A('1.01')
def readout(z,slope=0):
    a=(slope+A(".25"))/2
    W=1-z*a
    for j,x in enumerate(q):
        h=1/(w[j]+x*slope)-x/4
        assert h>0
        W+=z*z*(h.sqrt()-1+x*a)/x**2*prod((z-u)/(x-u) for u in q if u!=x)
    return W
def contact(z):return 1/(readout(z)**2+z/4)
for z,u in zip(q,w):
    d=contact(z)-u
    assert d.contains(0) and abs(d)<A('1e-24')
    log('contact X and target',contact(z),u)
z=9/A(16)
log('extra Q=9/16 X tower error relative',contact(z),wave(z),contact(z)-wave(z),contact(z)/wave(z)-1)
print('exploratory slope shift')
s-=A('.003')
log('adjusted slope',s)
for z,u in zip(q,w):
    v=(t+eps*z)/(t+z)
    r=v/(u+s*z)-1
    log('adjusted relative',r)
    assert abs(r)<A('.01')
log('excess at Q=1 given Einstein .5 wave',p2-A('.04'))
assert p2-A('.04')>A('.40')
def hidden(z):
    W=readout(z)+100*z*z*prod(z-u for u in q)
    return 1/(W*W+z/4)
for x,u in zip(q,w):
    d=hidden(x)-u
    assert d.contains(0) and abs(d)<A('1e-24')
z=9/A(16)
log('hidden reading k=.75',hidden(z),hidden(z)/wave(z)-1)
cal=A('-.119146')
def preserve(z):
    return 1/(readout(z,cal)**2+z/4)
for j,(x,u) in enumerate(zip(q,w)):
    target=u+cal*x;d=preserve(x)-target
    assert d.contains(0) and abs(d)<A("1e-24")
    if j in [1,2]:assert abs(target-1)<A(".01")
    log('calibrated contact X target',preserve(x),target)
log('calibrated extra k=.75 X target',preserve(z),wave(z)+cal*z)
