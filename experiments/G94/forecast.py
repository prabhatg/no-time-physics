"""Calibrated spectral prediction on a moving null boundary."""
from pathlib import Path
import hashlib
import numpy as np
from common import N,X,MAX_RANGE,PACKETS,EMISSIONS,prepare,scale,ring_step,save,read,stats


def reference():
    # One known occupied left-moving input at the neighboring standard badge.
    # The local marker splits intensity 3/4 into a time-stamped orthogonal record.
    echo=0.;pending=None
    stage,count=0,0
    for front in range(1,12):
        stage,count=ring_step(stage,count)
        if echo:
            return dict(reference_tiles=1,source_emit=0,source_receive=count,
                        detected=echo,no_record=1-echo)
        if pending is not None:
            pending-=1
            if pending==0:
                echo=.75
        if front==1:
            pending=2
    raise RuntimeError("No reference return")


def forecasting(out):
    if (out/"lock.sha256").exists():
        raise ValueError("A fresh forecast directory is required")
    out.mkdir(parents=True,exist_ok=True)
    save(out/"badge_standard.csv",[reference()])
    ref=read(out/"badge_standard.csv")[0]
    c_a=scale()
    eta=float(ref["detected"])
    delay_ticks=float(ref["source_receive"])-float(ref["source_emit"])-c_a*float(ref["reference_tiles"])
    per_front=c_a/2
    bins,summary=[],[]
    q=2*np.pi*np.fft.fftfreq(N)
    for packet in PACKETS:
        psi,c,s,k,group,broad=prepare(packet)
        psi0=np.fft.fft(np.fft.ifftshift(psi,axes=1),axis=1)
        step=np.vstack((np.exp(-1j*q)*(c*psi0[0]-1j*s*psi0[1]),
                        np.exp(1j*q)*(c*psi0[1]-1j*s*psi0[0])))
        omega=np.arccos(np.clip(c*np.cos(q),-1,1))
        minus,plus=np.exp(-1j*omega),np.exp(1j*omega)
        before=(step-plus*psi0)/(minus-plus)
        after=psi0-before
        minus_ray,plus_ray=minus*np.exp(1j*q),plus*np.exp(1j*q)
        def ahead(front,ray):
            state=np.fft.fftshift(np.fft.ifft(before*minus**front+after*plus**front,axis=1),axes=1)
            return (abs(state[:,X>ray])**2).sum()
        for u in EMISSIONS:
            mvec=before*minus**u
            pvec=after*plus**u
            mass,occ=[],[]
            for j in range(1,MAX_RANGE+1):
                mvec*=minus_ray
                pvec*=plus_ray
                rr,ll=(mvec+pvec).sum(axis=1)/N
                mass.append(eta*abs(ll)**2)
                occ.append(eta*(abs(rr)**2+abs(ll)**2))
            ticks=per_front*u+c_a*np.arange(1,MAX_RANGE+1)+delay_ticks
            M,mean,std=stats(ticks,mass,per_front*u,delay_ticks,c_a)
            a0,aend=ahead(u,0),ahead(u+MAX_RANGE,MAX_RANGE)
            for j,(when,value,bad) in enumerate(zip(ticks,mass,occ),1):
                bins.append(dict(case=packet[0],u=u,return_tick=int(when),range=j,
                                 mass=value,occupancy_rival=bad))
            summary.append(dict(case=packet[0],u=u,emission_tick=int(per_front*u),mass=M,
                  no_record=1-M,range_mean=mean,range_sd=std,eligible_ahead=a0,still_ahead=aend,
                  free_flux_error=abs(M/eta-(a0-aend)),rival_mass=sum(occ),
                  G93_plane_group_v=group,G93_broad_measured_v=broad))
    save(out/"forecast_bins.csv.gz",bins)
    save(out/"forecast.csv",summary)
    with (out/"lock.sha256").open("w") as f:
        for name in ("badge_standard.csv","forecast.csv","forecast_bins.csv.gz"):
            f.write(hashlib.sha256((out/name).read_bytes()).hexdigest()+"  "+name+"\n")


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--out",required=True,type=Path)
    forecasting(p.parse_args().out)
