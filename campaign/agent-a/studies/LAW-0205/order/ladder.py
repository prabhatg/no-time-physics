from rate import A,spec,rate
from ctypes import CDLL,c_int,c_void_p
import numpy as np,csv,sys
from shell import score
H=CDLL(sys.argv[1]).height
H.argtypes=[c_int,c_void_p]
H.restype=c_int
p=A(12)**4/25**4
h=rate(spec,'T')*A.pi()*2/3
a=A(1279161)/50000000
d=A(9801)/50000000
overlap=A(234639)/1250000000
# Rindler integral in centered diamond, H split between both masks
near=(A(1)/4).atanh()/8/(2*A.pi()/3)
def channel(b,r,c):return np.random.default_rng([205,4,b,r,c])
def audit(Y):
    n=len(Y)
    best=np.zeros(n,dtype=int)
    for i,(t,x,y,z) in enumerate(Y):
        T,X,U,W=Y[:i].T
        before=(t-T)**2>(x-X)**2+(y-U)**2+(z-W)**2
        best[i]=1+best[:i][before].max(initial=0)
    return best.max(initial=0)
def order(b,r,c):
    rng=channel(b,r,c)
    n=rng.poisson(float(b*h*p/4**c))
    s=rng.random(n)**.25
    T=np.where(rng.random(n)<.5,s-1,1-s)
    W=rng.normal(size=(n,3))
    X=W*(s*rng.random(n)**(1/3)/np.linalg.norm(W,axis=1))[:,None]
    Y=np.rint(np.column_stack((T,X))*10**7).astype('int64')
    Y=np.ascontiguousarray(Y[Y[:,0].argsort()])
    assert abs(Y).max(initial=0)<=10**7
    k=H(n,Y.ctypes.data)
    if r==0:assert k==audit(Y)
    return n,k
def spatial(b,u,v):
    if not u*v or max(u,v)*8>2*b*h:return -1
    def loc(x):return (1-4*(A(x)/(4*b*h)).sqrt()).sqrt()
    y=loc(v)-loc(u)
    low,high=A(27)/125,A(33)/125
    assert low<y<high or y<low or y>high
    return int(low<y<high)
def gate(x,y,t):
    if not x*y:return -1
    return int(9**4*4*y**t<=10**4*x**t<=11**4*4*y**t)
def reading(b,r):
    s,hs=order(b,r,0)
    m,hm=order(b,r,1)
    rng=channel(b,r,2)
    i,j,k=[rng.poisson(float(2*b*h*q)) for q in [a-overlap,d-overlap,overlap]]
    rng=channel(b,r,3)
    l,z=[rng.poisson(float(2*b*h*near*q)) for q in [1,2]]
    th=score(l,z,10**7)
    t,g,c=gate(s,m,1),gate(hs,hm,4),spatial(b,i+k,j+k)
    return [b,r,s,m,hs,hm,i,j,k,l,z,*th,t,g,c,min(t,g,c,*th[-2:])]
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('b r S M HS HM Aonly Bonly AB near far R1 R2 R3 wrongBose lapse agree count chain arm all'.split())
for b in [1,4,16,64]:
    for r in range(32):out.writerow(reading(b,r))
