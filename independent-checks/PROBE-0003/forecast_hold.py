"""Agent A open-calibration forecast for PROBE-0003, direct six-spin propagation."""
import hashlib
import json
from pathlib import Path
import numpy as np
from spin_apparatus import total_spin_sectors

HERE=Path(__file__).resolve().parent
P=HERE/"inputs"
cal=json.loads((P/"derived-inputs.json").read_text())
raw=json.loads((P/"raw-counts.json").read_text())
boot=np.load(P/"derived-draws.npz",allow_pickle=False)
labels=[f"H{i:02d}" for i in range(1,13)]
refs=[f"R{i}" for i in range(1,6)]
names=boot["names"].tolist()
assert names==cal["names"]
v=np.concatenate(([np.array([cal["point"][k] for k in names])],boot["draws"]),axis=0)
response=np.concatenate(([cal["response_matrix_recorded_by_latent"]],boot["response"]),axis=0)
N=len(v)
def col(name): return v[:,names.index(name)]
def hashfile(file): return hashlib.sha256(file.read_bytes()).hexdigest()

def ramsey_phasor(calibration):
    data=calibration["ramsey"]
    def difference(counts):
        bright,dark,_=counts
        return (bright-dark)/(bright+dark)
    return complex(difference(data["cos"]),difference(data["sin"]))

# Reconstruct the central signed Ramsey angles from the raw phase-meter counts.
# The joint draws include the shared denominator from the same R0 calibration.
ref0=ramsey_phasor(raw["controls"]["R0"])
for name in labels+refs:
    row=raw["settings"][name] if name.startswith("H") else raw["controls"][name]
    val=np.angle(ramsey_phasor(row)/ref0)
    assert abs(val-col(name+":ramsey_phase")[0])<1e-12

# Fit a signed through-origin frequency ratio using only the five public
# reference holds. The (+) and (-) frequency responses are never collapsed.
x=np.stack([col(h+":ramsey_phase") for h in refs])
y=np.stack([np.angle(col(h+":kappa_re")+1j*col(h+":kappa_im")) for h in refs])
rho=np.sum(x*y,axis=0)/np.sum(x*x,axis=0)
if not np.allclose(rho,col("rho"),atol=1e-12,rtol=0):
    raise ValueError("Failed to reproduce the declared rate-ratio calibration")
upper,lower=total_spin_sectors()
depth=np.tile([0,1,2],2) # n=J−m in probe-major lexicographic basis
impurity=np.clip(col("depol"),0,1)

def terms(q,phase_hold,pulses):
    """Per recoil bin: sum of two arm intensities and <bypass|active>."""
    static=np.zeros((N,2))
    cross=np.zeros((N,2),complex)
    hold=np.exp(1j*phase_hold[:,None]*depth[None,:])
    # Independent preparation, as established publicly for PROBE-0001:
    # source m=+1 or m=0 (incoherent mixture). Field phase acts on both arms.
    for initial_src,source_p in ((0,1-impurity),(1,impurity)):
        for spin,spin_p in enumerate((1-q,q)):
            w=spin_p*source_p
            start=3*spin+initial_src
            active=np.einsum("nij,nj->ni",pulses[1],hold*pulses[0][:,:,start])
            bypass=hold[:,start]
            for b,inds in enumerate(([0,3],[1,2,4,5])):
                static[:,b]+=w*(np.sum(abs(active[:,inds])**2,axis=1)+(start in inds))
                if start in inds:
                    cross[:,b]+=w*np.conjugate(bypass)*active[:,start]
    return static,cross

def response_table(static,cross,visibility,offset):
    fringe=2*np.real(np.exp(1j*offset)*visibility[:,None]*cross)
    return np.stack(((static+fringe)/4,(static-fringe)/4),axis=1)

def main():
    pairs={};electrical={};quad_electrical={};forecast=[]
    for label in labels:
        phase=rho*col(label+":ramsey_phase")
        # exp(i n phase) in terms() implements repeated phase acquisition for
        # a two-quantum source departure, relative to its bypass phase.
        tables=np.zeros((N,2,2,2))
        for axis in (0,1):
            s=f"s{axis}"
            pulse=[upper[None,:,:]+np.exp(1j*(np.pi+col(f"eps:c{j}{s}")))[:,None,None]*lower[None,:,:]
                   for j in (1,2)]
            _,cm=terms(np.clip(col("q_aligned:"+s),0,1),phase,pulse)
            reco=col(f"{label}:C:{s}")+1j*col(f"{label}:S:{s}")
            factor=reco/cm.sum(axis=1)
            factor=factor/np.maximum(1,abs(factor))
            static,cross=terms(np.clip(col("q_bisector:"+s),0,1),phase,pulse)
            for i,(acq,offset) in enumerate((("holdout",0),("quadrature",np.pi/2))):
                count=raw["settings"][label][acq+"_switch_counts"]
                tables[:,i]+=count[axis]/sum(count)*response_table(static,cross,factor,offset)
        assert tables.min()>=-1e-12 and np.allclose(tables.sum(axis=(2,3)),1,atol=1e-12,rtol=0)
        results=np.stack((tables[:,0,1,:].sum(axis=1),tables[:,0,:,1].sum(axis=1),
                          tables[:,0,1,1],tables[:,1,1,:].sum(axis=1)),axis=1)
        forecast.append(results)
        for i,store in enumerate((electrical,quad_electrical)):
            latent=tables[0,i].T.ravel()
            store[label]=(response[0]@latent).tolist()
    matrix=np.stack(forecast,axis=1)
    outputs=["dark","one_recoil","dark_and_one","dark_quadrature"]
    for j,l in enumerate(labels):
        pairs[l]={**dict(zip(outputs,matrix[0,j].tolist())),
                  "se":matrix[1:,j].std(axis=0,ddof=1).tolist()}
    doc={"agent":"A","model":"A signed hold tensor","lane":"Agent B PROBE-0003; Agent A independent blind forecast",
         "rule_revision":"Agent A direct SU(2) tensor, PROBE-0001 adapter family. Forecast implementation SHA256 "+hashfile(Path(__file__)),
         "settings":pairs,"issued_table":electrical,"issued_table_quadrature":quad_electrical,
         "covariance":{"order":[l+":"+k for l in labels for k in outputs[:2]],
                       "matrix":np.cov(matrix[1:,:,:2].reshape(N-1,-1),rowvar=False).tolist()},
         "covariance_quadrature":{"order":[l+":dark_quadrature" for l in labels],
                                  "matrix":np.cov(matrix[1:,:,3],rowvar=False).tolist()},
         "calibration":{"source":"d9232cc8a486075a294d4cf116a482024b712cc1","input_sha256":{f.name:hashfile(f) for f in sorted(P.iterdir()) if f.is_file()},
                        "registered_design":"1f49607081be372ac39d238794f3ac479fb681c4","signed":True,
                        "rate_ratio":float(rho[0]),"rate_ratio_se":float(rho[1:].std(ddof=1)),
                        "selection":"Ratio fitted through the origin on public R1–R5, signed arbiter arg of Ramsey complex reading relative to R0; R0 supplies the phase zero. No use of public reference echo outcomes or hidden-hold outcomes. No case excluded. Signed Ramsey phase in (-pi,pi], no additional unknown winding presumed. Bounded shot-to-shot phase variations neglected per frozen protocol.",
                        "model":"Both arms experience the reciprocal hold exp(i n rho phi_R) at depth n=J−m, with two relative-sector contacts on active arm. The aligned monitor removes upper-sector/recombination offset and jitter. Project a noisy inferred optical factor radially only when outside the unit disk. Source is diagonal m=+1 or calibrated m=0 impurity. Port conventions and independently commissioned full 9x4 detector response match PROBE-0001. Process actual source-switch counts on each acquisition independently.",
                        "units":"Relative phases in radians; probabilities per issued preparation, including nine recorded cells and all misses. State-dependent missed returns retained. No duration supplied; common field and gate, linear precession and SU(2) supplied.",
                        "uncertainty":"1000 supplied joint bootstrap tuples. Shared reference zero/ratio, contact phase, monitor and reader effects retained. Forecast-side SE excludes acquisition counts; use B's registered observed-plus-forecast covariances for scoring. 24D echo limit 42.9798 and 12D quadrature limit 26.2170. Combined marginal SE >0.003 is inconclusive. Keep both tests and all failures. Source preparation and negligible fixed phase jitter are supplied restrictions."}}
    return doc,matrix

if __name__=="__main__":
    doc,_=main()
    (HERE/"forecast-private.json").write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n")
