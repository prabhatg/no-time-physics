from diamond import *
from scipy.linalg import eigh_tridiagonal
def open_chain(N,d,k1,k2,m1=1,m2=2):
    lengths=np.tile([d,1-d],N)[:-1]
    springs=np.tile([k1,k2],N)[:-1]
    mass=np.tile([m1,m2],N)
    x=np.cumsum(np.r_[0,lengths])
    x-=x@mass/sum(mass)
    diag=(np.r_[0,springs]+np.r_[springs,0])/mass
    off=-springs/sqrt(m1*m2)
    ev,U=eigh_tridiagonal(diag,off)
    assert abs(ev[0])<1e-12
    A=U.T@(x*np.sqrt(mass))
    b=ev*A**2
    H=(k1+k2)*(1/m1+1/m2)
    select=ev>H/2+1e-8
    force=(np.r_[0,lengths*springs]-np.r_[lengths*springs,0])/np.sqrt(mass)
    assert abs(sum(b[1:])/(springs@lengths**2)-1)<1e-8
    assert abs(sum(A[1:]**2)/(mass@x**2)-1)<1e-8
    assert abs(sum(ev*b)/(force@force)-1)<1e-8
    pred=(k1*d-k2*(1-d))**2/(k1+k2)
    out('chain cells d k1 k2 B/N I/N optB/N pred optI/I optF2/F2',N,d,k1,k2,sum(b)/N,sum(A**2)/N,sum(b[select])/N,pred,sum(A[select]**2)/sum(A**2),sum((ev*b)[select])/sum(ev*b))
    if N==512:
        assert abs(sum(b[select])/N-pred)<.02*max(.1,pred)
for n in [16,64,128,256,512]:
    open_chain(n,.2,1,9)
    open_chain(n,.8,9,1)
    open_chain(n,.2,4,1)
# Normal displacement in lateral periodic [001] plane. n layers, interior stars only
# e_zz=(u[i+1]-u[i-1])/2, shift=(u[i+1]+u[i-1])/2-u[i].
for n in [32,64,128,256,512]:
    for s in [1,.5]:
        w=np.ones(n-2);w[[0,-1]]=s
        u=np.eye(n)
        A=(u[2:]-u[:-2])/2
        R=(u[2:]+u[:-2])/2-u[1:-1]
        K=C11*(A.T*w)@A+E*(R.T*w)@R
        L=(C11+2*C12)*w@A
        assert np.linalg.norm(K@np.ones(n))<1e-10 and abs(sum(L))<1e-10
        e,U=eigh(K)
        assert e[1]>0 and abs(e[0])<1e-10
        b=(L@U[:,1:])**2/e[1:]
        assert abs(b.sum()/sum(w)-(C11+2*C12)**2/C11)<1e-6
        assert abs(b@e[1:]-L@L)<1e-5
        # convert eigenvalues into meV
        energies=np.sqrt(e[1:]*1e9/rho)/h*6.582119569e-13
        for m in [20,5.43157422]:
            cut=(h*m/6.582119569e-13)**2*rho/1e9
            high=b[energies>=m].sum()/n
            bound=(L@L)/cut/n
            near=np.argmin(abs(energies-m))
            assert high<=bound+1e-11
            out('slab n s m high_GPa bound_GPa closest_meV b/N_GPa',n,s,m,high,bound,energies[near],b[near]/n)
# Post-hoc finite-range correction using a polynomial in D, in mass units
def spec(q):return np.maximum(0,np.linalg.eigvalsh(matrix(np.array(q))[0])/(4*E))
def g(x):return x*(1-x)**4
qx=[pi/2,0,0]
x=spec(qx)[0]
a=(1-sqrt(1-1.2*(1-2.385/(9.02*sqrt(x)))))/.6/g(x)
def p(x):return 1-a*g(x)+.3*(a*g(x))**2
out('p coefficient',a)
for name,q,goal in [('X',qx,[2.385]*2+[7.14]*2+[8.17]*2),('L',[pi/4]*3,[1.87]*2+[6.63,7.27]+[8.55]*2)]:
    x=spec(q)
    hz=np.sort(9.02*np.sqrt(x)*p(x))
    out(name+' refit THz',*hz)
    out(name+' errors',*abs(hz/goal-1))
x=np.array([spec(q) for q in product(np.linspace(0,pi/2,9),repeat=3)])
out('grid x_max p_min Hz_max_in_THz',x.max(),p(x).min(),(9.02*np.sqrt(x)*p(x)).max())
