"""Order-only ratio measurements on exact joint multinomial records."""
from math import sqrt,log,log1p,asin,atanh
import csv
import numpy as np
from scipy.stats import binom
from scipy.optimize import brentq
from scipy.integrate import quad
Klist=[0,.014589448742,.153369014729]
sizes=[4096,16384,65536,262144,1048576]
R=128

def G(x,z):
    u=z*x
    if u<.02:return x*x*(1+sum(2*u**j/(j+2) for j in range(1,11)))
    return 2*(-log1p(-u)-u)/(z*z)
def inv(f,z):
    if z==0:return sqrt(f)
    top=min(1.00001*sqrt(f),.99999/z)
    return brentq(lambda x:G(x,z)-f,0,top,xtol=1e-14)
def T(x,z):return atanh(sqrt(z*x))/sqrt(z) if z else sqrt(x)
def D(q,z):return asin(sqrt(z*q))/sqrt(z) if z else sqrt(q)
def common(x,y,q,z):
    if q<=0:return G(min(x,y),z)
    b=x+y+q*(1-z*x)*(1-z*y)
    l=2*x*y/(b+sqrt(max(0,b*b-4*x*y)))
    return G(l,z)+2*l*l*(x-l)*(y-l)/((x*y-l*l)*(1-z*l))
# Probability a random disjoint pair is comparable, from LAW-0350.
def coefficients():
    a=b=0.
    for j in range(160):
        a+=(j+1)/((j+4)*(j+5));b+=1/(j+2)
        yield a/(j+4),b/(j+4)
tab=list(coefficients())[::-1]
def P(z):
    a=b=0.
    for i,j in tab:a,b=a*z+i,b*z+j
    return float(a/b)
pmax=P(.75)
def curvature(p):
    if p<=.1:return 0.
    if p>=pmax:return .75
    return brentq(lambda z:P(z)-p,0,.75)
# Independent generating integral in a planar chart. Each constraint contributes
# an axial disk with squared radius (t-ti)^2-(x-xi)^2.
def cone(L,U,h):
    nodes=L+U
    def section(t):
        S=[(x,abs(t-a)) for a,x in nodes]
        lo=max(x-r for x,r in S);hi=min(x+r for x,r in S)
        if lo>=hi:return 0.
        cuts=[lo,hi]
        for i,(x,r) in enumerate(S):
            for y,s in S[:i]:
                if x!=y:
                    v=(s*s-r*r+x*x-y*y)/(2*(x-y))
                    if lo<v<hi:cuts.append(v)
        cuts.sort()
        area=0
        for a,b in zip(cuts,cuts[1:]):
            m=(a+b)/2
            area+=(b-a)*(min(r*r-(m-x)**2 for x,r in S)-(b-a)**2/12)
        return area/(1-h*t)**4
    # dV / (pi/24) including the chart rescaling by 1/2.
    v,e=quad(section,max(a for a,x in L),min(a for a,x in U),epsabs=2e-13,epsrel=1e-12,limit=300)
    assert e<5e-11
    return v*1.5
# Columns: clock, past X, past Y, past both, future X, future Y, future both.
W=np.array([[0,1,0,0,0,0,0],[0,0,1,0,0,0,0],[0,1,1,1,0,0,0],
            [0,0,0,0,1,0,0],[1,0,0,0,1,0,0],[0,0,0,0,0,1,0],
            [1,0,0,0,0,1,0],[1,0,0,0,1,1,1],[1,0,0,0,0,0,0],
            [0,0,0,0,0,0,0]],dtype=np.int64)
def law(z,c):
    t=.19*c
    h=sqrt(z);B=G(1,z)
    L=(-1.,0.);U=(1.,0.);X=(-t,-.2);Y=(t,.2);M=(0.,0.)
    def chord(a,b):
        return ((a[0]-b[0])**2-(a[1]-b[1])**2)/(4*(1-h*a[0])*(1-h*b[0]))
    def check(A,H):
        assert A>0 and abs(H/A-1)<1e-7,(A,H)
    check(cone([L],[U],h),B)
    def tag(A,C):
        root=L if A==[L] else U
        endpoints=C if root==L else A
        checks=[]
        for v in endpoints:
            q=chord(root,v)
            checks.append(q/(1+z*q))
        exact=G(checks[0],z) if len(checks)==1 else common(*checks,-chord(*endpoints),z)
        check(cone(A,C,h),exact)
        return exact/B
    px,py,p=[tag([L],V) for V in [[X],[Y],[X,Y]]]
    fx,fy,f,m,mx,my=[tag(V,[U]) for V in [[X],[Y],[X,Y],[M],[M,X],[M,Y]]]
    cats=[px-p,py-p,p,fx-mx,mx-f,fy-my,my-f,f,m-mx-my+f]
    cats.append(1-sum(cats))
    assert min(cats)>-1e-12
    cats=np.maximum(0.,cats);cats/=sum(cats)
    target=np.array([(-log1p(-h)/(2*h) if h else .5),D(-chord(X,Y),z)])/T(1,z)
    def independent(r):
        return 24*((1-r*r)/2+r*log(r))*G(r,z)/(B**2*(1-z*r)**4)
    check(quad(independent,0,1,epsabs=1e-12)[0],P(z))
    return cats,target

def read(values,z,separate=False):
    B=G(1,z);t=T(1,z)
    m,*a=values
    clock=T(inv(m*B,z),z)/t if m>0 else np.nan
    tips=[]
    for i in [0,3]:
        f,g,h=a[i:i+3]
        if h<=0:return np.array([clock,np.nan])
        tips.append((inv(f*B,z),inv(g*B,z),h*B))
    def rule(V):
        def gap(q):return sum(common(x,y,q,z)-h for x,y,h in V)
        if not any(min(a[i],a[i+1])>a[i+2] for i in [0,3]):return np.nan
        upper=1/z if z else 1.e3
        if gap(upper)>=0 or gap(0)<=0:return np.nan
        q=brentq(gap,0,upper,xtol=1e-14)
        return D(q,z)/t
    if separate:
        d=np.nan if min(min(a[i],a[i+1])-a[i+2] for i in [0,3])<=0 else (rule(tips[:1])+rule(tips[1:]))/2
    else:d=rule(tips)
    return np.array([clock,d])
def theory(z,c):
    cats,target=law(z,c)
    mean=cats@W
    assert max(abs(read(mean,curvature(P(z)))/target-1))<1e-7
    cov=(W.T*cats)@W-np.outer(mean,mean)
    def gradients(h):
        return np.array([(read(mean+v,z)-read(mean-v,z))/(2*h*target) for v in h*np.eye(7)])
    g=gradients(1e-8)
    coeff=np.sqrt((g*(cov@g)).sum(axis=0))
    gg=gradients(5e-9)
    assert max(abs(np.sqrt((gg*(cov@gg)).sum(axis=0))/coeff-1))<1e-5
    return cats,target,coeff
def wilson(k):
    p=k/R;f=1.96**2/R
    c=(p+f/2)/(1+f);d=1.96*sqrt((p*(1-p)+f/4)/R)/(1+f)
    return c-d,c+d
def fmt(*a):return ' '.join('%.7g'%t for t in a)
def stats(e):
    passed=sum(abs(e)<=.15);missing=sum(~np.isfinite(e))
    rr=np.sqrt(np.mean(np.nan_to_num(e,nan=1.)**2))
    print(missing,passed,fmt(*wilson(passed),rr))
    return rr
def run():
    k=max(i for i in range(R) if binom.cdf(i,R,.90)<=.025)
    print('rejectAtOrBelow size powerAt75',k,fmt(binom.cdf(k,R,.9),binom.cdf(k,R,.75)))
    print('trial columns n clippedZ then case missing pass15 WilsonLow WilsonHigh rmsInclMissing')
    with open('order.csv','w',newline='') as handle:
        w=csv.writer(handle,lineterminator='\n')
        w.writerow('branch pair n trial calibrationPairsComparable clock px py pxy fx fy fxy'.split())
        for b,K in enumerate(Klist):
            z=K*inv(5.76,K)
            for c in range(2):
                cats,target,coeff=theory(z,c)
                print('branch pair z P trueT trueD coeffT coeffD',b,c,fmt(z,P(z),*target,*coeff))
                if c:
                    # Exploratory rare-region limit for fixed unequal marginals.
                    mean=cats@W;total=0.;exact=0.
                    for i in (1,4):
                        small,large=sorted(mean[i:i+2])
                        exact+=small-mean[i+2]
                        x,y=[inv(u*G(1,z),z) for u in (small,large)]
                        c0=x*x*(1-z*y)**2*(3*y-x-2*z*x*y)/(y-x)**3/G(1,z)
                        total+=c0*T(1,z)**4
                        e=1.e-5
                        test=(G(x,z)-common(x,y,e,z))/G(1,z)/e**2
                        assert abs(test/c0-1)<.002
                    print('exploratory exclusive exact leading zeroAt65536 limitK',fmt(exact,total*target[1]**4,(1-exact)**65536,.25/sqrt(exact)))
                rows=[];missing=[]
                for n in sizes:
                    g=np.random.default_rng(35500000+1000000*b+100000*c+n)
                    match=g.binomial(n//2,P(z),size=R)
                    sample=g.multinomial(n,cats,size=R)@W
                    data=[];clip=0
                    for j,(r,m) in enumerate(zip(match,sample)):
                        w.writerow([b,c,n,j,r,*m])
                        curv=curvature(2*r/n)
                        clip+=int(curv==0 or curv==.75)
                        v=m/n
                        data.append(np.r_[read(v,z),read(v,curv),read(v,0.),read(v,z,True)[1]]/target[[0,1,0,1,0,1,1]]-1)
                    e=np.array(data).T
                    results=[]
                    for name,a in zip(['T','D','fitT','fitD','flatT','flatD','separateD'],e):
                        print(n,clip,name,end=' ')
                        results.append(stats(a))
                    rows.append(results)
                    missing.append(np.isnan(e[1]).sum())
                print('slopesLast3 T D fitT fitD last3MissingD',fmt(*np.log(np.array(rows[-1][:4])/rows[-3][:4])/np.log(16)),*missing[-3:])
                print('lastEmpiricalCoeff T D fitT fitD',fmt(*(np.array(rows[-1][:4])*sqrt(n))))
                bg=np.random.default_rng(35509000+10*b+c)
                ix=bg.integers(0,R,(2000,R))
                v=np.nan_to_num(e[:2],nan=1.)**2
                rat=np.sqrt(v[1,ix].sum(1)/v[0,ix].sum(1))
                print('lastDoverT ratio pairedBootstrap95',fmt(rows[-1][1]/rows[-1][0],*np.quantile(rat,[.025,.975])))
if __name__=='__main__':run()
