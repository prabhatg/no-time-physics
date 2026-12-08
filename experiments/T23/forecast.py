"""Isolated material response calibration and local multireflection composition."""
import argparse,os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from common import HERE,K0,PACKETS,ROUTES,IDENT,entries,readout,spectrum,write


def isolated(tag,k):
    # Site continuity t=I+r plus the discrete site equation for each launch basis.
    v=np.zeros((3,3),complex)
    if tag!=".":
        j,g=(1,2/3) if tag=="A" else (2,1.)
        v[0,j]=v[j,0]=g
    E=-2*np.cos(k)
    # Unknowns are r and t referred at the site (x=0).
    A=np.block([[-IDENT,IDENT],[-np.exp(1j*k)*IDENT,v-(E+np.exp(1j*k))*IDENT]])
    rhs=np.row_stack((IDENT,np.exp(-1j*k)*IDENT))
    r,t=np.split(np.linalg.solve(A,rhs),2)
    return r,t


def calibrated(out):
    data,fit={},[]
    records=[]
    for tag in ("A","B","."):
        r,t=isolated(tag,K0)
        v=2j*np.sin(K0)*(IDENT-np.linalg.inv(t))
        data[tag]=v
        fit+=entries(v,material=tag)
        for k in (K0,K0-.29,K0+.24):
            obs_ref,obs_trans=isolated(tag,k)
            model=np.linalg.solve(IDENT-v/(2j*np.sin(k)),IDENT)
            for label,obs,pred in (("t",obs_trans,model),("r",obs_ref,model-IDENT)):
                for i,j in np.ndindex(obs.shape):
                    records.append(dict(material=tag,role="fit" if k==K0 else "validation",k=k,kind=label,
                        i=i,j=j,re=obs[i,j].real,im=obs[i,j].imag,
                        forecast_re=pred[i,j].real,forecast_im=pred[i,j].imag,error=abs(obs[i,j]-pred[i,j])))
    write(out,"isolated_calibration.csv",records)
    write(out,"fitted_onsite.csv",fit)
    return data


def combine(k,word,vs):
    z=np.exp(1j*k); z2=z*z
    local={tag:np.linalg.solve(IDENT-v/(2j*np.sin(k)),IDENT) for tag,v in vs.items()}
    t=local[word[0]]
    rl,rr,tl,tr=t-IDENT,t-IDENT,t,t
    for tag in word[1:]:
        t=local[tag]; r=t-IDENT
        forward=np.linalg.solve(IDENT-z2*rr@r,tl)
        backward=np.linalg.solve(IDENT-z2*r@rr,t)
        rl,rr,tl,tr=(rl+z2*tr@r@forward,r+z2*t@rr@backward,z*t@forward,z*tr@backward)
    return {"R":rl[:,0],"T":tl[:,0]*np.exp(-1j*k*(len(word)-1))}


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    vs=calibrated(out)
    dens,readings,spectra,refinements=[],[],[],[]
    for band,width in PACKETS.items():
        for order in (128,256):
            u,wu=roots_legendre(order)
            k=K0+width*u
            weights=wu*width*spectrum(k,width)**2
            # Integral cos^4 over [-w,w] is 3w/4 in this convention.
            weights/=3*width/4
            for ki,wi in zip(k,weights):
                spectra.append(dict(packet=band,order=order,k=ki,E=-2*np.cos(ki),v=2*np.sin(ki),probability=wi))
            for label,word in ROUTES.items():
                streams=[combine(x,word,vs) for x in k]
                fixed=combine(K0,word,vs)
                for port in ("T","R"):
                    amps=np.array([s[port] for s in streams])
                    D=np.einsum("k,ki,kj->ij",weights,amps,amps.conj())
                    if order==128:
                        refinements.extend(entries(D,packet=band,route=label,port=port))
                        continue
                    mean=weights@amps
                    for kind,d in (("inclusive",D),("center",np.outer(fixed[port],fixed[port].conj())),
                                   ("projected",np.outer(mean,mean.conj()))):
                        dens.extend(entries(d,packet=band,route=label,port=port,rule=kind))
                        readings.append(dict(packet=band,route=label,port=port,rule=kind,**readout(d)))
    write(out,"predicted_density.csv",dens)
    write(out,"predictions.csv",readings)
    write(out,"coarse_density.csv",refinements)
    write(out,"spectra.csv",spectra)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    main(ap.parse_args().out)
