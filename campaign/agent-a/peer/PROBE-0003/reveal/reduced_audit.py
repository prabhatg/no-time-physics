"""Agent A independent calibration audit, using the public PROBE-0003 inputs only."""
from pathlib import Path
import json
import numpy as np

ROOT=Path(__file__).resolve().parent
read=lambda name:json.loads((ROOT/name).read_text())
derived=read("derived-inputs.json")
raw=read("raw-counts.json")
npz=np.load(ROOT/"derived-draws.npz",allow_pickle=False)
names=npz["names"].tolist()
v=np.vstack([[derived["point"][k] for k in names],npz["draws"]])
col={k:v[:,i] for i,k in enumerate(names)}


def ramsey(row):
    def contrast(key):
        plus,minus,_=row["ramsey"][key]
        return (plus-minus)/(plus+minus)
    return contrast("cos")+1j*contrast("sin")


def through_two(spin,source,angles,e):
    # In conserved M, |down,m> and |up,m-1> span a two-dimensional block.
    # source = n=1-m, order = |down,m>,|up,m-1>; e=exp(i*phi).
    if (spin==0 and source==0) or (spin==1 and source==2):
        return np.ones(len(e)),np.zeros(len(e)) if source==0 else np.ones(len(e))
    lower_n=source if spin==1 else source-1
    i=0 if spin==1 else 1
    proj=np.array([np.sqrt((lower_n+1)/3),np.sqrt((2-lower_n)/3)])
    P=np.outer(proj,proj)
    Q=np.eye(2)-P
    first=P+angles[0][:,None,None]*Q
    second=P+angles[1][:,None,None]*Q
    after1=first[:,:,i]
    # Remove the common e^(i lower_n phi); it cancels with the bypass.
    after_hold=after1*np.column_stack((np.ones(len(e)),e))
    out=np.einsum("ijk,ik->ij",second,after_hold)
    coherent=out[:,i] if i==0 else e.conjugate()*out[:,i]
    recoil=np.sum(abs(out[:,np.array([lower_n,lower_n+1])>0])**2,axis=1)
    return coherent,recoil


def reads(q,e,angles,eta):
    amp=np.zeros(len(e),dtype=complex)
    amp1=np.zeros_like(amp)
    active_recoil=np.zeros(len(e))
    for spin,w in enumerate((1-q,q)):
        for source,z in enumerate((1-eta,eta)):
            a,r=through_two(spin,source,angles,e)
            amp+=w*z*a
            if source: amp1+=w*z*a
            active_recoil+=w*z*r
    return amp,amp1,(active_recoil+eta)/2


eta=np.clip(col["depol"],0,1)
r0=ramsey(raw["controls"]["R0"])
rms={k:float(np.angle(ramsey(row)/r0)) for k,row in {**raw["controls"],**raw["settings"]}.items()}
ref=[f"R{k}" for k in range(1,6)]
rphase=np.array([rms[k] for k in ref])
ca=np.array([np.angle(col[k+":kappa_re"][0]+1j*col[k+":kappa_im"][0]) for k in ref])
rho=float(np.dot(rphase,ca)/np.dot(rphase,rphase))
results=[]; monitor_over_one={}
labels=sorted(raw["settings"])
for h in labels:
    phi=col["rho"]*col[h+":ramsey_phase"]
    e=np.exp(1j*phi)
    ans=np.zeros((len(e),4))
    monitor_over_one[h]=[]
    for a in (0,1):
        s=f"s{a}"
        pulses=[-np.exp(1j*col[f"eps:c{i}{s}"]) for i in (1,2)]
        alignment,_,_=reads(np.clip(col["q_aligned:"+s],0,1),e,pulses,eta)
        M=(col[f"{h}:C:{s}"]+1j*col[f"{h}:S:{s}"])/alignment
        monitor_over_one[h].append([float(abs(M[0])),float(np.mean(abs(M[1:])>1))])
        M=M/np.maximum(1,abs(M))
        cross,cross1,recoil=reads(np.clip(col["q_bisector:"+s],0,1),e,pulses,eta)
        n=np.array(raw["settings"][h]["holdout_switch_counts"])
        nq=np.array(raw["settings"][h]["quadrature_switch_counts"])
        ans[:,0]+=n[a]/sum(n)*(1-(M*cross).real)/2
        ans[:,1]+=n[a]/sum(n)*recoil
        ans[:,2]+=n[a]/sum(n)*(recoil-(M*cross1).real)/2
        ans[:,3]+=nq[a]/sum(nq)*(1+(M*cross).imag)/2
    results.append(ans)
vals=np.stack(results,axis=1)
out={"labels":labels,"order":["dark","one_recoil","dark_and_one","dark_quadrature"],
     "central":vals[0].tolist(),"se_conditional_calibration":vals[1:].std(axis=0,ddof=1).tolist(),
     "monitor_magnitude_and_fraction_draws_above_unit_modulus":monitor_over_one,
     "calibrated_rate":rho,"max_abs_raw_minus_supplied_Ramsey_phase":max(abs(rms[k]-col[k+":ramsey_phase"][0]) for k in labels),
     "unwrapped_echo_phases":[float(col["rho"][0]*rms[k]) for k in labels],
     "rho_difference_against_supplied":rho-col["rho"][0]}
(ROOT/"reduced-audit.json").write_text(json.dumps(out,indent=2)+"\n")
np.savez_compressed(ROOT/'reduced-draw-predictions.npz',vals=vals)
print(f"reference rho={rho:.12f}; all twelve raw Ramsey phases max error {out['max_abs_raw_minus_supplied_Ramsey_phase']:.3g}")
for h,xx in zip(labels,vals[0]): print(h,*[f"{t:.9f}" for t in xx])
