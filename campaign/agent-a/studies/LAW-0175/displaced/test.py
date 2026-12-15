"""Decode spacelike distances with shared Poisson counts. No coordinate access by decoder."""
import numpy as np
from scipy.optimize import brentq
import z3 as z

g=np.random.Generator(np.random.PCG64(175386))
eta=np.array([1.,-1.,-1.,-1.])
c=np.pi/24
I=np.eye(4)
U=np.vstack((I,-I))*[.08,.115,.115,.115]
P,Q=U-.28*I[0],U+.28*I[0]
centers=np.array([[0]*4,[.018,.055,.025,.025],[.01,.04,-.03,.03]])
dif=np.array([[0,.12,0,0],[0,.12,0,0],[.035,.06,.08,.06]])
pairs=np.stack([centers+dif/2,centers-dif/2],axis=1).reshape(-1,4)
true=np.sqrt(-np.sum(eta*dif**2,axis=1))
H=np.eye(8)-1/8

def decode(A,B,C):
    K=-H@A@H/2
    u,s,v=np.linalg.svd(K)
    if s[3]<=0 or s[3]<.1*s[0] or s[4]>.5*s[3]:
        return np.full(3,np.nan), True
    a=-H@(B[:,::2]-B[:,1::2])/2
    b=-H@(C[::2]-C[1::2]).T/2
    inv=(v[:4].T/s[:4])@u[:,:4].T
    d2=np.diag(b.T@inv@a)
    return np.sqrt(np.where(d2<0,-d2,np.nan)), False

def sq(A,B):
    assert np.all(B[None,:,0]>A[:,None,0])
    D=np.sum(eta*(A[:,None,:]-B[None,:,:])**2,axis=2)
    assert np.all(D>0)
    return D

def checks():
    allmarks=np.vstack((P,Q,pairs))
    sq(-I[:1]/2,allmarks)
    sq(allmarks,I[:1]/2)
    sq(P,Q)
    est,fail=decode(sq(P,Q),sq(P,pairs),sq(pairs,Q))
    assert not fail and np.max(abs(est-true))<1e-10
    print('noiseless d/T',est)
    # Arbitrary anchor on z=0. Units 1/100 of T.
    t,x,y,h=z.Reals('t x y h')
    def interval(j):
        return t*t-(x+4)**2-y*y-j*j
    solver=z.Solver()
    solver.add(h==3,z.Or(interval(h)!=interval(-h),8**2+(3-h)**2!=64,8**2+(3+h)**2!=100))
    assert solver.check()==z.unsat
    print('planar reflection contrary UNSAT, d/T=.08 or .10')
    l,r,T,d=z.Reals('lambda rho T d')
    solver=z.Solver()
    solver.add(l>0,r>0,T>0,d>0,z.Or((r/l**4)*(l*T)**4!=r*T**4,(l*d)/(l*T)!=d/T))
    assert solver.check()==z.unsat
    print('scale rival contrary UNSAT')

def counts(T):
    marks=np.vstack((g.permutation(P),pairs,g.permutation(Q)))
    N=g.poisson(c*T**4)
    n=np.zeros((22,22))
    common=np.zeros(3)
    for j in range(0,N,50000):
        m=min(50000,N-j)
        t=.5*(1-g.random(m)**.25)*g.choice([-1,1],m)
        r=g.normal(size=(m,3))
        r*=((.5-abs(t))*g.random(m)**(1/3)/np.linalg.norm(r,axis=1))[:,None]
        X=np.column_stack((t,r))
        rel=np.sum(X*X*eta,axis=1)[:,None]+np.sum(marks*marks*eta,axis=1)[None,:]-2*(X*eta)@marks.T>0
        past=rel & (X[:,0,None]<marks[None,:,0])
        fut=rel & ~past
        n+=fut.astype(float).T@past.astype(float)
        common+=np.sum((past[:,8:14:2]&past[:,9:14:2])|(fut[:,8:14:2]&fut[:,9:14:2]),axis=0)
    return N,n[:8,14:],n[:8,8:14],n[8:14,14:],common

def invert(u):
    if not 0<=u<=1/8: return np.nan
    return brentq(lambda a:(1-a)**4*(1+2*a)/8-u,0,1)

def report(name,errors):
    mask=np.isfinite(errors)
    e=errors[mask]
    rms=lambda x:np.sqrt(np.mean(x*x)) if len(x) else np.nan
    print('%-11s %2d % .6f %.6f %.6f'%(name,len(e),np.mean(e) if len(e) else np.nan,rms(e),rms(np.where(mask,errors,1))))

checks()
with open('raw.dat','w') as f:
    for T in (20,30,40):
        results=[]
        failures=0
        for case in range(32):
            N,A,B,C,common=counts(T)
            print(T,case,N,*np.concatenate([M.ravel() for M in (A,B,C,common)]).astype(int),file=f)
            dt=(N/c)**.25
            d,fail=decode(*[np.sqrt(M/c) for M in (A,B,C)])
            failures+=int(fail)
            old=np.array([invert(m/N) if N else np.nan for m in common])
            results.append(np.r_[dt/T,d/(true*T),d/(dt*true) if N else d*np.nan,old*dt/(true*T),old/true]-1)
        print('T',T,'frame rejections',failures,'| successes / 32, conditional bias, conditional RMS, unit-penalty RMS')
        for tag,errors in zip(['clock']+[m+str(i) for m in ('gram_d','gram_d/T','old_d','old_d/T') for i in range(3)],np.array(results).T):
            report(tag,errors)
