"""Independent checks of the boundary solver, finite-support curvature, and mechanical records."""
import numpy as np,json
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import spsolve
from scipy.optimize import brentq
from design import cases,inputs,geometry,links
from stationary import Problem
def direct(i,E):
    c=cases[i]
    H,B=12,3
    co,w=geometry(H,B); n=len(co); D=eye(n)
    S,R=links(c[-2])
    line=diags(np.full(n-1,-.5),-1,shape=(n,n))
    jump=diags(-.5*(co[:-1]==0),-1,shape=(n,n))
    unit=eye(5)
    op=kron(unit,kron(D,line)+kron(line,D))+kron(S-np.eye(5),kron(D,jump))+kron(R-np.eye(5),kron(jump,D))
    if c[-2]=='defect':op-=2*kron(S,kron(diags((co==1).astype(float)),jump))
    op=(op+op.T-1j*kron(unit,kron(D,diags(w))+kron(diags(w),D))).tocsc()
    X,Y,_=inputs(c,H,B)
    field=[]
    for x,y in zip(X,Y):
        src=np.zeros((5,n,n),complex);src[0]=np.outer(y,x)
        z=spsolve(E*eye(5*n*n)-op,src.ravel())
        field.append(z.reshape(5,n,n))
    A=np.array(field) if len(field)>1 else np.repeat(field,4,axis=0)
    A=A/2
    for j,s in [(3,1),(4,-1)]:
        a,b=A[1,j].copy(),A[2,j].copy()
        A[1,j]=np.cos(np.pi/6)*a+s*.5*b
        A[2,j]=np.cos(np.pi/6)*b-s*.5*a
    flux=[]
    for axis in (1,0):
        for side in (co<=0,co>0):
            W=(w*side)[:,None] if axis==0 else (w*side)[None,:]
            flux.append(((abs(A)**2*W).sum(axis=(2,3))/np.pi).T)
    return np.max(abs(np.array(flux)-Problem(H,B,[i]).energy(E)[i]))
for i in [0,8,10,13]:
    print('direct inverse tiny artificial source',cases[i][0],direct(i,.193))
# Gaussian marker |m> of intensity rms sigma_p in momentum. A complete
# intermediate sector record has zero off-diagonal overlap even for balanced paths.
def momentum(M,L,k,a):
    p=[]
    for i in range(2):
        for j in range(3):
            x=5+.21*i+k*i*j
            y=7+.135*j-.012*j*(j-1)
            p.append(brentq(lambda r:np.hypot(x,r)+np.hypot(y,r)+np.hypot(M,a*r)-14-M,0,15))
    return np.array(p).reshape(2,3)
def prob(M,L,a,sigma,kind):
    p=momentum(M,L,0,a)
    phase=L*(p-p[0,0])
    if kind==1:phase=phase[:,0,None]+phase[0,None,:]
    amp=np.exp(1j*phase.ravel())/np.sqrt(6)
    diff=p.ravel()[:,None]-p.ravel()[None,:]
    if sigma is None: overlap=np.eye(6)
    else: overlap=np.exp(-((a*diff)**2)/(8*sigma*sigma))
    rho=np.outer(amp,amp.conj())*overlap
    assert np.linalg.eigvalsh(rho)[0]>-1e-10
    return (rho.sum().real/6,np.trace(rho@rho).real)
g=json.load(open('grid640_68_12.json'))
for a in [0,2]:
    for m in (10,30):
        p=momentum(m,43,0,a)
        rect=43*(p[1,1:]+p[0,0]-p[1,0]-p[0,1:])
        print('support',m,'momentum factor',a,'unwrapped defects',rect,'negative?',np.all(rect<0))
        assert np.all((rect<0)&(rect>-np.pi))
for name in ['early','replay','B']:
    a,b,c,d=np.array(g[name][1])[:,3:].sum((0,1))
    for sig in (np.inf,.20,.05,.005,None):
        full,sep=[sum(t*prob(30,7,f,sig,i)[0] for t,f in [(a+d,2),(b+c,0)]) for i in (0,1)]
        print('record',name,sig,'joint and matched marginal rival',full,sep,'gap',abs(full-sep))
for key in ['replay','defect','early','B']:
    p=np.array(g[key][1])[:,3:].sum()
    print('rank-one shell',key,'mean-source mass bias at R=40',4*p*(1-p)/80)
print('one-turn phase witness',abs(1-np.exp(2j*np.pi)))
