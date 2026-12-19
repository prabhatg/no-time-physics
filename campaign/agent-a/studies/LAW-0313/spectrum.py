"""Open-chain and spatial-ring static energy. Compute all energies in quarter-Casimir units."""
from functools import lru_cache
from collections import Counter
from flint import arb as A,ctx
ctx.prec=180
zero=(0,0)
reps={3:(1,0),8:(1,1),6:(2,0)}
def C(t):
    p,q=t
    return p*p+q*q+p*q+3*(p+q)
def dim(t):
    p,q=t
    return (p+1)*(q+1)*(p+q+2)//2
def star(r):return r[::-1]
def times(t,dual=False):
    p,q=star(t) if dual else t
    return [star(a) if dual else a for a in [(p+1,q),(p-1,q+1),(p,q-1)] if min(a)>=0]
@lru_cache(None)
def fusion(x,y):
    p,q=y
    if y==zero:return {x:1}
    if q>p:return {star(z):m for z,m in fusion(star(x),star(y)).items()}
    z=(p-1,q);out=Counter()
    for t,n in fusion(x,z).items():
        for u in times(t):out[u]+=n
    for u in times(z):
        if u!=y:out.subtract(fusion(x,u))
    assert min(out.values())>=0
    assert sum(dim(u)*n for u,n in out.items())==dim(x)*dim(y)
    return dict(+out)
def price(y,alt):
    if not alt:return C(y)
    return {0:0,4:4,9:8,10:8}.get(C(y),10**6)
@lru_cache(None)
def site(l,r,t,alt):
    return min(price(y,alt) for z in fusion(l,star(r)) for y in fusion(z,t))
def labels(cap):return [(i,n-i) for n in range(cap+1) for i in range(n+1)]
def solve(W,ext,b,alt=False,cycle=False,cap=4):
    X=labels(cap)
    inf=10**8
    best=(inf,[])
    for start in X if cycle else [zero]:
        dp={start:(0,[])}
        for j in range(W+int(not cycle)):
            t=ext.get(j,zero);nxt={}
            for r in ([start] if j==(W-1 if cycle else W) else X):
                val,l=min((v+b*site(l,r,t,alt)+C(r),l) for l,(v,_) in dp.items())
                nxt[r]=(val,dp[l][1]+[r])
            dp=nxt
        best=min(best,dp[start])
    return best
def delta(b,alt):
    z=A(3)**(-4*b)
    if alt:return 18*z+136*z*z
    # s=p+q >=3. d <= (s+2)^3/8, Casimir*4 >= 3s^2/4+3s.
    a=A(3).log()
    def first(s):return A(s+1)*(s+2)**6/64*(-a*b*(3*A(s)**2/4+3*s)).exp()
    assert first(4)/first(3)<A(1)/10
    return 18*z+64*A(3)**(-9*b)+72*A(3)**(-10*b)+first(3)*10/9
def margin(b,alt=False):
    d=delta(b,alt)
    assert 0<d<1
    return ((1+d)/(1-d)).log()/(4*A(3).log())
def show(*args):print(*(x.str(13) if isinstance(x,A) else x for x in args))
if __name__=='__main__':
    for alt,b in [(False,3),(False,1),(False,5),(True,3)]:
        e=margin(b,alt)
        show('alternate b/a delta per-link-error',int(alt),b,delta(b,alt),e)
        for name,t in reps.items():
            m=solve(24,{2:t},b,alt)[0]
            assert m==min(b*price(t,alt),8*b+4)
            print('single',int(alt),b,name,m/4)
            for R in range(1,21):
                W=R+4; pred=min(C(t)*R,4*R+8*b,2*m)
                for w,x in [(W,2),(R,0),(24,1)]:
                    assert solve(w,{x:t},b,alt)[0]==m
                    pair,path=solve(w,{x:t,x+R:star(t)},b,alt)
                    assert pair==pred
                    if w==W and x==2:
                        show('pair alternate b/a rep R E error',int(alt),b,name,R,pair/4,W*e)
                if 2<=R<=10 and b==3 and not alt:
                    ring=solve(2*R,{0:t,R:star(t)},b,cycle=True)[0]
                    assert ring==min(pred,8*R)
                    show('ring rep W E error',name,2*R,ring/4,2*R*e)
            if b==3 and not alt:
                for R in (3,5,8,12):
                    assert solve(R+4,{2:t,2+R:star(t)},b,cap=6)[0]==min(C(t)*R,4*R+8*b,2*m)
    for name,r in reps.items():print('screen with 3bar',name,sorted(fusion(r,(0,1)).items()))
    assert margin(3)*24<A('.0004')
