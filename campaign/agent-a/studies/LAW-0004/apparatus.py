"""Joint tensor apparatus and finite electronics. Reads only the frozen apparatus inputs."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm

HERE=Path(__file__).resolve().parent
D=json.loads((HERE/"design.json").read_text())


def angular(spin):
    mvalues=np.arange(spin,-spin-1,-1)
    raising=np.diag(np.sqrt(spin*(spin+1)-mvalues[1:]*(mvalues[1:]+1)),1)
    lowering=raising.T
    return (raising+lowering)/2,(raising-lowering)/(2j),np.diag(mvalues)


def near_zero(x):
    return float(np.max(np.abs(x)))


def case_readout(case,rng):
    j=angular(1)
    s=angular(0.5)
    total=[np.kron(a,np.eye(3))+np.kron(np.eye(2),b) for a,b in zip(s,j)]
    c2=sum(a@a for a in total)
    eigen,vectors=np.linalg.eigh(c2)
    contact=vectors@np.diag(np.where(eigen>2,1.,-1.))@vectors.conj().T
    theta=D["probe_tilt_rad"]
    state=np.zeros((2,2,3,2),dtype=np.complex128)
    state[:,:,0,0]=np.array([np.cos(theta/2),np.sin(theta/2)])/np.sqrt(2)
    state[1]=(contact@state[1].reshape(6,2)).reshape(2,3,2)
    kap=case["kappa"]
    scale=np.sqrt(1-kap*kap)
    pointer=np.array([[kap,-scale],[scale,kap]])
    state[1,:,1:,:]=state[1,:,1:,:]@pointer.T
    state[1]=(contact@state[1].reshape(6,2)).reshape(2,3,2)
    combine=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    state=(combine@state.reshape(2,-1)).reshape(state.shape)
    # The terminal z-pulse occurs after the contacts and commutes with both B218 marks.
    state*=np.exp(-1j*case["zphase"]*np.array([1,0,-1]))[None,None,:,None]
    old_table=(abs(state)**2).sum(axis=(1,3))[:,:2]
    source_amplitudes=state.transpose(2,0,1,3).reshape(3,-1)
    source=source_amplitudes@source_amplitudes.conj().T
    if case["source_dephase"]:
        source=np.diag(np.diag(source))
    # Finite resonant load: source J+ lowers the ladder while J- raises it.
    levels=D["battery_levels"]
    up=np.diag(np.ones(levels-1),-1)
    jplus,jminus=j[0]+1j*j[1],j[0]-1j*j[1]
    generator=(np.kron(jplus,up.T)-np.kron(jminus,up))/(2j)
    joint=expm(-1j*case["beta"]*generator)
    energy=np.kron(j[2],np.eye(levels))+np.kron(np.eye(3),np.diag(np.arange(levels)))
    b=np.zeros(levels)
    b[D["initial_levels"]]=1/np.sqrt(len(D["initial_levels"]))
    load=np.outer(b,b)
    if not case["battery_coherent"]:
        load=np.diag(np.diag(load))
    final=joint@np.kron(source,load)@joint.conj().T
    ps=np.trace(final.reshape(3,levels,3,levels),axis1=1,axis2=3).diagonal().real
    pk=np.trace(final.reshape(3,levels,3,levels),axis1=0,axis2=2).diagonal().real.copy()
    if np.min(pk)<-1e-12:
        raise RuntimeError("invalid load probabilities")
    pk=np.maximum(pk,0)
    pk/=sum(pk)
    outcome=[]
    for k,pkv in enumerate(pk):
        gate=D["gate_t0"]+D["gate_per_level"]*(k-D["gate_level_origin"])
        if pkv<=1e-20:
            outcome.append([0.,0.,0.,0.])
            continue
        # The quantum phase clock and irreversible survival clock are distinct copies
        # started at a common trigger and stopped by the same marked energy latch.
        rotor=expm(-0.5j*D["omega_rad_per_time_unit"]*gate*np.array([[1.,0],[0,-1.]]))
        clock_spin=rotor@np.array([1.,1.])/np.sqrt(2)
        bright=abs(np.array([1.,-1j])@clock_spin/np.sqrt(2))**2
        transition=np.array([[-D["decay_rate_per_time_unit"],0],
                             [D["decay_rate_per_time_unit"],0]])
        survive=(expm(transition*gate)@np.array([1.,0.]))[0]
        outcome.append([pkv*(1-bright)*(1-survive),pkv*(1-bright)*survive,
                        pkv*bright*(1-survive),pkv*bright*survive])
    outcome=np.asarray(outcome)
    if not np.isclose(outcome.sum(),1):
        raise RuntimeError("incomplete issued table")
    n=D["issues_per_case"]
    counts=rng.multinomial(n,outcome.ravel()).reshape(outcome.shape)
    initial_counts=rng.multinomial(n, b*b)
    prior=rng.multinomial(n,(old_table/old_table.sum()).ravel()).reshape(2,2)
    indices=np.arange(levels)
    z=np.diag(j[2])
    return {"expected_old_port_recoil":old_table.tolist(),
            "old_port_recoil_audit_counts":prior.tolist(),
            "terminal_energy_and_clock_counts":counts.tolist(),
            "initial_ladder_survey_counts":initial_counts.tolist(),
            "initial_source_matrix_real":source.real.tolist(),
            "initial_source_matrix_imag":source.imag.tolist(),
            "terminal_battery_probs":pk.tolist(),"terminal_source_populations":ps.tolist(),
            "expected":{"port_dark":float(sum(old_table[1])),"source_one":float(sum(old_table[:,1])),
                        "both":float(old_table[1,1]),"signed_work_into_battery":float(np.dot(indices,pk-b*b)),
                        "ramsey_bright":float(outcome[:,2:].sum()),"survival":float(outcome[:,1::2].sum()),
                        "both_clock_records":float(outcome[:,3].sum())},
            "energy_commutator_max":near_zero(joint@energy-energy@joint),
            "mean_energy_balance_error":float(np.dot(indices,pk-b*b) + np.dot(z,ps-np.diag(source).real)),
            "unitarity_error":near_zero(joint.conj().T@joint-np.eye(3*levels))}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    rng=np.random.Generator(np.random.PCG64(D["seed"]))
    readouts={name:case_readout(c,rng) for name,c in D["cases"].items()}
    a.out.write_text(json.dumps(readouts,indent=2,allow_nan=False)+"\n")
