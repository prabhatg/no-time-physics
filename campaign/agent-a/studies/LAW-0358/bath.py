"""Gaussian zero-mode response with exact and finite-basis detector checks."""
import numpy as np
from math import pi
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.stats import binom
temps=(0,1,5,50)
a,b=4/5,16/17
lam=4.

def cal(m,V):
    return V@V.T,(V*(m*m/(m*m+4)))@V.T

def sinfo(m,T):
    return np.ones_like(m) if T==0 else 1/np.tanh(m/(2*T))

def gram(m,V,T):
    return (V*(m*sinfo(m,T)/(m*m+4)))@V.T

def extremal(B,D):
    # B positive definite in the generated tests
    L=np.linalg.cholesky(B)
    W=np.linalg.inv(L)
    y,U=np.linalg.eigh(W@D@W.T)
    assert y.min()>=a-1e-12 and y.max()<=b+1e-12
    A=L@U
    up=(2*np.sqrt(y/(1-y)),A)
    lo=(np.repeat([4.,8.],len(y)),np.hstack([A*np.sqrt((b-y)/(b-a)),A*np.sqrt((y-a)/(b-a))]))
    return lo,up

def ft(m,d):
    return 1/(2-1j*m) if d==0 else np.expm1(1j*m*d)/(1j*m)

def integral(m,d):
    top=20 if d==0 else d
    def k(t):
        return np.exp(-2*t) if d==0 else 1.
    return np.array([sum(coef*quad(lambda t: k(t)*f(t*z),0,top,epsabs=2e-13,
                         epsrel=2e-13,limit=256)[0] for f,coef in [(np.cos,1),(np.sin,1j)]) for z in m])

def read(m,V,T,d,method='analytic',N=0):
    F=ft(m,d) if method=='analytic' else integral(m,d)
    alpha=-1j*(lam/2)*np.sqrt(m/2)*V[0]*F
    if N==0:
        w=np.abs(alpha)**2
        return np.array([m@w,np.exp(-2*sinfo(m,T)@w)])
    # Matrix representation of D(alpha), exact continuum pulse compressed at F.
    op=np.diag(np.sqrt(np.arange(1,N,dtype=float)),1)
    number=np.arange(N)
    work,contrast=0.,1.
    for z,r in zip(m,alpha):
        U=expm(r*op.T-r.conjugate()*op)
        p=np.exp(-z*number/T) if T>0 else (number==0).astype(float)
        p/=p.sum()
        work+=z*number@((np.abs(U)**2)@p-p)
        contrast*=np.diag(U@U)@p
    return np.array([work,abs(contrast)])

def main():
    rivals=extremal(np.eye(1),np.array([[.9]]))
    print('models m,v^2')
    for m,V in rivals:
        print(' '.join('%.9g:%.9g'%(x,r*r) for x,r in zip(m,V[0])))
    print('T width (0 = exponential), endpoint and single-pole W then visibility')
    errors=np.zeros(3)
    for T in temps:
        for d in (0,pi/2,pi/2+.002):
            reads=[]
            for m,V in rivals:
                r=read(m,V,T,d)
                errors[0]=max(errors[0],np.max(abs(read(m,V,T,d,'quad')-r)))
                if T in (0,1):
                    for j,n in enumerate([8,36]):
                        errors[j+1]=max(errors[j+1],np.max(abs(read(m,V,T,d,'matrix',n)-r)))
                if d==0:
                    assert abs(r[0]-lam**2*.9/8)<1e-12
                    assert abs(r[1]-np.exp(-lam**2/4*gram(m,V,T)[0,0]))<1e-12
                reads.extend(r)
            print(T,'%.9g'%d,*('%.10g'%x if x>1e-12 else '0' for x in reads))
            if T==0 and d!=0:
                tail=[binom.sf(0,32,(1-x)/2) for x in reads[1::2]]
                assert tail[0]<=.05 and tail[1]>=.8
                print('reject on 1 or more negative results, size and power',*('%.12g'%x for x in tail))
    print('max errors of work or visibility for quadrature, d=8, d=36',
          *('%.3g'%x if x>1e-10 else '<1e-10' for x in errors))
    assert errors[0]<1e-8 and errors[2]<1e-8
    rng=np.random.default_rng(358042)
    print('matrix T, least lower and upper margins and largest interval width in noise kernel')
    data=[]
    for _ in range(128):
        m=rng.uniform(4,8,7)
        V=rng.normal(size=(3,7))/np.sqrt(7)
        B,D=cal(m,V)
        lo,up=extremal(B,D)
        for mix in lo,up:
            err=cal(*mix)
            assert np.max(abs(err[0]-B))<1e-9 and lam**2/8*np.max(abs(err[1]-D))<1e-9
        data.append((m,V,B,D,lo,up))
    for T in temps:
        one=[]
        for m,V,B,D,lo,up in data:
            G=gram(m,V,T)
            H=gram(*lo,T)
            J=gram(*up,T)
            # Two forms of the bounds, using a symmetric square root instead of Cholesky.
            e,R=np.linalg.eigh(B)
            Y=(R*np.sqrt(e))@R.T
            W=(R/np.sqrt(e))@R.T
            t,A=np.linalg.eigh(W@D@W)
            f=lambda z: z*sinfo(z,T)/(z*z+4)
            ej=f(2*np.sqrt(t/(1-t)))
            assert np.max(abs(J-Y@(A*ej)@A.T@Y))<1e-9
            assert np.max(abs(H-(f(4.)*(b*B-D)+f(8.)*(D-a*B))/(b-a)))<1e-9
            mins=[np.linalg.eigvalsh(M).min() for M in [G-H,J-G]]
            assert min(mins)>-1e-9
            one.append(mins+[np.linalg.eigvalsh(J-H).max()])
        print(T,*('%.6g'%x for x in [*np.min(one,axis=0)[:2],np.max(one,axis=0)[2]]))
def shared():
    from scipy.linalg import eigh
    v=np.exp(-1)*(781/840-pi/30)/45
    h=np.array([1,-2,3,-4,5,-6])
    I=np.eye(6)
    O=I-2*np.outer(h,h)/(h@h)
    m=np.array([4.,5,6,7,8,5,8,7,6,5,4,7])
    data=[]
    for k in (.25,2/(1+v)-.25):
        _,U=eigh([[1+v,-1],[-1,1]],[[1.,-k],[-k,1+k*k]])
        p,q=abs(U[0])
        R=I.copy()
        R[:,0]=[1.,p*p,p*q,q*q,1.,1.]
        V=R@np.hstack([I,O])/np.sqrt(2)
        B,D=cal(m,V)
        f=D[0,0]
        lo,up=extremal(B,D)
        _,us=extremal(B[:1,:1],D[:1,:1])
        print('k B00 F00',*('%.12g'%x for x in [k,B[0,0],f]))
        print('T W then visibility: scalar lower, matrix lower, actual, matrix upper, box actual')
        out=[]
        for T in temps:
            w,c=read(m,V,T,0)
            low=read(*up,T,0)[1]
            high=read(*lo,T,0)[1]
            scl=read(*us,T,0)[1]
            assert scl<=low+1e-10 and low-1e-10<=c<=high+1e-10
            assert abs(w-lam**2*f/8)<1e-10
            out.append([w,scl,low,c,high,read(m,V,T,pi/2)[1]])
            print(T,*('%.12g'%x for x in out[-1]))
        def c4(m,V):
            return (V[0]**2)@(m*m/(m*m-4))
        def work(chi):
            return lam**2/8*f*(8+.01*chi)/(8+.01*chi-.01*f)
        self0=c4(m,V)
        b2=4+.01*self0
        l=np.r_[0,m*V[0]]
        H=np.diag(np.r_[b2,m*m])
        H[0,1:]=H[1:,0]=-.1*l[1:]
        z,Y=np.linalg.eigh(H)
        assert abs(z.min()-4)<1e-9
        nu=np.sqrt(z)
        Z=(l@Y/nu)[None,:]
        w,c=read(nu,Z,0,0)
        assert abs(work(self0)-w)<1e-9
        # In the same ensembles C(+4) is convex in y, with reversed extrema.
        assert work(c4(*lo))-1e-9<=w<=work(c4(*up))+1e-9
        dressed=[self0,b2,work(c4(*lo)),w,work(c4(*up)),c]
        print('C(+4)00 bareM2 dressed exponential W min, actual, max and actual T=0 visibility')
        print(*('%.13g'%x for x in dressed))
        data.append(np.r_[np.ravel(out),dressed])
    assert np.max(abs(data[0]-data[1]))<1e-9
if __name__=='__main__':
    main()
    shared()
