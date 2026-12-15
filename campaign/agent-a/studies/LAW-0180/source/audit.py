import numpy as np
from fractions import Fraction as F
import z3 as z

def old(d):
    # Work on integer arrays. Collect directed paths on each square.
    A=(16,)*3
    j=np.zeros(A,dtype=np.int64)
    j[:d,0,0]=1
    j[:d,0,8]=-1
    rho=np.roll(j,1,0)-j
    lap=sum(2*rho-np.roll(rho,1,i)-np.roll(rho,-1,i) for i in range(3))
    def take(f,i,k):
        return np.stack([f,np.roll(f,-1,i),np.roll(np.roll(f,-1,i),-1,k),np.roll(f,-1,k)])
    def add(f,i,k):
        return f[0]+np.roll(f[1],1,i)+np.roll(np.roll(f[2],1,k),1,i)+np.roll(f[3],1,k)
    def center(f):return 4*f-f.sum(axis=0)
    def cycle(f):return 2*f-np.roll(f,1,0)-np.roll(f,-1,0)
    pairs=[(0,1),(0,2),(1,2)]
    h4=sum(add(center(take(rho,i,k)),i,k) for i,k in pairs)
    div=0
    work=[0,0]
    for i,k in pairs:
        K16=cycle(center(take(h4,i,k)))-16*center(take(lap,i,k))
        g=j if i==0 else 0*j
        f=np.stack([g,0*g,-np.roll(g,-1,k),0*g])
        w=4*2752*(np.roll(f,1,0)-f)
        div+=add(w-33*K16,i,k)
        for l in (0,1):
            p=w-l*33*K16
            work[l]+=int((p*cycle(p)).sum())
    den=16*2752
    assert np.array_equal(div,den*rho)
    exact=[F(x,den**2) for x in work]
    assert exact[0]==3*d and abs(float(exact[1])-[0,3,5.36631][d])<1e-5
    print('ring',d,*exact,'rival %.10f'%float(exact[1]))

def compact(L,kind,d):
    # Each column is a position-space orbital with shape x,y,z,spin.
    grid=np.indices((L,)*3)
    parity=(-1.)**grid.sum(0)
    a=.01*parity[...,None,None]
    m=.1
    k=2*np.pi*grid/L
    wil=kind=='Wilson'
    if wil:
        mass=m+(1-np.cos(k)).sum(0)
        s=np.array([[0,1],[1,0]],complex)
        y=np.array([[0,-1j],[1j,0]],complex)
        b=np.diag([1.,-1.])
        beta=np.kron(b,np.eye(2))
        alpha=[np.kron(s,t) for t in (s,y,b)]
        block=mass[...,None,None]*beta
        block=block+sum(np.sin(k[i])[...,None,None]*alpha[i] for i in range(3))
        def H(u):
            return np.fft.ifftn(block@np.fft.fftn(u,axes=(0,1,2)),axes=(0,1,2))
    else:
        mass=m
        def H(u):
            out=m*parity[...,None,None]*u
            for i in range(3):
                eta=(-1.)**grid[:i].sum(0)
                out+=eta[...,None,None]*(np.roll(u,-1,i)-np.roll(u,1,i))/(2j)
            return out
    en=np.sqrt(mass**2+(np.sin(k)**2).sum(0))[...,None,None]
    def P(u):
        return .5*(u-np.fft.ifftn(np.fft.fftn(H(u),axes=(0,1,2))/en,axes=(0,1,2)))
    def prod(u,v):
        return u.reshape(-1,2).conj().T@v.reshape(-1,2)
    X=np.zeros((L,L,L,4 if wil else 1,2),complex)
    Y=np.zeros_like(X)
    X[0,0,0,0,0]=X[d,0,8,0,1]=1
    Y[d,0,0,0,0]=Y[0,0,8,0,1]=1
    R=P(X)
    A=prod(X,R)
    assert np.max(abs(P(R)-R))<1e-10
    T=Y-P(Y)+R@np.linalg.solve(A,prod(R,Y))
    B=prod(Y,T)
    assert np.max(abs(B-prod(T,T)))<1e-10
    assert np.max(abs(P(T)-R@np.linalg.solve(A,prod(R,T))))<1e-10
    norm=(np.linalg.det(A)*np.linalg.det(B)).real
    def mean(U,G):
        return np.trace(np.linalg.solve(G,prod(U,H(U)))).real
    # Calculate site-split source matrix independently in position space.
    def site(U,G):
        return np.sum(((U@np.linalg.inv(G)).conj()*H(U)).real,axis=(-2,-1))
    work=mean(T,B)-mean(R,A)
    bill=site(T,B)-site(R,A)
    assert abs(bill.sum()-work)<1e-10 and work>0 and 0<norm<=1
    shifted=((1+.01*parity)*bill).sum()
    print(kind,'L',L,'steps',d,'norm2 %.10f flat %.10f alt %.10f incl recoil %.10f rival %.10f'%(
        norm,work,shifted,shifted+.25+.00125*(1+(-1)**d),shifted+.25-.00125*(1+(-1)**d)))
for d in (0,1,2):old(d)
for model in ['Wilson','staggered']:
    for L in (16,24):
        for d in (1,2):compact(L,model,d)
print('Z3',z.get_version_string())
def check(name,*eq):
    s=z.Solver()
    s.add(*eq)
    print(name,s.check())
    assert s.check()==z.unsat
a,b,c,d,r,x,y=z.Reals('a b c d r x y')
check('exchange cancels',a==x+y,b==-x+r,c==-y,d==-r,a+b+c+d!=0)
check('recoil shift',800*a==101,800*b==99,200*(2*a-2*b)!=1)
check('directional Gauss',x-y==0,(x+1)-(y+1)!=0)
check('unit shift nontrivial bare electric',a>0, a*(1**2+1**2)==0)
