"""Two marked modes. Bound all omitted Poisson weights with a geometric series."""
from flint import arb as R,ctx
from math import factorial,isqrt
ctx.prec=196
def G(h,f):return (1+h*f*f).log()/2
def decimal(x):
    assert x.rad()<R('1e-26')
    return '%.12g'%float(x)
shape=[]
print('mean count, lambda, mean B action, mean sample action, mean K action, relative action error, mean B derivative, sample derivative, relative derivative error')
for mu in [1,16,256,4096]:
    eps=R(1)/mu
    prob=R(-mu).exp()
    q=[R(1),R(0),R(0),R(0)]
    w=[1,-9,16,-8]
    def f(q):return sum(x*y for x,y in zip(q,w))
    slots=[1,4]
    H=[R(k)/(1+k)**2/256 for k in slots]
    L=[R(0),R(0)];d=[R(0),R(0)]
    m=t=R(0)
    dd=[R(0),R(0)]
    nmax=mu+20*isqrt(mu)+90
    for n in range(nmax+1):
        y=f(q)
        q=[v*(1-eps)+u*eps for u,v in zip([R(0)]+q,q)]
        r=f(q)
        s=f([v*(1-eps)+u*eps for u,v in zip([R(0)]+q,q)])
        m+=prob*y;t+=prob*y*y
        for i,h in enumerate(H):
            l=G(h,y)
            L[i]+=prob*l
            dd[i]+=mu**2*prob*(G(h,s)-2*G(h,r)+l)
            d[i]+=mu*prob*(G(h,r)-l)
        prob=prob*mu/(n+1)
    tail=prob/(1-R(mu)/(nmax+2))
    assert tail<R('1e-54')
    y=-R(4)/3*R(-1).exp()
    yp=R(13)/3*R(-1).exp()
    x=1-eps
    a=[1-9*x+8*x*x-4*x**3/3,-9+16*x-4*x*x,16-8*x,-8]
    t2=(eps-2).exp()*sum(eps**i*v*v/factorial(i) for i,v in enumerate(a))
    assert abs(m-y)<R('1e-45') and abs(t-t2)<R('1e-45')
    for i,h in enumerate(H):
        k=slots[i]
        meanK=(1+(t2/(1+k)-y*y/(1+k)**2)/256).log()/2
        v=G(h,y);g=h*y*yp/(1+h*y*y)
        # 0 <= G <= 1, so increments bounded by 1
        qu=L[i]+R(0,tail.upper());dq=d[i]+R(0,(mu*tail).upper())
        assert v<qu<meanK
        ypp=R(2)/3*R(-1).exp()
        baseline=h*(yp**2+y*ypp)/(1+h*y*y)-2*g**2
        changed=dd[i]+R(0,(2*mu**2*tail).upper())
        shape.append((mu,k,*map(decimal,[baseline,changed,changed/baseline-1])))
        print(mu,k,*map(decimal,[v,qu,meanK,qu/v-1,g,dq,dq/g-1]))
print('fixed total mean count deformation per mark pair, mu lambda baseline actual second derivatives relative error')
for row in shape: print(*row)
# Exploratory fixed TOTAL cardinality. At u=0 the first-block count is Bin(2mu,1/2).
print('fixed cardinality, mu lambda mean transfer, baseline and sample mean second derivative')
for mu in [1,16,256,4096]:
    n=2*mu
    eps=R(1)/mu
    prob=R(2)**(-n)
    q=[R(1),R(0),R(0),R(0)]
    F=[R(0),R(0),R(0)]
    Q=[R(0),R(0)]
    for j in range(n+1):
        y=f(q)
        q=[v*(1-eps)+u*eps for u,v in zip([R(0)]+q,q)]
        fac=[1,2*j-n,(2*j-n)**2-n]
        for k in range(3):F[k]+=fac[k]*prob*y
        for i,h in enumerate(H): Q[i]+=fac[2]*prob*G(h,y)
        prob=prob*(n-j)/(j+1)
    y,yp,ypp=F
    for k,h,s in zip(slots,H,Q):
        g=h*y*yp/(1+h*y*y)
        baseline=h*(yp**2+y*ypp)/(1+h*y*y)-2*g*g
        print(mu,k,*map(decimal,[y,baseline,s]))
