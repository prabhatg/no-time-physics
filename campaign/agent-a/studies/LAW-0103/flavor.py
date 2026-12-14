"""Two mediators share a deformable torus. Both mass bases move."""
import numpy as np,csv
from scipy.optimize import root,minimize
from profiles import C,B,P,Q,L,fy,pi,H
from selection import m,d
from scipy.sparse.linalg import eigsh,LinearOperator
m=m/m.max()
Ce=m.mean()
Be=(m[0]-Ce)*(1+4*pi*pi*L)/fy
De=(m[1]-m[2])*(1+4*pi*pi*L)/(np.sqrt(3)*fy)
def solve(n,eta,r,branch):
    x,y=np.indices((n,n))*2*pi/n
    k=np.fft.fftfreq(n)*n
    t,s=np.meshgrid(k,k,indexing='ij')
    lap=4*pi*pi*(t*t/L+s*s*L)
    inv=1/np.sqrt(np.where(lap==0,1,lap));inv[0,0]=0
    def conv(a,h):return np.fft.ifft2(np.fft.fft2(a)*h).real
    def sources(Y):
        u,v=conv(Y.reshape(2,n,n),inv)
        z=np.exp(1j*(x+u));c=np.cos(y+v);a=np.sin(y+v)
        h=z*(P+Q*c)
        j=np.stack([C+B*c+2*h.real,Ce+Be*c+De*a])
        psi=conv(j,1/(1+lap))
        w=eta*psi*np.array([1,r])[:,None,None]
        g=np.stack([-2*w[0]*h.imag,-w[0]*(B+2*(z*Q).real)*a+w[1]*(De*c-Be*a)])
        return psi,w,j,g
    def E(Y):
        psi,w,j,g=sources(Y)
        return .5*(Y@Y-(w*j).sum()),Y-conv(g,inv).ravel()
    def stationary(Y):
        res=root(lambda q:E(q)[1],Y,method='krylov',options=dict(fatol=2e-12,maxiter=80))
        if not res.success:print('root failed',n,eta,r,branch,res.message,flush=True)
        return res.x
    Y=stationary(np.zeros(2*n*n))
    if branch:
        pert=conv(np.array([np.sin(x),np.sin(y)]),np.sqrt(lap)).ravel()
        opt=minimize(E,Y+branch*.1*pert/np.sqrt(2),jac=True,method='L-BFGS-B',
                     options=dict(maxiter=400,ftol=1e-15,gtol=2e-10))
        if not opt.success:print('minimize',opt.message)
        Y=stationary(opt.x)
    psi,w,j,g=sources(Y)
    def mass(z):
        F=np.fft.fft2(z)/n**2*np.exp(-pi*(L*t*t+s*s/L)/6)
        return np.array([[(F*np.exp(2j*pi*s*(i+t/2)/3))[(t+i-l)%3==0].sum() for i in range(3)] for l in range(3)])
    A,R=map(mass,psi)
    if not eta:assert max(abs(A-H).max(),abs(R-np.diag(m)).max())<1e-10
    nu,V=np.linalg.eigh(A.conj().T@A)
    ch,W=np.linalg.eigh(R.conj().T@R)
    mix=abs(W.conj().T@V)**2
    ratios=np.sqrt(ch/ch[-1])[:2]/m[:2]
    obs=[mix[0,2],mix[0,1]/(1-mix[0,2]),mix[1,2]/(1-mix[0,2]),nu[1]-nu[0],nu[2]-nu[0]]
    passed=all(d[a][1]<=b<=d[a][2] for a,b in zip(['s13','s12','s23','d21','d31'],obs)) and max(abs(ratios-1))<.01
    # Check curvature in preconditioned phase variables (directional derivative of gradient).
    def hv(v):
        h=.0001
        return (E(Y+h*v)[1]-E(Y-h*v)[1])/(2*h)
    val=1 if eta==0 else eigsh(LinearOperator((len(Y),len(Y)),matvec=hv,dtype=float),k=1,which='SA',
                  return_eigenvectors=False,v0=np.random.default_rng(103).normal(size=len(Y)),tol=1e-6)[0]
    res=abs(conv(Y.reshape(2,n,n),np.sqrt(lap))-g).max()
    return np.array([*obs,*ratios,res,val,int(passed)])
with open('flavor.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('n,eta,charged_weight,branch,s13,s12,s23,d21,d31,emass_ratio,mumass_ratio,residual,curvature,pass'.split(','))
    for r in [0,.001,.01]:
        for eta,sign in [(0,0),(.1,0),(1,-1),(1,1)]:
            for n in [32,64]:
                vals=solve(n,eta,r,sign)
                out.writerow([n,eta,r,sign,*vals])
                if n==32:ref=vals
                else:print(r,eta,sign,vals,'s13 change',abs(vals[0]-ref[0]),flush=True)
