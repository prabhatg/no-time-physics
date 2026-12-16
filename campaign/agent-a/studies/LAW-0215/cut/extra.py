from principal import A,C,pi,ctx,pr
from math import factorial
ctx.prec=440
N=160
c=[None];b=[None]
for j in range(1,N+2):
    u=A(j+1)/2
    c.append(u.gamma()/pi.sqrt()/4**j/factorial(j-1)/factorial(j))
    b.append(u.digamma()/2-A(j).digamma()-A(j+1).digamma()-A(4).log())
def coeff(j,k):
    p=(j-1)**2 if k else 1
    r=2*(j-1) if k else 0
    return c[j]*p,c[j]*(p*b[j]+r)
for k in [0,1]:
 for s in map(A,[1,4,16,32,64,128,256,512,1024]):
    assert 1024**2*(N+2)**3/(32*N*(N+1)*(N+2)*N**3)<.5
    d=2*sum(c[j]*s**j*30*j**3 for j in [N,N+1])
    F=C(1)+C(A(0,d),A(0,d))
    log=C(s.log(),pi)
    for j in range(1,N):
        a,b0=coeff(j,k)
        F+=(-s)**j*(a*log+b0)
    pr(str(k),s,-F/s)
    if (k==0 and s==1) or (k==1 and s==16): assert (-F/s).imag>0
    if k==1 and s==1: assert (-F/s).imag<0
# Outer semicircle and entire exterior majorant
d=(pi/8).sin()
R=128
bound=4/pi.sqrt()/R**2*(8/d**3+12*384/(d**7*R**2)+4*1474560/(d**11*R**4))
pr('exterior bound',bound)
assert bound<A(1)/2
# Re L(-s+i0) on [4,128] from recentered Taylor polynomials
from math import comb
def translate(p,h):
    return [sum(p[j]*comb(j,r)*(-h)**(j-r) for j in range(r,len(p))) for r in range(len(p))]
def evaluate(p,x):
    y=A(0)
    for v in reversed(p): y=x*y+v
    return y
def scan(k):
    p,r=zip(*(coeff(j,k) for j in range(1,N)))
    e=2*sum(c[j]*R**j*30*j**3 for j in [N,N+1])
    assert e<A('1e-75')
    rows=[]
    for h in (6,12,24,48,96):
        P=translate(p,h)
        V=translate(r,h)
        def refine(a,b,depth=0):
            s=A(a).union(b)
            u=h-s
            val=-1/s+evaluate(P,u)*s.log()+evaluate(V,u)+A(0,e)
            if val>-A(1)/2:
                rows.append(val.lower()); return
            assert depth<22,(a,b,val)
            t=(a+b)/2
            refine(a,t,depth+1);refine(t,b,depth+1)
        refine(2*h//3,4*h//3)
    pr(f'mode {k} cells {len(rows)} min Re L lower',min(rows))
for k in [0,1]:scan(k)
