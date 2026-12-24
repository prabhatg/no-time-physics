"""Flux-normalized stationary-wave matching. Exterior order +, S, -."""
from states import *
from scipy.linalg import solve_banded
from math import exp
mu=.93956542194/2.4
v=131.7/(2*sqrt(12))
rho=v/mu
T=.75
H=1.66*sqrt(75)*T*T/1.22e19
q0=12375
x=(3+sqrt(33))/4
f0,s0=sqrt(x),sqrt(3*(x-1))
w0=sqrt(1+.5*(x-1)**2*(x-3)/x)
Vout=np.array([[1/sqrt(2),0,1/sqrt(2)],[1/sqrt(2),0,-1/sqrt(2)],[0,1.,0]])
charges=np.array([1,0,-1])
cold_pars=(1.5,1.,1.)
def K(f,s,w,nu,p=0,pars=cold_pars):
    m,d,l=pars
    f,s=np.asarray(f),np.asarray(s)
    a=f*f
    b=s*s
    A=nu**2-p**2
    g=A+w*w-m+2*d*a-1.5*a*a+b
    M=np.zeros(f.shape+(3,3))
    M[...,0,0]=g+4*d*a-6*a*a
    M[...,1,1]=g
    M[...,2,2]=A-l+a-b
    M[...,0,1]=M[...,1,0]=2*w*nu
    M[...,0,2]=M[...,2,0]=2*f*s
    return M
def leads(nu,w,p,both,pars=cold_pars):
    m,d,l=pars
    val=np.array([(nu+w)**2-m,nu*nu-l,(nu-w)**2-m])-p*p
    side=[(val,Vout,charges)]
    if both:
        a,b=np.linalg.eigh(K(f0,s0,w,nu,p))
        side.append((a[::-1],b[:,::-1],np.zeros(3)))
    return side
def check(S):
    err=max(abs(S.conj().T@S-np.eye(len(S))).max(),abs(S-S.T).max())
    assert err<1e-7,err
    return err
def sharp(nu,p=0):
    R=np.zeros((3,3),complex)
    C=[]
    for val,basis,_ in leads(nu,w0,p,True):
        k=np.sqrt(val+0j)
        R+=(basis*k)@basis.T
        C.append(basis[:,val>0]*np.sqrt(k[val>0].real))
    U=np.hstack(C)
    S=2*U.T@np.linalg.solve(R,U)-np.eye(U.shape[1])
    check(S)
    return abs(S)**2
@lru_cache(None)
def wall():
    # Exterior at -L, ordered phase at +L. A phase condition fixes translation.
    u=np.linspace(-24,24,481)
    g=1/(1+np.exp(-u))
    def ode(u,Y,p):
        f,F,s,S,I=Y
        return np.array([F,f*(1.5-2*f*f+1.5*f**4-s*s-p[0]**2),S,s*(1-f*f+s*s/3),f*f])
    def bc(a,b,p):return [a[0],a[2],b[0]-f0,b[2]-s0,a[4],b[4]-24*x]
    sol=solve_bvp(ode,bc,u,[g*f0,f0*g*(1-g),g*s0,s0*g*(1-g),x*np.log1p(np.exp(u))],p=[w0],tol=2.e-9,max_nodes=30000)
    assert sol.success and abs(sol.p[0]-w0)<2e-7,(sol.message,sol.p)
    return sol
@lru_cache(None)
def grid(kind,h,L,q):
    if kind=='wall':
        t=np.linspace(-L,L,round(2*L/h)+1)
        f,F,s,S,I=wall().sol(t)
        return f,s,w0
    if kind.startswith('warm'):
        from thermal import step,temp
        r,u,z,w,_=state(q,kind[-1],h,L)
        (u,z,w),E=step(q,r,(u,z,w),temp(T))
        return np.r_[0.,(u/r)[::-1]],np.r_[0.,(z/r)[::-1]],w
    _,_,w,sol=initial(q,kind)
    r=h*np.arange(round(L/h),0,-1)
    f=sol.sol(r)[0]
    s=sol.sol(r)[2] if kind=='B' else 0*f
    assert abs(f[0])+abs(s[0])<1.e-4
    return f,s,w
def scatter(kind,nu,h=.1,L=None,p=0.,q=q0):
    both=kind=='wall'
    if L is None:L=18 if both else 32
    f,s,w=grid(kind,h,L,q)
    pars=cold_pars
    if kind.startswith('warm'):
        from thermal import temp
        pars=temp(T)
    n=len(f)*3
    I=np.eye(3)
    D=10*I-12*np.linalg.inv(I+h*h/12*K(f,s,w,nu,p,pars))
    M=np.zeros((7,n),complex)
    M[0,3:]=M[6,:-3]=1
    for i in range(3):
        for j in range(3):M[3+i-j,j::3]=D[:,i,j]
    C=np.zeros((n,6))
    Q=[]
    lead=leads(nu,w,p,both,pars)
    for j,(val,V,Z) in enumerate(lead):
        c=6/(1+h*h*val/12)-5
        assert min(c)>-1
        pos=val>0
        k=np.sqrt(1-c**2+0j)
        loc=np.arange(3)+j*(n-3)
        M[3+loc[:,None]-loc,loc]+=(V*(c+1j*k))@V.T
        C[loc,len(Q):len(Q)+sum(pos)]=V[:,pos]*np.sqrt(k[pos].real)
        Q.extend(Z[pos])
        if j==0:ne=len(Q)
    if not ne:raise ValueError('no exterior channels')
    C=C[:,:len(Q)]
    G=solve_banded((3,3),M,C,overwrite_ab=True,check_finite=False)
    S=2j*C.T@G-np.eye(len(Q))
    err=check(S)
    return S,np.array(Q),ne,w,err
def report():
    t=np.linspace(-16,16,400)
    f,F,s,S,_=wall().sol(t)
    assert np.max(abs(F*F+S*S-f*f*(1+.5*(1-f*f)**2-w0*w0)-s*s*(1-f*f+s*s/6)))<2.e-7
    out('bulk w wall w',w0,wall().p[0])
    for nu in [1.5,2.5]:
        out('step S incidence',nu,*sharp(nu)[:,1])
        for h in [.2,.1,.05]:
            for kind in ['wall','A','B']:
                S,Q,n,w,err=scatter(kind,nu,h)
                P=abs(S)**2
                out(kind,nu,h,'neutral in',*P[:,1])
                if kind=='wall' and h==.05:
                    for row in P:out('row',*row)
if __name__=='__main__':report()
