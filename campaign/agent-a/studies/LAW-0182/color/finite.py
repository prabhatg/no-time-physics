"""Finite-coupling color tests. Full momentum Hessian algebra follows LAW-0181/hessian.py."""
from math import asinh, exp, log, cosh
from functools import cache
from collections import Counter
import numpy as np
import z3 as z

@cache
def mul(a,b,c,d):
    # (a,b) times (c,d) via tensoring by one fundamental or its conjugate
    if min(a,b)<0: return Counter()
    if a+b==0: return Counter({(c,d):1})
    if a==0: return Counter({(y,x):n for (x,y),n in mul(b,0,d,c).items()})
    result=Counter()
    for (x,y),n in mul(a-1,b,c,d).items():
        for i,j in ((x+1,y),(x-1,y+1),(x,y-1)):
            if min(i,j)>=0: result[i,j]+=n
    result.subtract(mul(a-2,b+1,c,d))
    result.subtract(mul(a-1,b-1,c,d))
    assert min(result.values())>=0
    return +result

def dim(a,b): return (a+1)*(b+1)*(a+b+2)//2

def do_square(N,r):
    reps=[(a,n-a) for n in range(N+1) for a in range(n+1)]
    M=np.zeros((len(reps),len(reps)))
    for i,(a,b) in enumerate(reps):
        for j,(c,d) in enumerate(reps):
            work=mul(b,a,c,d)
            assert sum(dim(*rep)*mult for rep,mult in work.items())==dim(a,b)*dim(c,d)
            M[i,j]=sum(mult*r**sum(rep) for rep,mult in work.items())
    assert np.allclose(M,M.T,atol=1.e-13,rtol=0)
    assert abs(M[0,1]-r)<1.e-15 and abs(M[1,1]-1-r*r)<1.e-15
    assert np.linalg.eigvalsh(M)[0]>0
    amp=np.array([(r**(a+b)/dim(a,b))**2 for a,b in reps])
    T=amp[:,None]*M*amp[None,:]
    even=[];odd=[]
    for i,(a,b) in enumerate(reps):
        if a<b: continue
        u=np.zeros(len(reps));u[i]=1
        if a==b: even.append(u)
        else:
            v=np.zeros_like(u);v[reps.index((b,a))]=1
            even.append((u+v)/np.sqrt(2))
            odd.append((u-v)/np.sqrt(2))
    def levels(vecs):
        V=np.stack(vecs)
        return np.linalg.eigvalsh(V@T@V.T)[::-1]
    pos,neg=levels(even),levels(odd)
    # positive tail bound on M^1/2 E M^1/2
    delta=(1+r)/(1-r)**5*(r**(N+1)/dim(N+1,0))**4
    print('cutoff,dim',N,len(reps),'vacuum %.10f tail %.3g'%(pos[0],delta))
    for mode,w in zip(['even','odd'],[pos[1],neg[0]]):
        print(mode,'lambda %.10f gap %.10f tail width %.3g'%(
              w,log(pos[0]/w),np.log1p(delta/w)+np.log1p(delta/pos[0])))

def cartan(n,m=.1):
    # Infinite bulk over four dimensions. Trace H^2=1/2.
    g,w=np.polynomial.legendre.leggauss(n)
    h=asinh(np.pi/m)
    grid=m*np.sinh(h*(1+g)/2)
    w=w*h*m*np.cosh(h*(1+g)/2)/(2*np.pi)
    K=w[:,None,None]*w[None,:,None]*w[None,None,:]
    x,z,t=np.meshgrid(grid,grid,grid,indexing='ij',sparse=True)
    sx,cx=np.sin(x),np.cos(x)
    base=m+4-cx-np.cos(z)-np.cos(t)
    g2=sx**2+np.sin(z)**2+np.sin(t)**2
    def bubble(y,q):
        yp,ym=y+q/2,y-q/2
        P,N=base-np.cos(yp),base-np.cos(ym)
        u,v=np.sin(yp),np.sin(ym)
        return (2*sx**2*(P+cx)*(N+cx)-P*N-g2-u*v)/((P*P+g2+u*u)*(N*N+g2+v*v))
    ans=np.zeros(4)
    for y,wy in zip(grid,w):
        zero=bubble(y,0.)
        M=base-np.cos(y)
        ans[0]+=2*wy*np.sum(K*(zero-(M*cx-sx*sx)/(M*M+g2+np.sin(y)**2)))
        for j,q in enumerate((.025,.2,1.),1):
            ans[j]+=2*wy*np.sum(K*(bubble(y,q)-zero))/(4*np.sin(q/2)**2)
    print('Wilson bulk n',n,'|K0| %.9f q=.025,.2,1'%abs(ans[0]),' '.join('%.9f'%x for x in ans[1:]))
    return ans

s=z.Solver()
r=z.Real('r')
s.add(r>0,r<1,z.Or((1-r**3)*(r**2-r)-r**3>=0,
          (r/3)**5*((r/3)*(1+r**2)-r**3/3)!=(r/3)**6))
print('Grassmann nonnegative or growth identity fails',s.check())
assert s.check()==z.unsat
for m in [.1,.10652,.33,.4]:
    h=8*asinh(m/2);r=exp(-h)
    F=h+log(3);D=2*h+log(8)
    grass=((1-r**3)*(r*r-r)-r**3)/(3*((1-r**3)**2+r*r+r**4))
    print('m_sq',m, 'F %.9f adj %.9f ratio %.9f Grassmann F %.9f'%(F,D,D/F,grass))
    print('lambda_F %.9f creation %.10f growth raw %.10f subtracted %.10f'%(
        r/3,r**3/9,(r/3)**6*(1+r**2),(r/3)**6))
    if m==.10652:
        print('Cartan face %.9f'%(1/(2*(cosh(h)-1))))
        for N in (3,6,10): do_square(N,r)
cartan(16)
u=cartan(24)
v=cartan(32)
assert max(abs(u-v))<1e-6 and abs(v[0])<1e-7 and v[1]>v[2]>v[3]>0
w=cartan(48)
assert max(abs(v-w))<1e-7

def hop(r,N):
    reps=[(a,n-a) for n in range(N+1) for a in range(n+1)]
    Y=np.array([r**sum(i) for i in reps])
    X=np.array([sum(n*r**(a+b) for (a,b),n in mul(i,j,0,1).items()) for i,j in reps])
    K=np.array([[sum(m*r**sum(t) for t,m in mul(a,b,d,c).items())/(dim(a,b)*dim(c,d))
           for c,d in reps] for a,b in reps])
    F=reps.index((1,0))
    assert abs(K[F,F]-(1+r*r)/9)<1e-14
    assert abs(K[F,0]-r/3)<1e-14
    assert np.linalg.eigvalsh(K)[0]>0
    # Two disjoint loops have independent color kernels
    lam=Y/np.array([dim(*i) for i in reps])
    null=np.outer(lam,lam)
    outer=np.array([(r**sum(i)/dim(*i))**3 for i in reps])
    Z=np.stack([Y*Y,X*Y])*outer
    e=r/3
    def scored(kernel):
        mat=Z@kernel@Z.T
        return mat[0,0],e**2*mat[0,1],e**4*mat[1,1],e**4*(mat[1,1]-mat[1,0]**2/mat[0,0])
    q=r**5
    tail=(3/r)**2*2*q**(N+1)*(N+2-(N+1)*q)/(1-q)**4/dim(N+1,0)**3
    assert abs(scored(null)[-1])<1e-17
    s,t,u,c=scored(K)
    print('hop cutoff',N,'S00 %.12f S0L %.12f SRL %.12f sub %.12f disjoint 0 tail %.3g'%(s,t,u,c,tail))
    assert c>0
for cutoff in (3,6,10,12):
    hop(exp(-8*asinh(.10652/2)),cutoff)
