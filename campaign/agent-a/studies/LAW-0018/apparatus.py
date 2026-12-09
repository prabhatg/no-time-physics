"""LAW-0018 independent direct circuit with a shared, finite field register.

No predictor imports. One packed synthetic trajectory per issued trial, including
all observed missing records. Basis order: path, probe spin, spin-1 source,
Ramsey spin. Source occupations of the diagonal two-state field register are
enumerated exactly; within each field history the two clocks are propagated
jointly. The realized histories are latent simulation diagnostics.
"""
import argparse
import hashlib
import json
from itertools import product
from pathlib import Path

import numpy as np


def contact():
    """Diagonalize (s+J)^2. Change the sign in the total-spin-1/2 sector."""
    def xyz(raising, m):
        lowering=raising.conj().T
        return ((raising+lowering)/2,(raising-lowering)/(2j),np.diag(m))
    spin=xyz(np.diag([1.],1),[.5,-.5])
    source=xyz(np.diag(np.sqrt([2.,2.]),1),[1.,0.,-1.])
    f2=np.zeros((6,6),complex)
    for s,j in zip(spin,source):
        component=np.kron(s,np.eye(3))+np.kron(np.eye(2),j)
        f2+=component@component
    eig,vec=np.linalg.eigh(f2)
    lo=vec[:,np.isclose(eig,.75,atol=1e-13,rtol=0)]
    hi=vec[:,np.isclose(eig,3.75,atol=1e-13,rtol=0)]
    assert lo.shape[1]==2 and hi.shape[1]==4
    return hi@hi.conj().T-lo@lo.conj().T


def history_weights(p_plus, fresh):
    p=np.array([1-p_plus,p_plus])
    return np.outer(p,p) if fresh else np.diag(p)


def true_outcomes(settings,pulse_areas,field_signs,block,pulse):
    # Both interferometers start in their calibrated + basis of split arms.
    theta=settings["nominal_probe_angle"]
    spin=np.kron([np.cos(theta/2),np.sin(theta/2)],[1,0,0])
    psi=np.einsum("p,s,r->psr",np.ones(2)/np.sqrt(2),spin,np.ones(2)/np.sqrt(2)).astype(complex)
    psi[1]=pulse@psi[1]
    shifts=[settings["source_phase_if_minus_rad"],settings["source_phase_if_plus_rad"]]
    for area,sign in zip(pulse_areas,field_signs):
        x=area*shifts[sign]
        # Conditional hold acts only on the active arm's recoiled spin-1 states.
        # The Ramsey witness sees the identical physical field history on both arms.
        psi[1,[1,2,4,5],:]*=np.exp(1j*x)
        psi[:,:,1]*=np.exp(1j*settings["ramsey_susceptibility_ratio"]*x)
    psi[1]=pulse@psi[1]
    eselect,rselect=block.split("_")
    if eselect=="EQ": psi[1]*=1j
    phase=1j if rselect=="RY" else 1.
    ramsey_columns=np.array([[1.,1.],[-phase,phase]])/np.sqrt(2)  # minus, plus
    probs=np.zeros((2,2,2))
    for port,amp in enumerate(((psi[0]+psi[1])/np.sqrt(2),(psi[0]-psi[1])/np.sqrt(2))):
        # Contract each Ramsey bra, then square and sum unread spin components.
        detected=amp@ramsey_columns.conj()
        for recoil,indices in enumerate(([0,3],[1,4])):
            probs[port,recoil]=np.sum(abs(detected[indices,:])**2,axis=0)
        if np.sum(abs(detected[[2,5],:])**2)>1e-13:
            raise ValueError("source acquired two-step recoil outside the registered readout")
    if abs(probs.sum()-1)>1e-13: raise ValueError("joint-state normalization failed")
    return probs/probs.sum()


def record_kernel(settings):
    result=np.empty((8,27))
    for true in product(range(2),repeat=3):
        factors=[]
        for value,miss,flip in zip(true,settings["miss_probabilities"],settings["symmetric_flip_given_return"]):
            vec=np.full(3,(1-miss)*flip)
            vec[value]=(1-miss)*(1-flip);vec[2]=miss
            factors.append(vec)
        result[np.ravel_multi_index(true,(2,2,2))]=np.einsum("i,j,k->ijk",*factors).ravel()
    return result


def issue(settings,case,block,rng,pulse,kernel):
    p_plus=settings["source_plus_probability"] if case["prepare"]=="mixed" else 1.
    weights=history_weights(p_plus,case["swap"]).flatten()
    n=settings["issued_per_block"]
    first=(rng.random(n)<p_plus).astype(np.uint8)
    second=(rng.random(n)<p_plus).astype(np.uint8) if case["swap"] else first
    source=2*first+second
    true_prob=np.empty((4,8))
    for k in range(4):
        true_prob[k]=true_outcomes(settings,case["pulses"],divmod(k,2),block,pulse).flatten()
    latent=np.empty(n,np.uint8)
    for k in range(4):
        mask=source==k
        cdf=np.cumsum(true_prob[k]);cdf[-1]=1.
        latent[mask]=np.searchsorted(cdf,rng.random(mask.sum()),side="right")
    raw=np.zeros(n,np.uint8)
    for j,(miss,flip) in enumerate(zip(settings["miss_probabilities"],settings["symmetric_flip_given_return"])):
        bit=(latent>>(2-j))&1
        noisy=bit^(rng.random(n)<flip).astype(np.uint8)
        noisy[rng.random(n)<miss]=2
        raw=3*raw+noisy
    # A 16-bit word retains both the actual three-reader record and the synthetic
    # truth for every issued trial. Loss is ternary digit 2 for each detector.
    packed=raw.astype(np.uint16)+27*(latent.astype(np.uint16)+8*source.astype(np.uint16))
    hist=np.bincount(source.astype(int)*27+raw,minlength=108).reshape(4,27)
    expected_true=weights@true_prob
    energy_delta=second.astype(int)-first.astype(int)
    entry={"issued":n,"counts":hist.sum(axis=0).reshape(3,3,3).tolist(),
           "latent_probabilities":expected_true.reshape(2,2,2).tolist(),
           "issued_probabilities":(expected_true@kernel).reshape(3,3,3).tolist(),
           "pooled_by_field_history":hist.tolist(),
           "field_history_order":["--","-+","+−","++"],
           "signed_active_field_energy_change_counts_minus_zero_plus":np.bincount(energy_delta+1,minlength=3).tolist(),
           "signed_active_field_energy_change_units":settings["source_gap"],
           "signed_spare_energy_change_sum":float(-energy_delta.sum()*settings["source_gap"])}
    return packed,entry


def one_pulse_audit(settings,pulse):
    # Check matching of the *entire* two-clock table by summing the retained and
    # independently refreshed field histories on the one-pulse calibration.
    # Explicit histories can differ with no effect when second pulse has area 0.
    p=settings["source_plus_probability"]
    differences={}
    for block in settings["block_order"]:
        conditional=np.array([true_outcomes(settings,[1.,0.],divmod(i,2),block,pulse) for i in range(4)])
        kept=np.tensordot(history_weights(p,False).ravel(),conditional,axes=1)
        fresh=np.tensordot(history_weights(p,True).ravel(),conditional,axes=1)
        dif=float(np.max(abs(kept-fresh)))
        if dif>1e-13: raise ValueError("fresh-field one-pulse matching failed")
        differences[block]=dif
    return differences


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--settings",type=Path,required=True)
    parser.add_argument("--raw",type=Path,required=True)
    parser.add_argument("--ledger",type=Path,required=True)
    args=parser.parse_args()
    settings=json.loads(args.settings.read_text())
    pulse=contact()
    raw={"lane":settings["lane"],"seed":settings["apparatus_seed"],
         "recorded_axes":settings["recorded_axes"],"one_pulse_largest_cell_difference":one_pulse_audit(settings,pulse),
         "cases":{}}
    rng=np.random.Generator(np.random.PCG64(settings["apparatus_seed"]))
    kernel=record_kernel(settings)
    ledger={}
    for name,case in settings["cases"].items():
        blocks={}
        for block in settings["block_order"]:
            packed,blocks[block]=issue(settings,case,block,rng,pulse,kernel)
            ledger[name+"__"+block]=packed
        raw["cases"][name]={"blocks":blocks}
    np.savez_compressed(args.ledger,**ledger)
    raw["ledger_sha256"]=hashlib.sha256(args.ledger.read_bytes()).hexdigest()
    args.raw.write_text(json.dumps(raw,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
