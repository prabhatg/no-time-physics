"""Two-transverse-coordinate periodic slice (one transverse dimension per particle)."""
import numpy as np
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import expm_multiply
import csv,sys
def norm(x):return np.linalg.norm(x.ravel())
def mean(a,b):return np.vdot(a,b).real
def periodic(x):return np.sin(np.pi*x/16)*16/np.pi
def fmt(x):return '%.9g'%x
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('n impact T norm_error envelope split_difference change_K interaction_drop mean_Pa mean_Pb imbalance velocity_bound total_shift_error'.split())
for n in [24,48,96]:
    dx=16/n
    x=np.arange(n)*dx-8
    sep=x[:,None]-x[None,:]
    v=.2*np.log(.04+periodic(sep)**2)
    D=diags([1.,-2.,1.],[-1,0,1],shape=(n,n),format='lil')
    D[0,-1]=D[-1,0]=1
    D=-D.tocsr()/dx**2
    K=kron(D,eye(n),format='csr')/4+kron(eye(n),D,format='csr')/2
    k=4*np.sin(np.pi*np.fft.fftfreq(n))**2/dx**2
    ks=k[:,None]/4+k[None,:]/2
    for r in [.8,3.5]:
        psi=np.exp(-.5*((periodic(x[:,None]+r/2)/.65)**2+(periodic(x[None,:]-r/2)/.65)**2))
        psi=psi/norm(psi)
        dif=lambda a,i:(np.roll(a,-1,axis=i)-a)/dx
        slopes=[abs(dif(v,i)).max() for i in (0,1)]
        widths=[norm(dif(psi,i)) for i in (0,1)]
        # discrete [K,V] in quadratic form, Cauchy on forward edges
        C=sum(g*(w+g)/m for g,w,m in zip(slopes,widths,[2,1]))
        trans=lambda a:np.roll(a,(1,1),axis=(0,1))
        for t in [.005,.05,.5]:
            exact=expm_multiply(-1j*(t*K+diags(v.ravel())),psi.ravel()).reshape(n,n)
            U=lambda a,step:np.fft.ifft2(np.fft.fft2(a)*np.exp(-1j*step*ks))
            approx=U(psi*np.exp(-1j*v),t)
            err=norm(exact-approx)
            bound=np.sqrt(t*C)
            assert err<=bound+1e-8
            reps=128
            temp=U(psi,t/(2*reps))
            kick=np.exp(-1j*v/reps)
            drift=np.exp(-1j*ks*t/reps)
            for _ in range(reps):
                temp=np.fft.ifft2(np.fft.fft2(temp*kick)*drift)
            split=U(temp,-t/(2*reps))
            e2=norm(exact-split)
            assert e2<1e-5
            P=[np.vdot(exact,dif(exact,i)).imag for i in (0,1)]
            work=mean(exact,K@exact.ravel())-mean(psi,K@psi.ravel())
            drop=(mean(psi,v*psi)-mean(exact,v*exact))/t
            shift=abs(np.vdot(exact,trans(exact))-np.vdot(psi,trans(psi)))
            assert shift<1e-10 and abs(work-drop)<1e-8 and abs(norm(exact)-1)<1e-10
            assert abs(work)<C+1e-10
            out.writerow([n,r,t,*map(fmt,[err,bound,e2,work,drop,*P,sum(P),C,round(shift,12)])])
