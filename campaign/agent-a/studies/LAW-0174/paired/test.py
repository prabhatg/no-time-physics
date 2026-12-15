import numpy as np
from itertools import combinations
from math import comb
from scipy.special import roots_legendre
from pathlib import Path
rng=np.random.default_rng(174380)
R,T=.49,.5
vol=2*np.pi/3
c=4/np.sqrt(6)
w=[1,-9,16,-8]
def target(e,d):
    # 3 integral (partial Omega)^2 in signature -+++, divide by ell^2 later
    a,b=roots_legendre(d)
    x=a[:,None]
    y=(a[None,:]+1)/2
    z=y*y
    f=(1-x*x)**4
    g=(1-z)**3*(1-11*z/3)
    df=-8*x*(1-x*x)**3/T
    dg=-40/3*y*(1-z)**2*(1-11*z/5)/R
    u=(1+e*f*g)
    return 3*e**2/16*4*np.pi*T*R**3/2 * np.sum(b[:,None]*b[None,:]*y*y*((f*dg)**2-(df*g)**2)/u**1.5)
def draw(n):
    t=rng.choice([-1.,1.],n)*(1-rng.random(n)**.25)
    r=(1-abs(t))*rng.random(n)**(1/3)
    a=rng.normal(size=(n,3))
    a=a/np.linalg.norm(a,axis=1)[:,None]
    return t,r,a
def warp(P,e,spin=False):
    t,r,a=P
    A=a.copy()
    F=np.maximum(1-(t/T)**2,0)**4
    h=e*F*np.maximum(1-(r/R)**2,0)**4 if spin else np.zeros_like(r)
    C,S=np.cos(h),np.sin(h)
    A[:,0],A[:,1]=C*a[:,0]-S*a[:,1],S*a[:,0]+C*a[:,1]
    q=r.copy()
    for _ in range(8):
        z=(q/R)**2
        v=np.maximum(1-z,0)
        L=1+e*F*v**4
        J=1+e*F*v**3*(1-11*z/3)
        q-=(q**3*L-r**3)/(3*q*q*J)
    assert np.max(abs(q**3*(1+e*F*np.maximum(1-(q/R)**2,0)**4)-r**3))<1.e-13
    return t,q[:,None]*A
def rel(P):
    t,x=P
    dt=t[:,None]-t
    x2=np.sum(x*x,axis=1)
    return (dt>0)&(dt*dt>x2[:,None]+x2[None,:]-2*(x@x.T))
def hist(A):
    a=A.astype(float)
    return np.bincount((a@a)[A].astype(int),minlength=len(A))
def choose(n,j):
    return comb(n,j) if 0<=j<=n else 0
def kernel(n,k):
    d=comb(n-2,k-2)
    v=[sum(z*choose(m,j)*choose(n-2-m,k-2-j) for j,z in enumerate(w))/d for m in range(n-1)]+[0]
    return c*np.sqrt(k/n)*(k-1)/(n-1)*np.array(v)
def small():
    n,k=8,5
    A=np.tri(n,k=-1,dtype=bool)
    M=np.array([kernel(n,k)])
    expected=c*np.sqrt(n*k)-(M@hist(A))[0]
    loop=0
    for p in combinations(range(n),k):
        B=A[np.ix_(p,p)]
        loop+=c*np.sqrt(n/k)*(k-hist(B)[:4]@w)
    assert abs(expected-loop/comb(n,k))<1.e-12
    for e in (.30,.03):
        assert abs(target(e,64)-target(e,96))<1.e-12
        print("bulk epsilon action times ell^2",e,"%.10g"%target(e,96))
small()
lines=[]
names=['ind0','common30','rotate30','ind30','common03','rotate03']
for n in (128,384):
    ks=list(dict.fromkeys([n,n//4,n//16,8]))
    kernels=np.array([kernel(n,k) for k in ks])
    rows=[]
    for i in range(256):
        P,Q=draw(n),draw(n)
        base=warp(P,0)
        A=rel(base)
        assert np.array_equal(A,rel((base[0],base[1][:,[1,2,0]])))
        assert np.array_equal(A,rel(warp(P,0,True)))
        H=hist(A)
        row=[]
        for p,e,s in [(Q,0,False),(P,.30,False),(P,.30,True),(Q,.30,False),(P,.03,False),(P,.03,True)]:
            B=rel(warp(p,e,s))
            row.append(kernels@(H-hist(B)))
        rows.append(row)
        for k,v in zip(ks,np.array(row).T):
            lines.append('%d %d %d '%(n,k,i)+' '.join('%.10g'%x for x in v))
    rows=np.array(rows)
    for j,name in enumerate(names):
        e=0 if j==0 else .30 if j<4 else .03
        ideal=target(e,96)*np.sqrt(n/vol)
        print('N case target',n,name,'%.8f'%ideal)
        print('k mean sd real imag abs se zeros passing')
        for i,k in enumerate(ks):
            x=rows[:,j,i]
            y=np.exp(1j*x)
            z=y.mean()
            sd=x.std(ddof=1)
            se=y.std(ddof=1)/16
            print(k,*['%.7g'%v for v in (x.mean(),sd,z.real,z.imag,abs(z),se)],sum(x==0),int(abs(z)>.5 and sd<abs(ideal)))
raw='N k trial '+' '.join(names)+'\n'+'\n'.join(lines)+'\n'
Path('phase.dat').write_text(raw)
