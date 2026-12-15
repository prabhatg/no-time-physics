import numpy as np
from scipy.special import iv
from scipy.stats import binom
from math import sin,sqrt
c=4/sqrt(6)
p=sin(c/2)**2
w=np.array([1,-9,16,-8])
def kernel(e):
    n=np.arange(256)
    return c*e**1.5*sum(binom.pmf(j,n,e)*wj for j,wj in enumerate(w))
def draw(g):
    a=[]
    while len(a)<256:
        q=g.uniform(-1,1,(2048,4))
        a.extend(q[np.linalg.norm(q[:,1:],axis=1)<1-np.abs(q[:,0])].tolist())
    return np.array(a[:256])
def count(R):
    A=R.astype(float)
    P=A@A
    return np.bincount(P[R].astype(int),minlength=256),np.sum((P>0)&~R)
def orders(P):
    t,x,y,z=P.T
    dt,dx,dy,dz=(i[:,None]-i for i in (t,x,y,z))
    a=t-z
    m=(a[:,None]+a)*np.pi
    d=dt-dz
    h=.01*np.cos(m)
    # Fourier-Bessel form of the interval averages, tail beyond n=6 below 4e-20.
    A=iv(0,.01)
    B=A
    for j in range(1,7):
        v=2*iv(j,.01)*np.cos(j*m)*np.sinc(j*d)
        A=A+(-1)**j*v
        B=B+v
    R=(dt>0)&(dt*dt>dx*dx+dy*dy+dz*dz)
    H=(dt>0)&(dt*dt>(1+h)*dx*dx+(1-h)*dy*dy+dz*dz)
    Q=(dt>0)&(dt*dt>dx*dx/A+dy*dy/B+dz*dz)
    return R,H,Q
def calc(seed):
    g=np.random.default_rng(seed)
    data=[]
    with open('routing%d.dat'%seed,'w') as f:
        print('run midbad exactbad flipsMid flipsExact disagree sparse(n:flat/mid/exact/ind)',file=f)
        for j in range(128):
            r,h,q=orders(draw(g))
            x=draw(g)
            d=x[:,None,:]-x
            u=(d[:,:,0]>0)&(d[:,:,0]**2>(d[:,:,1:]**2).sum(2))
            cs,err=zip(*(count(R) for R in (r,h,q,u)))
            assert err[0]==err[2]==err[3]==0
            vals=[err[1],err[2],np.sum(r!=h),np.sum(r!=q),np.sum(h!=q)]
            data.append([*vals,*cs])
            print(j,*vals,*[str(k)+':'+','.join(str(i) for i in b) for k,b in enumerate(zip(*cs)) if sum(b)],file=f)
    print('seed',seed,'mid/exact transitivity errors, flips, disagreement sums',*(sum(row[i] for row in data) for i in range(5)))
    print("e SDmid Vmid SDexact Vexact SDind Vind")
    r,h,q,u=np.array([row[5:] for row in data]).transpose(1,0,2)
    for e in (1,.5,.2,.1,.05,p,p**2,p**4):
        v=kernel(e)
        print('%.9f'%e,*['%.6f'%z for a in (h,q,u) for ph in [(a-r)@v] for z in (ph.std(ddof=1),abs(np.exp(1j*ph).mean()))])
if __name__=='__main__':
    calc(31415);calc(174381)
    e=p**4
    print("routing e, nonlocal length, clock normalization",e,e**(-.25),sqrt(e))
    print("n generator, traced phase, visibility")
    for n in (0,1,2,3,4,8,12,32,64):
        t=c*e**1.5
        prob=binom.pmf(np.arange(4),n,e)
        F=1+prob@(np.exp(-1j*t*w)-1)
        print(n,*['%.10f'%z for z in (-kernel(e)[n],np.angle(F),abs(F))])
