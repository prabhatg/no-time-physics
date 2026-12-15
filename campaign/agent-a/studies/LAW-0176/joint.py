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

def counts(T,export=False):
    marks=np.vstack((g.permutation(P),pairs,g.permutation(Q)))
    N=g.poisson(c*T**4)
    n=np.zeros((22,22))
    common=np.zeros(3)
    middle=[];tilted=[];cloud=[]
    for j in range(0,N,50000):
        m=min(50000,N-j)
        t=.5*(1-g.random(m)**.25)*g.choice([-1,1],m)
        r=g.normal(size=(m,3))
        r*=((.5-abs(t))*g.random(m)**(1/3)/np.linalg.norm(r,axis=1))[:,None]
        X=np.column_stack((t,r))
        if export:cloud.append(X)
        tilted.append(X[(np.sum((X-tips[1][0])**2*eta,1)>0)&(np.sum((X-tips[1][1])**2*eta,1)>0)&(abs(t)<.28)])
        middle.append(X[np.linalg.norm(X[:,1:],axis=1)<.2-abs(X[:,0])])
        rel=np.sum(X*X*eta,axis=1)[:,None]+np.sum(marks*marks*eta,axis=1)[None,:]-2*(X*eta)@marks.T>0
        past=rel & (X[:,0,None]<marks[None,:,0])
        fut=rel & ~past
        n+=fut.astype(float).T@past.astype(float)
        common+=np.sum((past[:,8:14:2]&past[:,9:14:2])|(fut[:,8:14:2]&fut[:,9:14:2]),axis=0)
    if export:return np.vstack(cloud),marks,n,[np.vstack(middle),np.vstack(tilted)]
    return N,n[:8,14:],n[:8,8:14],n[8:14,14:],common,[np.vstack(middle),np.vstack(tilted)]

def invert(u):
    if not 0<=u<=1/8: return np.nan
    return brentq(lambda a:(1-a)**4*(1+2*a)/8-u,0,1)

def report(name,errors):
    mask=np.isfinite(errors)
    e=errors[mask]
    rms=lambda x:np.sqrt(np.mean(x*x)) if len(x) else np.nan
    print('%-11s %2d % .6f %.6f %.6f'%(name,len(e),np.mean(e) if len(e) else np.nan,rms(e),rms(np.where(mask,errors,1))))

from scipy.special import exp1
import math
import ctypes as ct,os
iso=ct.CDLL(os.environ['SKY176']).isolate
iso.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
tips=[(P[0],Q[4]),(P[1],Q[5])]
assert np.allclose(tips[0][0],[-.2,0,0,0]) and np.allclose(tips[1][1],[.28,-.115,0,0])
def linked(X):
    X=np.ascontiguousarray(X)
    buf=np.zeros(len(X),dtype=np.int32)
    k=iso(len(X),X.ctypes.data,buf.ctypes.data)
    ids=buf[:k]
    for j in ids:
        assert not np.any(np.sum((X-X[j])**2*eta,axis=1)>0)
    if len(X)<600:
        assert np.array_equal(ids,[j for j,x in enumerate(X) if not np.any(np.sum((X-x)**2*eta,axis=1)>0)])
    return X[ids]
def run():
    L=[]
    with open('joint.dat','w') as f,open('paths.dat','w') as b:
        for T in (20,30,40):
            arr=[]
            for case in range(32):
                N,A,B,C,common,cells=counts(T)
                print(T,case,N,*np.concatenate([M.ravel() for M in (A,B,C,common)]).astype(int),file=f)
                dt=(N/c)**.25
                d,bad=decode(*[np.sqrt(M/c) for M in (A,B,C)])
                assert not bad
                arr.append([dt/T-1,*list(d/(true*T)-1)])
                curves=[]
                for j,cell in enumerate(cells):
                    a,y=tips[j]
                    m=linked(cell)
                    diff=m[::2][:len(m)//2]-m[1::2]
                    z=.05*T*T*(diff[:,1]*(y-a)[2]-diff[:,2]*(y-a)[1])
                    print(T,case,j,len(cell),len(m),*['%.14g'%s for s in z],file=b)
                    assert j or np.all(z==0)
                    # all other pair traces zero by Haar integration
                    curves.extend([len(m),len(z),np.sum(z*z),np.sum(np.sin(z)**2)])
                L.append(curves)
            print('T clock and distance RMS',T,*['%.8f'%x for x in np.sqrt(np.mean(np.square(arr),axis=0))])
    x=np.array(L).reshape(3,32,2,4)
    for T,Z in zip([20,30,40],x):
        for j,Y in enumerate(Z.transpose(1,0,2)):
            n,m,v,w=Y.sum(0)
            print(T,j,'paths pairs missed allpairs',int(n),int(m),int(np.sum(Y[:,1]==0)),int(sum(Y[:,0]*(Y[:,0]-1)/2)),
                  'phase RMS %.8f Pplus shift RMS %.8f'%(np.sqrt(v/m),.12*np.sqrt(w/m)))
        r=Z[:,:,1].sum(1)
        M=r.mean()/(math.pi*T*T)
        print('cycles per prep, density %.8f %.10g'%(r.mean(),M))
        for d,gdim in [(1,1),(2,3),(3,8)]:
            H=np.log(5)-.8*np.log(4)+.4*np.log(d)
            print('d',d,'nats/loop, mean nats, raw W/gen, slope',
              '%.9f %.9f %.10f %.8f'%(H,H*r.mean(),2+12*M*H/gdim,np.log(4*d*d)))
        print('heat mode count, contact and W/gen (incidence ansatz)',
              '%.9g %.9g %.10g'%(M*np.exp(-1/(2*np.pi)),-.5*M*exp1(1/(2*np.pi)),2-6*M*exp1(1/(2*np.pi))))
if __name__=='__main__':run()
