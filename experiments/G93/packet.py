"""Real-space coin, opposite shifts and phase readout using a coherent local analyzer."""
import numpy as np


def mode(theta,k):
    """Derive launch polarization numerically from the single-mode update."""
    c,s=np.cos(theta),np.sin(theta)
    coin=np.array([[c,-1j*s],[-1j*s,c]])
    step=np.diag(np.exp(np.array([-1j*k,1j*k])))@coin
    eigen,basis=np.linalg.eig(step)
    i=np.argmin(eigen.imag)
    if eigen[i].imag>=0:
        raise ValueError("Positive phase branch is not resolved")
    vector=basis[:,i]/np.linalg.norm(basis[:,i])
    return -np.angle(eigen[i]),vector


def evolve(r,l,c,s):
    # Each updated amplitude uses only the two incident channels at one site.
    after_r=c*r-1j*s*l
    after_l=c*l-1j*s*r
    return np.roll(after_r,1),np.roll(after_l,-1)


def simulate(theta,k,width_coefficient,fronts=80,stride=5):
    sigma=width_coefficient/theta
    n=1<<(int(np.ceil(np.log2(2*(8*sigma+fronts+5)))))
    x=np.arange(-n//2,n//2)
    envelope=np.exp(-x*x/(4*sigma*sigma)+1j*k*x)
    envelope/=np.linalg.norm(envelope)
    _,pol=mode(theta,k)
    r,l=pol[0]*envelope,pol[1]*envelope
    c,s=np.cos(theta),np.sin(theta)
    traces=[]
    for front in range(fronts+1):
        if front%stride==0:
            density=abs(r)**2+abs(l)**2
            norm=density.sum()
            center=np.dot(x,density)/norm
            left=int(np.floor(center)); fraction=center-left
            pair=np.array([left,left+1],dtype=int)
            field=np.conj(pol[0])*r[pair+n//2]+np.conj(pol[1])*l[pair+n//2]
            demod=field*np.exp(-1j*k*pair)
            observed=((1-fraction)*demod[0]+fraction*demod[1])*np.exp(1j*k*center)
            traces.append(dict(front=front,center=center,norm=norm,
                               projection_re=observed.real,projection_im=observed.imag))
        if front<fronts:
            r,l=evolve(r,l,c,s)
    fronts_a=np.array([t["front"] for t in traces],float)
    centers=[t["center"] for t in traces]
    values=np.array([complex(t["projection_re"],t["projection_im"]) for t in traces])
    angles=np.unwrap(np.angle(values*np.conj(values[0])))
    for row,raw in zip(traces,angles):
        row["unwrapped_phase"]=raw
    v=np.polyfit(fronts_a,centers,1)[0]
    mu=-np.polyfit(fronts_a,angles,1)[0]
    return dict(grid=n,sigma=sigma,v_measured=v,mu_measured=mu,R_measured=mu/theta,
                measured_lorentz=np.sqrt(1-v*v),max_norm_error=max(abs(t["norm"]-1) for t in traces),
                min_projection=min(abs(values)),max_phase_step=max(abs(np.diff(angles)))),traces


def ballistic(rightward):
    n=256
    r=np.zeros(n,complex);l=r.copy()
    (r if rightward else l)[n//2]=1
    x=np.arange(-n//2,n//2)
    for _ in range(80):
        r,l=evolve(r,l,1.,0.)
    return np.dot(x,abs(r)**2+abs(l)**2)/80
