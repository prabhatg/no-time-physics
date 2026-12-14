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

    return A,R,abs(conv(Y.reshape(2,n,n),np.sqrt(lap))-g).max()
from scipy.linalg import expm
with open('protection.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('n,eta,r,branch,strain,s13,s12,s23,d21,d31,emass_ratio,mumass_ratio,zero_mode,residual,charged_pass,gap_pass'.split(','))
    D=np.diag(m)
    for r in [.001,.01]:
        for eta,branch in [(.1,0),(1,-1),(1,1)]:
            for n in [32,64]:
                A,R,err=solve(n,eta,r,branch)
                nu,V=np.linalg.eigh(A.conj().T@A)
                for strain in [0,.01]:
                    unit=expm((strain+1j)*(R-D))
                    _,sv,uh=np.linalg.svd(D@unit)
                    ratios=sv[::-1][:2]/sv[0]/m[:2]
                    mix=abs(uh[::-1]@V)**2
                    y=[mix[0,2],mix[0,1]/(1-mix[0,2]),mix[1,2]/(1-mix[0,2]),nu[1]-nu[0],nu[2]-nu[0]]
                    zero=np.linalg.svd(np.diag([0,m[1],1])@unit,compute_uv=False)[-1]
                    out.writerow([n,eta,r,branch,strain,*y,*ratios,zero,err,int(max(abs(ratios-1))<.01),int(all(d[k][1]<=x<=d[k][2] for k,x in zip(['d21','d31'],y[3:])))])
                    if n==64:print(eta,branch,r,strain,ratios,y[0],y[3],zero)
                    if not strain:assert max(abs(ratios-1))<1e-7
