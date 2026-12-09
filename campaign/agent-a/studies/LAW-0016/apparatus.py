"""Independent four-level density-matrix detector. Imports no forecast or calibration code."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.linalg import solve
BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"design.json").read_text())


def acquire(c,rng):
    v=D['nominal']
    delta=c['detune']*v['delta']
    s=v['stop']*c.get('stop_factor',1)
    g=v['g']*c['g_factor']
    gamma=0 if c['gamma']=='off' else v[c['gamma']]
    energy=np.diag([v['carrier']+delta,v['carrier'],0.,0.]).astype(complex)
    energy[0,1]=energy[1,0]=g
    jumpA=np.zeros((4,4)); jumpA[2,0]=np.sqrt(v['ka'])
    jumpB=np.zeros((4,4)); jumpB[3,1]=np.sqrt(v['kb'])
    # Reversible phase kicks on A at rate gamma/2 realize the registered unread measurement channel.
    kick=np.sqrt(gamma/2)*np.diag([-1,1,1,1])
    def dissipator(rho,j):
        jj=j.conj().T@j
        return j@rho@j.conj().T-(jj@rho+rho@jj)/2
    def generator(rho):
        return -1j*(energy@rho-rho@energy)+sum(dissipator(rho,j) for j in (jumpA,jumpB,kick))
    basis=np.eye(16).reshape(16,4,4)
    L=np.stack([generator(x).ravel() for x in basis],axis=1)
    initial=np.diag([0,1,0,0])
    # s∫ exp(-s t) exp(Lt) dt, without reducing the coherence or fitting a hopping rate.
    time_integral=solve(s*np.eye(16)-L,initial.ravel()).reshape(4,4)
    at_gate=s*time_integral
    p=at_gate.diagonal().real
    if np.min(p)<-1e-12 or abs(p.sum()-1)>1e-12:
        raise ArithmeticError("invalid final energy populations")
    p=np.maximum(p,0)/sum(np.maximum(p,0))
    counts=rng.multinomial(D["issued_per_case"],p)
    plus=np.array([1.,1.,0.,0.])/np.sqrt(2)
    minus=np.array([1.,-1.,0.,0.])/np.sqrt(2)
    px=np.array([np.vdot(plus,at_gate@plus).real,np.vdot(minus,at_gate@minus).real,p[2:].sum()])
    px=np.maximum(px,0); px/=sum(px)
    tomo=rng.multinomial(D["tomography_per_case"],px)
    def flux(j):
        return float(np.trace(energy@dissipator(time_integral,j)).real)
    W=flux(kick); QA=-flux(jumpA); QB=-flux(jumpB)
    final=float(np.trace(energy@at_gate).real)
    return {"terminal_counts_A_B_escapeA_escapeB":counts.tolist(),"tomography_plus_minus_empty":tomo.tolist(),
            "nominal_terminal_probabilities":p.tolist(),"nominal_tomography_probabilities":px.tolist(),
            "integrated_energy_ledger":{"measurement_work_in":W,"reservoirA_energy_out":QA,
               "reservoirB_energy_out":QB,"stored_terminal_energy":final,"initial_energy":v["carrier"],
               "balance":final+QA+QB-v['carrier']-W},"missed":0}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    rng=np.random.Generator(np.random.PCG64(D["apparatus_seed"]))
    r={name:acquire(c,rng) for name,c in D["cases"].items()}
    a.out.write_text(json.dumps(r,indent=2,allow_nan=False)+"\n")
