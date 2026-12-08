"""Calibrate the collision and predict in conserved K sectors with relative position."""
import argparse
import csv
import hashlib
import math
import os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from common import CASES,DEPTH,N,save

HERE=Path(__file__).resolve().parent
K=2*np.pi*np.arange(N)/N


def calibrate(out):
    rows=[]
    recovered=np.zeros((4,4),complex)
    for inc in range(4):
        for dest in range(4):
            if inc in (0,3):
                amp=float(inc==dest)+0j
            else:
                amp={inc:complex(3/5),3-inc:complex(0,-4/5)}.get(dest,0j)
            xp,xm=abs(1+amp)**2/4,abs(1-amp)**2/4
            yp,ym=abs(1j+amp)**2/4,abs(1j-amp)**2/4
            rr,ii=xp-xm,yp-ym
            rows.append(dict(input=["RR","RL","LR","LL"][inc],output=["RR","RL","LR","LL"][dest],
                             x_plus=xp,x_minus=xm,y_plus=yp,y_minus=ym,re=rr,im=ii))
            recovered[dest,inc]=rr+1j*ii
    save(out/"contact_bench.csv",rows)
    return recovered


def prepare(center,k):
    a=np.zeros(N,complex)
    d=np.arange(-4,5)
    a[center+d]=(5-abs(d))*np.exp(1j*k*d)
    return a/np.linalg.norm(a)


def mobile_initial(a,b):
    x=np.arange(N)
    r=x[:,None]
    by_relative=a[(x[None,:]+r)%N]*b[x[None,:]]
    psi=np.zeros((N,N,2,2),complex)
    psi[:,:,0,1]=np.fft.fft(by_relative,axis=1,norm="ortho").T
    return psi


def advance(psi,free_a,free_b,contact):
    tmp=np.einsum("ac,bd,xycd->xyab",free_a,free_b,psi,optimize=True)
    tmp[:,0,:,:]=(tmp[:,0,:,:].reshape(N,4)@contact.T).reshape(N,2,2)
    out=np.empty_like(tmp)
    for a,da in enumerate((1,-1)):
        for b,db in enumerate((1,-1)):
            phase=np.exp(-1j*K*db)[:,None]
            out[:,:,a,b]=phase*np.roll(tmp[:,:,a,b],da-db,axis=1)
    return out


def snapshot(psi,after):
    raw=abs(psi)**2
    joint=raw.sum(axis=(0,1))
    nk=raw.sum(axis=(1,2,3))
    # K is the Fourier mode of x_B; q is conjugate to r=x_A-x_B.
    kq=(abs(np.fft.fft(psi,axis=1,norm="ortho"))**2).sum(axis=(2,3))
    ka=kq.sum(axis=0)
    kb=np.bincount(((np.arange(N)[:,None]-np.arange(N)[None,:])%N).ravel(),
                   weights=kq.ravel(),minlength=N)
    return joint,ka,kb,nk,np.vdot(psi,after)


def mobile(a,b,coins,contact):
    psi=mobile_initial(a,b)
    initial=snapshot(psi,advance(psi,*coins,contact))
    exposures=[]
    for _ in range(DEPTH):
        exposures.append(float(np.sum(abs(psi[:,0,:,:])**2)))
        psi=advance(psi,*coins,contact)
    return initial,snapshot(psi,advance(psi,*coins,contact)),exposures


def single_step(a,coin,pin):
    z=a@coin.T
    if pin is not None:
        z[42]=pin@z[42]
    return np.column_stack((np.roll(z[:,0],1),np.roll(z[:,1],-1)))


def pinned(a,b,coins,contact):
    pa=np.column_stack((a,0*a))
    pb=np.column_stack((0*b,b))
    # RL/LR collision would flip rail A with c,s. The pinned object causes
    # that rotation but does not evolve with A or transfer amplitude to B.
    pin=contact[np.ix_([1,2],[1,2])]
    def snap():
        j=np.outer((abs(pa)**2).sum(axis=0),(abs(pb)**2).sum(axis=0))
        ka=(abs(np.fft.fft(pa,axis=0,norm="ortho"))**2).sum(axis=1)
        kb=(abs(np.fft.fft(pb,axis=0,norm="ortho"))**2).sum(axis=1)
        nk=np.array([sum(ka[i]*kb[(n-i)%N] for i in range(N)) for n in range(N)])
        moment=np.vdot(pa,single_step(pa,coins[0],pin))*np.vdot(pb,single_step(pb,coins[1],None))
        return j,ka,kb,nk,moment
    initial=snap()
    exposures=[]
    for _ in range(DEPTH):
        # Coincidence of the two physical packets, even in the pinned rival.
        exposures.append(float(np.dot((abs(pa)**2).sum(axis=1),(abs(pb)**2).sum(axis=1))))
        pa=single_step(pa,coins[0],pin)
        pb=single_step(pb,coins[1],None)
    return initial,snap(),exposures


def record(case,model,pair,summaries,spectra,steps):
    initial,final,exposures=pair
    for epoch,data in (("in",initial),("out",final)):
        joint,ka,kb,nk,u=data
        a_left,b_right=joint[1,:].sum(),joint[:,0].sum()
        summaries.append(dict(case=case,model=model,epoch=epoch,norm=nk.sum(),
                p_RR=joint[0,0],p_RL=joint[0,1],p_LR=joint[1,0],p_LL=joint[1,1],
                A_left=a_left,B_right=b_right,H_A=np.sin(2*K)@ka,H_B=np.sin(2*K)@kb,
                covariance=joint[1,0]-a_left*b_right,U_re=u.real,U_im=u.imag,
                K_TV_from_initial=.5*sum(abs(nk-initial[3]))))
        for i in range(N):
            spectra.append(dict(case=case,model=model,epoch=epoch,bin=i,P_A=ka[i],P_B=kb[i],P_total_K=nk[i]))
    steps.extend(dict(case=case,model=model,layer=i,coincidence=x) for i,x in enumerate(exposures))


def predict(out):
    out.mkdir(exist_ok=True,parents=True)
    p=HERE/"T28_calibration.csv"
    if hashlib.sha256(p.read_bytes()).hexdigest()!="199b098d02294ce966c89aa15b815710cf52d7ab0979827e859f02af326e2be7":
        raise ValueError("Inherited T28 local calibration mismatch")
    with p.open() as stream:
        coin={r["material"]:np.array([[float(r['cos']),-1j*float(r['sin'])],
                                     [-1j*float(r['sin']),float(r['cos'])]]) for r in csv.DictReader(stream)}
    contact=calibrate(out)
    summaries,spectra,layers=[],[],[]
    for case,(x,y,ac,bc,enabled) in CASES.items():
        a,b=prepare(x,np.pi/4),prepare(y,-np.pi/4)
        gate=contact if enabled else np.eye(4)
        for model,runner in (("mobile",mobile),("pinned",pinned)):
            record(case,model,runner(a,b,(coin[ac],coin[bc]),gate),summaries,spectra,layers)
    for name,rows in (("forecast",summaries),("forecast_spectra",spectra),("forecast_layers",layers)):
        save(out/(name+".csv"),rows)
    paths=[p,out/"contact_bench.csv",out/"forecast.csv",out/"forecast_spectra.csv",out/"forecast_layers.csv"]
    (out/"lock.sha256").write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n" for f in paths))
    print(f"Locked {len(summaries)} ledgers and {len(spectra)} momentum rows.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    predict(ap.parse_args().out)
