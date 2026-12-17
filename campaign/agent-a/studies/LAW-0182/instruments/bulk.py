import numpy as np
from scipy.fft import fftn,ifftn
from z3 import Solver,Reals,unsat,sat
beta=1/(np.cosh(8*np.arcsinh(.10652/2))-1)
print('beta %.9f tree 1/alpha %.9f'%(beta,4*np.pi*beta))
rays=[(6,0,0),(4,4,2),(4,-4,2)]
def disp(h,d,u):
    m=.1+h*d/2
    return 2*np.arcsinh(.5*np.sqrt((m*m+h*h*u)/(1+m)))
def clock(h,c,a,n=1):
    k=np.arange(1,3)*np.pi/32
    d=4*np.sin(k/2)**2
    g=n*np.diff(disp(h,d,np.sin(k)**2))[0]
    w=np.diff(2*np.arcsinh(c*np.sqrt(d)/2))[0]
    v=-a/(beta*d[0]*64**3)
    H=np.array([[v,-g/2],[-g/2,-v]])
    K=-1j*H-np.diag([0.,.04])
    def transform(freq):
        M=np.kron(K,np.eye(2))+np.kron(np.eye(2),K.conj())
        return .08*np.linalg.solve((.005-1j*freq)*np.eye(4)-M,[1.,0,0,0])[3]
    p=transform(0).real
    z=transform(w)
    assert 0<=abs(z)<=p<=1
    print('clock',h,c,a,'g,w,v,PX+,PX-,PY+,PY-,loss,X,Y',' '.join('%.9f'%x for x in
          (g,w,v,(p+z.real)/2,(p-z.real)/2,(p+z.imag)/2,(p-z.imag)/2,1-p,z.real/p,z.imag/p)))
for h,c,a in [(1,1,0),(1,1,1),(.8,1,1),(1,1.2,1),(.8,1.2,1)]:clock(h,c,a)
print('equal mass relative clock')
clock(1,1,1,2)
def kernel(L):
    K=np.ix_(*[2*np.pi*np.arange(L)/L]*3)
    d=sum(4*np.sin(k/2)**2 for k in K)
    j=np.divide(1,d,out=np.zeros_like(d),where=d>0)
    G=ifftn(j).real
    J=ifftn(j*j).real
    D=lambda v:G[v]-G[16,0,0]
    M=lambda v:2*(J[0,0,0]-J[v])
    lengths=[]
    for v in rays:
        q=16/(1+D(v)/D((8,0,0)))
        m=6*M(v)/M(rays[0])
        print('work and bending',L,v,'V %.10f displacement %.8f length %.7f %.7f passes'%(-G[v]/beta,M(v),q,m),abs(q-6)<.6,abs(m-6)<.6)
        lengths.append((q,m))
    assert np.max(abs(np.subtract(lengths[1],lengths[2])))<1e-8
    return np.array(lengths),K,d,-G/beta
big=kernel(128)[0]
small,K,d,V=kernel(40)
print('max drift static and bending %.7f %.7f'%tuple(np.max(abs(big/small-1),axis=0)))
u=sum(np.sin(k)**2 for k in K)
def scan(h,a,v,steps,n=1,grid=1):
    E=n*disp(h,d,u) if h else 2*np.arcsinh(a*np.sqrt(d)/2)
    shift=np.exp(1j*sum(l*k for l,k in zip(v,K)))
    p=np.prod(np.broadcast_arrays(*[1+2*np.cos(k-l*np.pi/24) for l,k in zip(v,K)]),axis=0)
    if not h:p[0,0,0]=0
    p=p/np.linalg.norm(p)
    out=p*shift
    dt=.25/(steps*grid)
    free=np.exp(-1j*dt*E)
    kick=np.exp(-1j*dt*V)
    x=p.astype(complex)
    values=[]
    for i in range(96*grid+1):
        values.append(abs(np.sum(out*x))**2)
        if i==96*grid:break
        for _ in range(steps):
            if h and a:
                y=np.exp(-.5j*dt*E)
                x=y*fftn(kick*ifftn(y*x))
            else:x*=free
    assert abs(np.linalg.norm(x)-1)<1e-10
    return np.array(values)
for h,a,n in [(0,1,1),(1,1,1),(1,1,2)]:
    f=np.array([scan(h,a,v,1,n,2) for v in rays])
    assert np.max(abs(f[1]-f[2]))<1e-10
    for skip in [2,1]:
        t=f[:,::skip].argmax(axis=1)*.125*skip
        print('refinement h,n,grid',h,n,.125*skip,'peaks',*t,'span %.7f passes'%(6*t[1]/t[0]),abs(t[1]/t[0]-1)<.1)
for h,a in [(0,1),(0,1.2),(1,0),(1,1),(.8,1)]:
    for steps in ([1,2] if h and a else [1]):
        f=np.array([scan(h,a,v,steps) for v in rays])
        assert np.max(abs(f[1]-f[2]))<1e-10
        t=f.argmax(axis=1)*.25
        lengths=6*t/t[0]
        print('flight h,a,substeps',h,a,steps,'peaks t',*t,'p',' '.join('%.8f'%x for x in f.max(axis=1)),'diag %.7f passes'%lengths[1],abs(lengths[1]-6)<.6)
        if steps==2:print('max absolute P change %.9f span drift %.7f'%(np.max(abs(f-ref)),np.max(abs(lengths-r)/r)))
        ref,r=f,lengths
x,y,z=Reals('x y z')
s=Solver()
s.add(z*2==1,x==36+32*z,y==36-32*z,x==52,y==20)
assert s.check()==sat
s.add(x==y)
assert s.check()==unsat
print('shear 52,20 sat and equal length unsat')
