from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rows import rows,P,A,B
from flint import ctx
import z3 as z
ctx.prec=192
def show(*xs):print(*[x.str(13) if isinstance(x,A) else x for x in xs])
def measure(n):
    m=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        assert 0<a<U<1 and h==0
        C=2*H
        D=2*(H-y)
        for k in range(n+1):
            m[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [v/B for v in m]
m0,m1,m2,m3,m4=measure(4)
r=m3/m2
assert 0<r<1 and m0.contains(1)
show("M2, M3, r",m2,m3,r)
# Lower and upper Darboux sums using a fractional mesh within each threshold interval
def cut(S,N,h,lo=A(0),hi=A(1)):
    stop=min(S/4,hi)
    if stop<=lo:return A(0),A(0)
    step=(stop-lo)/N
    bl,bu,tl,tu=[A(0)]*4
    for i in range(N):
        a=lo+i*step
        b=lo+(i+1)*step
        lower=a.sqrt()*(a-lo).sqrt()**3*(1-4*b/S).sqrt()**3 if 0<i<N-1 else A(0)
        upper=b.sqrt()*(b-lo).sqrt()**3*(1-4*a/S).sqrt()**3
        bl+=lower
        bu+=upper
        tl+=lower*(1+a-r)
        tu+=upper*(1+b-r)
    return tuple(v*step*h/B for v in (bl.union(bu),tl.union(tu)))
def panel(S,N):
    result=list(cut(S,N,P))
    for a,U,y,H,j,h in rows:
        assert h==0
        b,t=cut(S,N,j,a,U)
        result[0]+=b
        result[1]+=t
    return result
for N in (128,1024):
    for s in (1,2,3):
        a,c=panel(A(s)*99/100,N)
        b,d=panel(A(s)*101/100,N)
        show('cells, S, union base and tilt, robust gap lower',N,s,a.union(b),c.union(d),a.lower()-d.upper())
        assert a-d>A(".0002")
        if N==1024:show("base bounds, tilt bounds",a.lower(),b.upper(),c.lower(),d.upper())
# Add unit flat piece in [.8,.9], remove fraction 217/271 in [.9,1]
k=A(217)/271
def late(lo):
    a=A(lo)/10
    step=A(1)/10240
    out=A(0)
    for i in range(1024):
        x=(a+i*step).union(a+(i+1)*step)
        out+=step*x*x*(1-x/2).sqrt()**3
    return out*P/B
gap=late(8)-k*late(9)
change=7*P*(1-k)/(14400*B*A.pi()**2)
show("S8 difference, weak coefficient difference",gap,change)
assert gap>A('.00071') and change>0
show('S8 endpoints',gap.lower(),gap.upper())
assert 0<k<1
cap=(P+sum(j for _,_,_,_,j,h in rows))/B
low=cap*A('.001')/192
high=m2/20000
show('density cap, low/high missing integral, fractional error cap',cap,low,high,(low+high)*140/m0)
assert (low+high)*140/m0<A('.00657')
def reject(tag,*extra):
    s=z.Solver();s.add(*extra)
    v=s.check()
    print(tag,v)
    assert v==z.unsat
x,q,m,y,h,w,rho=z.Reals('x q m y h w rho')
a,b,c,d=z.Reals('a b c d')
Q=a*a+b*b+c*c+d*d
L=2*m-2*y
reject('seagull removal',m>0,L==Q*w,-2*y*a-Q*w*a==0,a!=0)
reject('charge reversal and momentum contraction',L==Q*w,
       q*q*(a*(L-a*a*w)-b*b*a*w-c*c*a*w-d*d*a*w)!=0)
reject('sheet exchange',q!=0,q*q*(L-a*a*w)!=(-q)*(-q)*(L-a*a*w))
reject('compensation',w>0,w*h==1,w*h*rho!=rho)
reject('support',x>=z.Q(4,5),q<=z.Q(303,100),q>4*x)
reject('moment preservation',z.Q(9**3-8**3,3000) != z.Q(217,271)*z.Q(10**3-9**3,3000))
reject('unitary time cut',q>0,m>=0,4*m<=q,0<=y,y*y*q==q-4*m,z.Or(y**3<0,y**3>1))
reject('tilt sign',x<y,h>=w,(x-y)*(h-w)>0)
reject('finite precision',x-y>z.Q(2,10000),x-z.Q(1,10000)<=y+z.Q(1,10000))
