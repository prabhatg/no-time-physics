from labs import *
from scipy.integrate import cumulative_simpson,quad
from scipy.interpolate import PchipInterpolator
from fractions import Fraction as F
from flint import arb as A,ctx
ctx.prec=180
# The future subdiamond's normalized optical coordinate is itself Beta(2,2).
def mean(f):
    return quad(lambda w:6*w*(1-w)*f(w),0,1,epsabs=1e-13)[0]
def bench(t):
    f=lambda w:(1+t*w*w)**-2
    v=mean(f)
    q=mean(lambda w:f(w)*(1-w)**2*mean(lambda y:f(w+(1-w)*y)))/(3*v*v)
    return v,q,mean(lambda w:w*w*f(w))/v
def exact(x):
    # Joint ordered-pair integrals via the alternating series for both weights.
    # E[w^i y^j] for y>=w on ordered pair = E[(w/y)^i] E[y^(i+j)]
    # y ~ Beta(4,2), w/y ~ Beta(2,2).
    t=F(x)
    m=lambda i:F(6,(i+2)*(i+3))
    n=lambda i:F(20,(i+4)*(i+5))
    b=[(-t)**i*(i+1) for i in range(24)]
    E=t**24*25
    v=sum(a*m(2*i) for i,a in enumerate(b))
    p=sum(a*b[j]*m(2*i)*n(2*(i+j)) for i,a in enumerate(b) for j in range(24))
    # even number of terms gives lower partial sum, each factor lies in [0,1].
    lo=p/(10*(v+E)**2);hi=(p+2*E)/(10*v**2)
    return v,lo,hi
m=F(3,10)
assert -2*(F(1,7)+F(10,21))+4*m==-F(4,105)
assert 4*(F(1,7)-m*m)==F(37,175)
g=np.random.default_rng(305888)
N=128;K=1024
Q=g.random((K,N));X=1-np.sqrt(g.random((K,N)));Y=g.random((K,N));angle=g.random((K,N))*2*pi
def table(t,n):
    w=np.linspace(0,1,n+1)
    V=cumulative_simpson(6*w*(1-w)/(1+t*w*w)**2,x=w,initial=0)
    return PchipInterpolator(V/V[-1],w)(Q)
base=None
for tx in ['0','.04','.16']:
    t=float(tx);v,q,w2=bench(t)
    v0,l,h=exact(tx)
    assert h-l<F(1,10**15) and abs(float(l)-q)<1e-12 and abs(float(v0)-v)<1e-12
    print('integral',tx,'%.12g %.12g %.12g'%(v,q,w2),'q interval',l,h)
    w=table(t,32768);err=abs(w-table(t,16384)).max()
    print('quantile error','%.7g'%err)
    v=(1-w)*X+(1-X)*Y
    rad=np.sqrt(2*w*(1-w)*X)
    rows=[]
    for i,(a,b,x,y) in enumerate(zip(w,v,rad*np.cos(angle),rad*np.sin(angle))):
        dw=a[:,None]-a;dv=b[:,None]-b
        R=((dw>0)&(dv>0)&(2*dw*dv>(x[:,None]-x)**2+(y[:,None]-y)**2)).astype(float)
        ids=np.argsort(a)
        R=R[np.ix_(ids,ids)]
        H=R@R
        B=R*(3*(H==0)-4*(H==1))*unit
        L=(1+c*U)*B
        T=B;j=1
        while T.any():
            j+=1;T=T@B
            L+=(-1)**(j+1)*c*U**j/(j*r**(2*j-2))*T
        if i<3:assert abs(L-getL(R)).max()<1e-10
        rows.append([R.sum()*2/(N*(N-1)),np.mean(a*a),d+(L*L).sum()/(4*d*N)])
        print('draw',tx,i,*['%.10g'%s for s in rows[-1]])
    rows=np.asarray(rows)
    if base is None:base=rows
    for name,a in [('raw',rows),('paired',rows-base)]:
        print(name,tx,*['%.9g'%s for s in [*a.mean(0),*(a.std(0,ddof=1)/sqrt(K))]])
