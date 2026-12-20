"""LAW-0340 conformal operator diagnostics. python -B geometry.py >geometry.log"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import legvander,legint
from scipy.special import roots_legendre
from scipy.linalg import solve_triangular
from scipy.stats import t as student
y=Poly([-1,2])
f=2*y*(1-y*y);g=(1-y*y)*(5*y*y-1)
df=f.deriv();dg=g.deriv();F=f.integ();J=g.integ()
shapes={'flat':(0,1),'A+':(.4,1),'A-':(-.4,1),'B+':(.4,-1),'B-':(-.4,-1),'sep':(.4,0)}
def geo(u,v,key):
    t,s=shapes[key]
    if s==0:return (1+t*f(u))*(1+t*g(v)),np.zeros_like(u+v)
    def d(p,q,z,w):return t*(p(u)*w(v)+s*q(u)*z(v))
    h=1+d(f,g,f,g)
    return h,(d(df,dg,df,dg)-d(df,dg,f,g)*d(f,g,df,dg)/h)/(2*h)
def fmt(a):return ' '.join('%.8g'%w for w in np.ravel(a))
probes=[(.37,.51),(.64,.72),(.81,.43)]
def quad(n,R):
    z,w=roots_legendre(n)
    a=np.r_[0.,2.**np.arange(-int(np.log2(R)),1)]
    return tuple(np.array([v for v in m]).ravel() for m in [
        a[:-1,None]+(z+1)*np.diff(a)[:,None]/2,np.diff(a)[:,None]*w/2])
def means(order,R):
    # x,y are distances inside the probe's past rectangle. Use divided differences to avoid cancellation.
    a,w=quad(order,R)
    ans=[]
    for u,v in probes:
        x=u*a[:,None];z=v*a[None,:];p=u-x;q=v-z
        def av(H,b,c):return sum(d*sum(b**k*c**(i-1-k) for k in range(i)) for i,d in enumerate(H.coef) if i>0)
        fx,gx,fz,gz=av(F,u,p),av(J,u,p),av(F,v,q),av(J,v,q)
        for key,(t,s) in shapes.items():
            h,k=geo(u,v,key);hd,_=geo(p,q,key)
            j=1+t*(fx*gz+s*gx*fz) if s else (1+t*fx)*(1+t*gz)
            V=R*x*z*j
            W=np.exp(-V)*(1-2*V+V*V/2)*hd
            val=np.array([1,u*v]);uv=np.array([0,1])
            M=R*h*(val-2*R*u*v*np.array([w@W@w,w@(W*p*q)@w]))
            ans.append((M,val,h,k))
    return ans
def local():
    print('probe size r, doubling, worst relative residuals plus minimal opposite, flat sep')
    for R in [4,16,64,256,1024,4096,16384,65536,262144,1048576]:
        if R>65536 and passed:break
        q=means(16,R);z=means(32,R)
        dif=max(np.max(abs(a[0]-b[0])) for a,b in zip(q,z))
        E=np.zeros((len(probes),len(shapes),2,2,3))
        for j,(M,val,h,k) in enumerate(z):
            for m in (0,1):
                target=np.array([0,1])+(k+m*h)*val
                for i,sign in enumerate((1,0,-1)):
                    want=np.array([0,1])+(sign*k+m*h)*val
                    E[j//len(shapes),j%len(shapes),m,:,i]=abs(M+m*h*val-want)/(1+abs(want))
        err=E.max((0,1,2,3))
        print('probe',R,'%.4g'%dif,fmt(err),fmt([E[:,0].max(),E[:,-1].max()]))
        passed=(err[0]<.05 and dif<.0001)
        if R==65536:print('frozen pass',passed)
    for j,(M,val,h,k) in enumerate(z):
        print('probeFinal',j//len(shapes),list(shapes)[j%len(shapes)],fmt([h,k,*M]))
local()

def continuum(n):
    # Antiderivative matrix on tensor Gauss nodes. Unknowns are forced fields with zero past data.
    z,w=roots_legendre(n);u=(z[:,None]+1)/2;v=u.T
    V=legvander(z,n-1)
    Jmat=legvander(z,n)@legint(np.eye(n),lbnd=-1,axis=0)@np.linalg.inv(V)/2
    target=(u*v).ravel()
    J2=np.kron(Jmat,Jmat)
    assert np.max(abs(J2.sum(1)-target))<1e-10
    out=[]
    for key in shapes:
        h,k=geo(u,v,key)
        for m in (0,1):
            V=(k+m*h).ravel()
            rhs=np.stack([1+(i*k.ravel()+m*h.ravel())*target for i in [1,0,-1]],axis=1)
            a=np.linalg.solve(np.eye(n*n)+J2*V[None,:],J2@rhs)
            errs=np.sqrt(np.kron(w,w)@((a-target[:,None])**2)/(4/9))
            out.append(errs)
            print('continuum n key m2 relative L2 plus minimal opposite',n,key,m,fmt(errs))
    return np.array(out)
small=continuum(16);big=continuum(32)
print('change',fmt(np.max(abs(small-big),axis=0)))
def invert(y,cdf):
    lo=np.zeros_like(y);hi=np.ones_like(y)
    for j in range(50):
        x=(lo+hi)/2
        m=cdf(x)<y
        lo=np.where(m,x,lo);hi=np.where(m,hi,x)
    assert np.max(abs(cdf(x)-y))<1e-11
    return x
def draw(a,b,key):
    t,s=shapes[key]
    if key=='flat':return a,b
    if not s:
        return invert(a,lambda x:x+t*F(x)),invert(b,lambda x:x+t*J(x))
    return a,invert(b,lambda v:v+t*(f(a)*J(v)+s*g(a)*F(v)))
def build(v):
    n=len(v);r=n**.25;e=r/n;q=1-e
    prec=np.tril(np.greater.outer(v,v),-1)
    # Number in interval from rank rectangle. X[i,j] counts points b<i with y_b<j.
    p=np.argsort(np.argsort(v))
    X=np.zeros((n+1,n+1),dtype=np.int32)
    X[np.arange(1,n+1),p+1]=1
    X=X.cumsum(0,dtype=np.int32).cumsum(1,dtype=np.int32)
    k=X[np.arange(n),p][:,None]-X[:-1,1+p]-X[1:,p].T+X[np.arange(1,n+1),1+p][None,:]
    k*=prec
    if n<=64:assert np.array_equal(k,(prec*1.)@(prec*1.))
    idx=np.arange(n);V=e*q**idx*(1-2*idx*e/q+idx*(idx-1)/2*(e/q)**2)
    w=prec*V[k]
    return w,4*e*(n-2*w.sum())
def run(u,v,key,w,n,r,m):
    D=np.eye(n)-2*r/(r+m)*w
    h,k=geo(u,v,key);phi=u*v
    src=(1+(k[:,None]*np.array([[1,0,-1]])+m*h[:,None])*phi[:,None])/h[:,None]
    sol=solve_triangular(D,src,lower=True,unit_diagonal=True)/(r+m)
    err=np.linalg.norm(sol-phi[:,None],axis=0)/np.linalg.norm(phi)
    if n>256:return list(err)
    G=solve_triangular(D,np.eye(n),lower=True,unit_diagonal=True)
    assert np.max(abs(G@src/(r+m)-sol))<1e-10
    # For real skew matrix the left singular square root gives |iΔ|.
    U,S,V=np.linalg.svd(G-G.T)
    z,L=np.linalg.slogdet((G+G.T+1j*((U*S[None,:])@U.T))/2)
    assert L>=-1e-8
    return [*err,L,z.real,z.imag]
def ci(a):
    return fmt(a.mean(0))+' 95half '+fmt(a.std(0,ddof=1)*student.ppf(.975,len(a)-1)/len(a)**.5)
def feeds(rows):
    a,l,z1,z2=rows[:,3:].T
    bare=np.exp(1j*a);sj=np.exp(l)*(z1+1j*z2)*bare
    w=np.exp(2*l)
    return np.column_stack([a,l,np.exp(l),w,bare.real,bare.imag,sj.real,sj.imag])
rng=np.random.default_rng(340719)
with open('geometry.dat','w') as out:
    for n in (64,256,512,1024):
        rows={};r=n**.25
        for j in range(12):
            a=np.sort(rng.random(n));b=rng.random(n)
            for key in shapes:
                u,v=draw(a,b,key)
                w,A=build(v)
                if key=='flat':ref=w.copy()
                if key=='sep':assert np.array_equal(ref,w)
                for m in [0,1]:
                    val=run(u,v,key,w,n,r,m)
                    data=[*val[:3],A,*val[3:]]
                    rows.setdefault((key,m),[]).append(data)
                    print(n,j,key,m,fmt(data),file=out)
        for (key,m),entry in rows.items():
            vals=np.asarray(entry)
            print('retarded',n,key,m,ci(vals[:,:3]))
            if n>256:continue
            q=feeds(vals)
            w=q[:,3]
            co=np.linalg.norm(q[:,6:8].mean(0))/q[:,2].mean()
            eb=w.sum()**2/(w@w)
            print('feedback',n,key,m,'A logabs abs abs2 bareRe bareIm SJRe SJIm',fmt(q.mean(0)),
                  'weightedA %.8g ESS %.8g coherence %.8g'%(q[:,0]@w/w.sum(),eb,co))
        if n<=256:
            for key in 'AB':
                for m in (0,1):
                    v0,v1,v2=[feeds(np.array(rows[z,m])) for z in ('flat',key+'+',key+'-')]
                    print('evenOverPoint16',n,key,m,ci(((v1+v2)/2-v0)/.16))
