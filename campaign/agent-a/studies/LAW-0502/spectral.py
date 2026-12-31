"""Phase spectroscopy against direct Bloch transport. Only external dependency is NumPy."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from math import pi

def solve(s,L,N,K,P,rows=None):
    n=np.arange(-N,N+1); h=len(n)
    u=np.linspace(-1,1,K,endpoint=False)
    kdiag=(2*n[None,:]+u[:,None])**2
    # Long-lattice recoil units, constant offset removed. Short recoil is 4.
    J=np.eye(h,k=-1)*(-L/4)
    B=np.eye(h,k=-2)*s
    H0=np.eye(h)*(2*n-1)**2+J+J.T+B+B.T
    gap=np.diff(np.linalg.eigvalsh(H0))[0]
    z=min(1.,(gap*2/L)**.5)
    t=np.arange(P)*2*pi/P
    phi=np.arctan2(z*np.sin(t),np.cos(t))
    weights=z/(np.cos(t)**2+(z*np.sin(t))**2)
    accumulated=np.zeros((3,3))
    ground=[]
    residual=0.
    lowest=1e3
    for i,f in enumerate(phi):
        A=J*np.exp(-1j*f)
        H=(A+A.conj().T+B+B.T)[None,:,:]+np.eye(h)[None,:,:]*kdiag[:,None,:]
        v,U=np.linalg.eigh(H)
        g=v[:,1:]-v[:,:1]
        lowest=min(lowest,float(g.min()))
        c=U[:,:,0]
        ground.append(c)
        def elements(Z):
            vec=c@(-1j*(Z-Z.conj().T)).T
            return np.einsum('kij,ki->kj',U[:,:,1:].conj(),vec)
        x=elements(A+2*B)
        y=elements(A)
        # r = rigid, l = long, plus = sum. Infer cross term from rates.
        f0=16/g**3
        rr=f0*abs(x)**2
        ll=f0*abs(y)**2
        cross=(f0*abs(x+y)**2-rr-ll)/2
        assert np.max(abs(cross-f0*(x.conj()*y).real))<1e-8
        values=np.stack([rr,cross,ll]).mean(axis=1).cumsum(axis=1)
        selected=values[:,[0,2,-1]].T
        if rows is not None: rows.append((weights[i],*selected[-1]))
        accumulated+=weights[i]*selected/P
        residual=max(residual,abs(1-selected[2,0]))
    # Plaquette comparator uses no matrix elements. At the seam u -> u+2
    # requires Fourier coefficients c'_n=c_(n+1).
    c=np.array(ground)
    nxt=np.roll(c,-1,axis=1)
    nxt[:,-1,:-1]=c[:,0,1:]
    nxt[:,-1,-1]=0
    ux=(c.conj()*nxt).sum(axis=-1)
    uy=(c.conj()*np.roll(c,-1,axis=0)).sum(axis=-1)
    phases=np.angle(ux*np.roll(uy,-1,axis=1)*np.roll(ux.conj(),-1,axis=0)*uy.conj())
    count=phases.sum()/(2*pi)
    return gap,lowest,accumulated,count,residual,np.max(abs(phases)),min(np.min(abs(ux)),np.min(abs(uy)))
if __name__=="__main__":
    print('S L N K P edge gap grid min Itt Itp Ipp signed integral of plaquette phase max rigid residual (floor 1e-10) max curvature phase min overlap')
    for s,L in [(0,25),(4,25),(8,25),(12,25),(15,25),(10,20)]:
        rows=[]
        for n,k,p in [(7,8,32),(10,16,128),(14,24,512)]:
            edge,gap,I,c,err,ph,over=solve(s,L,n,k,p,rows if n==14 else None)
            print(s,L,n,k,p,'%.7f %.7f %.10f %.10f %.7f %.7f %.1e %.4f %.4f'%(edge,gap,*I[2],c,max(1.e-10,err),ph,over),flush=True)
        assert abs(c-1)<1e-8 and err<1e-8 and abs(I[2,0]-1)<1e-8 and abs(I[2,1]-1)<1e-8
        print('one and three lines',*[round(float(x),6) for x in I[:2].flatten()])
        tt,tp,pp=I[2]
        assert tp*tp <= tt*pp+1e-8
        anti= -tp/tt
        null=(tp-tp)/tt
        eps=.001
        fake=(tp+eps*pp)/(tt+2*eps*tp+eps*eps*pp)
        print('reverse %.7f return %.7f tag-leakage %.7f pitch ratio %.7f'%(anti,null,fake,np.sqrt(tt+2*eps*tp+eps*eps*pp)))
        if s==15:
            v=solve(s,L,15,32,768)
            assert np.max(abs(v[2][2]-I[2]))<1e-7
            print('deep refinement 31 modes 32 momenta 768 phases',*[round(float(i),7) for i in v[2][2]])
        # Exploratory calibration. Fit a constant quadratic response from even phases.
        w,r,h,b=np.asarray(rows).T
        a,d=r+2*eps*h+eps**2*b,h+eps*b
        X=np.stack([np.ones(len(a)),d,b],axis=1)
        if s==0:
            assert np.max(np.abs(h-b))<1e-8 and np.max(np.abs(r-h))<1e-8
            print('rigid direction unresolved in sliding case')
        else:
            fit=np.linalg.lstsq(X[::2],a[::2],rcond=None)[0]
            e=fit[1]/2
            t=a-2*e*d+e*e*b
            held=max(abs(t[1::2]-fit[0]))
            integral=np.mean(w*(d-e*b))/fit[0]
            print('calibrated leak %.9f pitch %.9f count %.9f quadratic defect %.1e held error %.1e'%
                  (e,fit[0]**.5,integral,max(1e-9,abs(fit[2]+e**2)),max(1e-9,held)))
            assert abs(e-eps)<1e-8 and abs(integral-1)<1e-8 and held<1e-8
