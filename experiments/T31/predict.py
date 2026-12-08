"""Finite homogeneous Fourier prediction and local-patch untagged insertion forecast."""
import argparse
from pathlib import Path
import numpy as np
from inputs import cases,calibrate,table,launch,support,DOSES,N,GAINS


def mode_advance(momentum,theta,pol):
    cs,sn=np.cos(theta),np.sin(theta)
    c=cs*np.cos(momentum); s=np.hypot(sn,cs*np.sin(momentum))
    omega=np.arctan2(s,c)
    next_r=np.exp(-1j*momentum)*(cs*pol[0]-1j*sn*pol[1])
    next_l=np.exp(1j*momentum)*(cs*pol[1]-1j*sn*pol[0])
    part=np.sin(N*omega)/s
    return tuple(np.cos(N*omega)*p+part*(nxt-c*p) for p,nxt in zip(pol,(next_r,next_l)))


def insertions(orb,pol,theta,mask,tag):
    psi=pol[:,None]*orb
    deriv=np.zeros_like(psi)
    c,s=np.cos(theta),np.sin(theta)
    def advance(vec):
        return np.stack([np.roll(c*vec[0]-1j*s*vec[1],1),
                         np.roll(c*vec[1]-1j*s*vec[0],-1)])
    for _ in range(N):
        weight=psi if tag=="visit" else psi[::-1]
        deriv=advance(deriv+weight*mask)
        psi=advance(psi)
    k1=np.vdot(psi,deriv).real
    k2=np.vdot(deriv,deriv).real
    return k1,k2


def predict(out):
    out.mkdir(parents=True,exist_ok=True)
    bench,gains=calibrate()
    table(out/"tag_calibration.csv",bench)
    rows=[]
    for spec in cases():
        pos,orb,pol=launch(spec); theta=spec["theta"];k=spec["k"];v=spec["v"]
        mask=support(spec,pos)
        lorentz=np.sqrt(1-v*v)
        freq=2*np.pi*np.fft.fftfreq(len(pos))
        spectral_prob=abs(np.fft.fft(orb))**2/len(orb)
        for tag in ("visit","mass"):
            plane=1. if tag=="visit" else np.cos(k)*lorentz
            k1,k2=(None,None) if spec["region"]=="uniform" else insertions(orb,pol,theta,mask,tag)
            for dose in DOSES:
                dial=dose/gains[tag]
                # The generator is allowed its hardware rate. Forecast inputs are the
                # calibrated per-front dose g and measured material primitive.
                if spec["region"]=="uniform":
                    method="phase" if tag=="visit" else "momentum_blocks"
                    if tag=="visit": forecast=np.exp(-1j*dose*N)
                    else:
                        plus=mode_advance(freq,theta+dose/2,pol)
                        minus=mode_advance(freq,theta-dose/2,pol)
                        forecast=np.sum(spectral_prob*(np.conj(minus[0])*plus[0]+np.conj(minus[1])*plus[1]))
                    bound=0.
                else:
                    method="untagged_Taylor2"
                    forecast=1-1j*dose*k1-dose*dose*k2/2
                    bound=(dose*N)**3/6
                rows.append(dict(**spec,tag=tag,dose=dose,dial=dial,method=method,
                                 plane_rate=plane,lorentz=lorentz,untagged_k1=k1,untagged_k2=k2,
                                 F_re=forecast.real,F_im=forecast.imag,visibility=abs(forecast),bound=bound))
    table(out/"predictions.csv",rows)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--out",type=Path,required=True)
    predict(ap.parse_args().out)
