"""Arb thermal and k-cell enclosures. No floating point index decision is trusted."""
from flint import arb as A,ctx
from bisect import bisect_right
ctx.prec=128
def show(label,w,d=7):
    i=int((w*10**d).lower().floor().unique_fmpz())
    j=int((w*10**d).upper().ceil().unique_fmpz())
    print(label,'[%d,%d]e-%d'%(i,j,d))
pi=A.pi()
pc,mp,sun=map(A,['3.085677581e18','1.67262e-24','1.98847e33'])
n=A('.0012')+280000*sun/mp/(4*pi/3*(350*pc)**3)
conv=A('624.150907446')*A('.938272')*A('6.582119569e-25')*10**50/3
atoms=420000*sun/mp
var=atoms/(2*pi*A('1.5e20'))-(140*pc)**2/(8*A(2).log())
eff=atoms/(4*pi*var)**(A(3)/2)
h=A('7.1')
u=(A(7552)/6000)**(A(3)/5)
v=(118348*(1/A(7552)-1/A(6000))).exp()
def power(T,g):
    if g:
        return conv*eff*(A(10)**A('-29.1')*T**A('.6')+A('7.5e-21')*(-118348/T).exp()/(1+(T/100000).sqrt()))
    return conv*A('1e-30')/n*((7-A('14.6')*v)*(T/6000)**A('.6')+(A('14.6')-7*u)*(118348*(1/A(7552)-1/T)).exp())/(1-u*v)
def make(g,N=96000):
    x,e,vs=(A('9.1'),A('.3'),(0,3,6)) if g else (h,A('.4'),(0,2,4))
    win=2*power(A(6000),g)
    for vel in vs:
        top=x+A(2).sqrt()*A('.95').erfinv()*e
        show('97.5%% g%d v%d'%(g,vel),power(6100*(top**2-vel**2)/h**2,g),9)
    # Enclose the integral on each thermal slab by a likelihood range times delta power.
    # Keep separate prefix sums of lower and upper step functions to cancel common slabs.
    a=[A(0)];lo=[A(0)];hi=[A(0)];weights=[]
    for j in range(N):
        t=A(12)*(j+1)/N
        s=t.union(A(12)*j/N)
        w=sum(((-(((s if b==0 else (s*s+b*b).sqrt())-x)/e)**2/2).exp()) for b in vs)/len(vs)
        end=power(6100*(t/h)**2,g)
        assert end>a[-1]
        lo.append(lo[-1]+w.lower()*(end-a[-1]))
        hi.append(hi[-1]+w.upper()*(end-a[-1]))
        weights.append(w)
        a.append(end)
    assert a[-1]>100+win
    keys=list(map(float,a))
    def prefix(z,upper):
        # Bisect is a hint. Clamp at the local boundary using interval min/max.
        i=max(0,bisect_right(keys,float(z))-2)
        if not z.is_zero():assert z>a[i]
        assert z<a[i+2]
        r=hi[i] if upper else lo[i]
        for j in (i,i+1):
            w=weights[j].upper() if upper else weights[j].lower()
            r+=w*(z.min(a[j+1])-a[j]).max(0)
        return r
    def bound(l,r):
        # All windows [k,k+win] contain [r,l+win], contained by [l,r+win].
        lower=(prefix(l+win,False)-prefix(r,False))/win
        upper=(prefix(r+win,True)-prefix(l,True))/win
        return lower.max(0).union(upper)
    return bound
X,Y=make(0),make(1)
a=A(0)
null=X(a,a)*Y(a,a)
show('null',null,9)
total=A(0)
probes={}
for j in range(1,50001):
    b=A(j)/500
    total+=X(a,b)*Y(a,b)/500
    if j in [50,3500,6000,50000]:
        probes[j]=total
        if j in [50,50000]:
            show('joint Z1 to '+str(j),total/b,10)
            show('BF01 to '+str(j),null*b/total,6)
    a=b
for j in (3500,6000):show('CDF at '+str(j//500),probes[j]/total)
assert 100*null/total>10
assert probes[3500]/total<A('.95') and probes[6000]/total>A('.95')
