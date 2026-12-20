import numpy as np
from scipy.special import eval_genlaguerre,j1
from math import pi,sqrt,sin,cos
rng=np.random.default_rng(344001)
h=.25;d=.1
def hop(n):
    r=np.sqrt(rng.random(n));u=rng.uniform(-1,1,n);az=rng.uniform(0,2*pi,n)
    v=r*np.sqrt(1-u*u)
    return r,r*u,v*np.sin(az),v*np.cos(az)
def target(p,m):
    w=sqrt(p*p+m*m)
    amp=np.sinc(w*d/(2*pi))**2/w
    return amp*np.sin(w*h*np.arange(1,4)),amp
def quad(p,m):
    t=d*(np.arange(16)+.5)/16
    r=(np.arange(64)+.5)/64
    s=t[:,None,None]-t[None,:,None]+h*np.arange(1,4)
    R=s[...,None]*r
    y=m*s[...,None]*np.sqrt(1-r*r)
    j=np.ones_like(y) if m==0 else 2*j1(y)/y
    return (s*np.sinc(p*s/pi)-m*m*s/2*np.mean(R**2*j*np.sinc(p*R/pi),-1)).mean(axis=(0,1))
def draw(n):
    role=rng.integers(3,size=n)
    t=d*rng.random(n)
    u,x,y,z=hop(n);v,X,Y,Z=hop(n)
    dt=u+v
    l=np.maximum(0,dt**2-(x+X)**2-(y+Y)**2-(z+Z)**2)
    gate=(role==2)&(dt<=1)
    N=rng.poisson(16*l[gate])
    b=-.75*9/d*eval_genlaguerre(N,1,9/64)/(N+1)
    out=[]
    for j in range(1,4):
        r=t+j*h-u
        short=(r>=0)&(r<d)&(role!=0)
        r=(r-v)[gate]
        long=(r>=0)&(r<d)
        x2=(x+X)[gate][long]
        a=[]
        for p in pi*np.arange(1,4):
            g=.75/d*np.cos(p*x[short]).sum()
            a.append([g/n,(g+np.dot(b[long],np.cos(p*x2)))/n])
        out.append(a)
    return np.array(out)
def fmt(s):return ' '.join('%.10g'%x for x in s)
if __name__=='__main__':
    with open('trials.dat','w') as f:
        for n in [4096,65536]:
            A=np.stack([draw(n) for _ in range(64)])
            for i,row in enumerate(A):print(n,i,fmt(row.flatten()),file=f)
            for a in range(3):
                for b in range(2):
                    p=pi*(a+1);m=3*b
                    theory,amp=target(p,m)
                    G,H,I=A[:,:,a,b].T
                    C=H/(2*G)
                    ok=(G>0)&(abs(C)<1)
                    # Invalid estimates carry infinite loss, including for quantiles.
                    err=np.full(len(G),np.inf);future=err.copy()
                    err[ok]=abs(G[ok]/np.sqrt(1-C[ok]**2)/amp-1)
                    future[ok]=abs((4*C[ok]**2-1)*G[ok]-I[ok])/amp
                    oracle=abs((4*C**2-1)*G-theory[2])/amp
                    oracle[~ok]=np.inf
                    scores=[ok.mean(),np.median(err),np.quantile(err,.95,method='higher'),np.median(future),np.median(oracle)]
                    print('n p/pi m valid medX p95X medG3_meas medG3_exact pass',n,a+1,m,fmt(scores),scores[0]>=.95 and max(scores[1],scores[3],scores[4])<.01)
                    if n==65536:
                        q=quad(p,m);c=q[1]/(2*q[0])
                        print('exact quad medians std relXquad rel3quad',fmt([*theory,*q,*np.median(A[:,:,a,b],0),*A[:,:,a,b].std(0,ddof=1),abs(q[0]/sqrt(1-c*c)/amp-1),abs((4*c*c-1)*q[0]-theory[2])/amp]))
