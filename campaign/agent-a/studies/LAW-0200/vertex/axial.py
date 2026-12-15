"""Independent direct spectral sums for rounded W16. No external fit inputs."""
from flint import arb as A, ctx
import numpy as np
ctx.prec=135
n=32
a=A.pi()/8
V=(2*n*a)**3

def jets(i):
    t=i*A.pi()/n
    s,c=t.sin_cos()
    if i in (0,n): s=A(0)
    r=2+c
    b=3*(2+a.cosh())/r
    e=(b-2).acosh()
    # cosh(e)+2=b, differentiate twice in t
    de=b*s/(r*e.sinh())
    dde=(b*(c+2*s*s/r)/r-(b-2)*de*de)/e.sinh()
    return (e/a)**2-1, 2*e*de/a, 2*(de*de+e*dde)
g,d,h=map(list,zip(*(jets(i) for i in range(n+1))))
r=range(n+1)
w=lambda i: 1 if i in (0,n) else 2
idx=lambda i: min(i%(2*n),-i%(2*n))

def bounds(z,scale=10**10):
    m=round(float(z)*scale)
    assert abs(z*scale-m)<1
    return m

U=Y=H=C=D=A(0)
rows=[]
for i in r:
    for j in r:
        x=[(1+g[i]+g[j]+g[l]).sqrt() for l in r]
        for l in r:
            y=x[l]
            v=w(i)*w(j)*w(l)/y
            f=v*d[i]*d[i]/(16*y**4)
            Y+=f
            H+=5*f*d[j]*d[j]/(4*y*y)
            U+=v
            C+=v*h[i]/2
            D+=4*f*y*y
        if i not in (0,n): rows.append((x,w(i)*w(j)*d[i]*d[i]/(2*V)))
beta=(Y-H)/(U*a*a)
assert beta>0
twist=(C-D)/V
print('beta,twist,K,H,tadpole (ticks of 1e-10)')
print(*map(bounds,[beta,twist,Y/V,H/V,U/V]))
print('rounded,P,delta,subtracted,static,c,pass (- denotes no pole)')
for q in (1,2,4,8):
    f=2*q
    levels=[(1+g[idx(l)]).sqrt()+(1+g[idx(l+2*f)]).sqrt() for l in range(2*n)]
    # Bound the min explicitly, including ties.
    edge=A(min(t.lower() for t in levels)).union(min(t.upper() for t in levels))
    s2=[]; res=[]
    for x,v in rows:
        for l in r:
            u,y=x[idx(l-f)],x[idx(l+f)]
            s2.append((u+y)**2)
            res.append(w(l)*v/(u*y*(u+y)))
    assert all(t>edge*edge for t in s2)
    E,F=np.array(s2,dtype=float),np.array(res,dtype=float)
    k=2*(a*q/2).sin()/a
    def shift(c):
        z=(q*c)**2
        return sum(v*z/(e-z) for v,e in zip(res,s2))
    limit=shift(edge/q)
    bare=C/V-sum(res)
    for trial,number in enumerate((beta,A(235164)/10**8)):
        cache={}
        for name,delta in [('null',None),('0',A(0)),('1/2',A(1)/2),('1',A(1))]:
            factor=(1-delta+delta*(a*q).cos())**2 if delta is not None else A(0)
            for sub in (1,0):
                M=bare-sub*twist+number*a*a*U/V*k*k*factor
                assert M>0
                entry=[trial,q,name,sub,bounds(M)]
                if M>limit:
                    print(*entry,'-',0)
                    continue
                assert M<limit
                lo,hi=0,float(edge)/q
                for _ in range(52):
                    c=(lo+hi)/2
                    z=(q*c)**2
                    if float(M)>np.sum(F*z/(E-z)): lo=c
                    else: hi=c
                m=round(lo*10**10)
                def check(key):
                    if key not in cache:
                        speed=A(key)/10**10
                        assert 0<speed and speed*q<edge
                        cache[key]=shift(speed)
                    return cache[key]
                assert check(m-1)<M<check(m+1)
                assert abs(abs(m-10**10)-10**8)>1
                print(*entry,m,int(abs(m-10**10)<10**8))
# Extra challenge uses both parent rounding and ideal soft match.
round_beta=A(235164)/10**8
assert abs(beta-round_beta)<A(1)/(2*10**8)
print('mixed static shift, flux density floor, quarter-flux floor (ticks of 1e-10)')
for b in (beta,round_beta):
    change=4*b*U/V
    mass=4*b/(a*a)
    lower=mass/(2*(1+3*g[n]+mass).sqrt())/a**3
    assert change>A('.023') and lower>A('.04')
    quarter=mass/4/(2*(1+3*g[n]+3*mass/4).sqrt())/a**3
    assert quarter>A('.009')
    print(bounds(change),bounds(lower),bounds(quarter))
