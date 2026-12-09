"""Agent A's prediction using only Agent B's allowed prediction inputs.

Direct propagation in the six-dimensional probe/source spin space and pointer
space. B's hidden source, predictor, setting assignments and outcomes are absent.
"""
import hashlib
import json
from pathlib import Path
import numpy as np
from spin_apparatus import total_spin_sectors

HERE=Path(__file__).resolve().parent
P=HERE/"inputs"
D=json.loads((P/"derived-inputs.json").read_text())
R=json.loads((P/"raw-counts.json").read_text())
BOOT=np.load(P/"derived-draws.npz",allow_pickle=False)
NAMES=BOOT["names"].tolist()
idx={s:i for i,s in enumerate(NAMES)}
pts=np.array([D["point"][k] for k in NAMES])
samples=np.concatenate((pts[None,:],BOOT["draws"]),axis=0)
response=np.concatenate((np.array(D["response_matrix_recorded_by_latent"])[None,:,:],BOOT["response"]),axis=0)
n=len(samples)
labels=[f"H{i:02d}" for i in range(1,11)]
rng=np.random.default_rng(21873191)
# The public bare-source measurement reports only m != +1. A common
# fraction of this small leakage lies in m=0; the balance lies in m=-1.
fraction_zero=np.ones(n)  # independent preparation standard clarified by B after primary seal
depol=samples[:,idx["depol"]].clip(0,1)
sublevel_weights=np.array([1-depol,depol*fraction_zero,depol*(1-fraction_zero)])
upper,lower=total_spin_sectors()


def unit_disk(z):
    return z/np.maximum(1,abs(z))


def components(q,kappa,pulses):
    """Return per final recoil bin: arm intensities and <bypass|active>."""
    static=np.zeros((n,2))
    interference=np.zeros((n,2),dtype=complex)
    mask=np.array([False,True,True,False,True,True])
    for m0,sublevel_probability in enumerate(sublevel_weights):
        for spin,spin_probability in enumerate((1-q,q)):
            weight=sublevel_probability*spin_probability
            initial=spin*3+m0
            # Off-diagonal probe preparation coherences connect different
            # conserved total m blocks and cancel under these diagonal readouts.
            mid=pulses[0][:,:,initial]
            vec=np.zeros((n,6,2),dtype=complex)
            vec[:,:,0]=mid
            vec[:,mask,0]*=kappa[:,None]
            vec[:,mask,1]=mid[:,mask]*np.sqrt(np.maximum(0,1-abs(kappa)**2))[:,None]
            active=np.einsum("nij,njk->nik",pulses[1],vec)
            for recoil,group in enumerate(([0,3],[1,2,4,5])):
                bypass=float(initial in group)
                a=np.sum(abs(active[:,group,:])**2,axis=(1,2))
                static[:,recoil]+=weight*(a+bypass)
                if bypass:
                    interference[:,recoil]+=weight*active[:,initial,0]
    return static,interference


def port_cells(static,interference,monitor_factor,offset):
    cross=2*(np.exp(1j*offset)*monitor_factor[:,None]*interference).real
    return np.stack(((static+cross)/4,(static-cross)/4),axis=1)


preds=[]; issued_tables={}; diagnostics={}
for h in labels:
    z=samples[:,idx[h+":kappa_re"]]+1j*samples[:,idx[h+":kappa_im"]]
    k=unit_disk(z)
    physical=np.zeros((n,2,2,2)) # offset, port, recoil
    for axis in (0,1):
        s=f"s{axis}"
        pulses=[upper[None,:,:]+np.exp(1j*(np.pi+samples[:,idx[f"eps:c{j}{s}"]]))[:,None,None]*lower
                for j in (1,2)]
        qa=samples[:,idx["q_aligned:"+s]].clip(0,1)
        q=samples[:,idx["q_bisector:"+s]].clip(0,1)
        _,aligned_interference=components(qa,k,pulses)
        measured=samples[:,idx[f"{h}:C:{s}"]]+1j*samples[:,idx[f"{h}:S:{s}"]]
        coherence=unit_disk(measured/aligned_interference.sum(axis=1))
        static,interference=components(q,k,pulses)
        for oi,(name,offset) in enumerate((("holdout",0),("quadrature",np.pi/2))):
            weights=R["settings"][h][name+"_switch_counts"]
            physical[:,oi]+=weights[axis]/sum(weights)*port_cells(static,interference,coherence,offset)
    assert np.allclose(physical.sum(axis=(2,3)),1,atol=1e-12,rtol=0)
    assert physical.min()>-1e-12
    pred=np.stack((physical[:,0,1,:].sum(axis=1),physical[:,0,:,1].sum(axis=1),
                   physical[:,0,1,1],physical[:,1,1,:].sum(axis=1)),axis=1)
    preds.append(pred)
    latent=physical[:,0].transpose(0,2,1).reshape(n,4)
    measured=np.einsum("nij,nj->ni",response,latent)
    issued_tables[h]=measured[0].tolist()
    diagnostics[h]={"projected_kappa_point":bool(abs(z[0])>1)}
arr=np.stack(preds,axis=1)
obs=["dark","one_recoil","dark_and_one","dark_quadrature"]
settings={h:{**dict(zip(obs,arr[0,j].tolist())),"se":arr[1:,j].std(axis=0,ddof=1).tolist()} for j,h in enumerate(labels)}
reg=arr[1:,:,:2].reshape(n-1,-1)
quad=arr[1:,:,-1]
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in P.iterdir() if p.is_file()}
digest=hashlib.sha256((HERE/"forecast_holdout.py").read_bytes()).hexdigest()
result={"agent":"A","lane":"LAW-0001 (verification only), peer PROBE-0001","model":"A direct tensor coherent, clarified m0 supplemental",
        "rule_revision":f"LAW-0001 direct-spin projectors d891f1880978a7b3754b4ab86bd13356cf1a545b, public-input adapter SHA256 {digest}",
        "settings":settings,"issued_table":issued_tables,
        "covariance":{"order":[f"{h}:{o}" for h in labels for o in obs[:2]],"matrix":np.cov(reg,rowvar=False).tolist()},
        "covariance_quadrature":{"order":[h+":dark_quadrature" for h in labels],"matrix":np.cov(quad,rowvar=False).tolist()},
        "input_sha256":hashes,"public_input_commit":"c2dafb3d93adf0f1351f7548809ec8ff179043b3",
        "use":{"kappa_im":True,"monitor_S":True,"both_sector_phases_each_axis":True,
        "method":"Per switch reconstruct the shared arm coherence by dividing complex C+iS by the calculated monitor spin/marker overlap. Retain its visibility. Apply +pi/2 to the active arm for the quadrature. Weight the actual switch counts separately on both echo settings. Project noisy kappa and inferred optical coherence radially onto the physical unit disk only when outside. Propagate all 1000 published joint bootstrap draws; multiply each central latent vector by its calibrated 9x4 response for issued probabilities. Conditional forecast covariance excludes issued-count noise; B scoring adds its observed covariance. Supplemental calibration supplied in GitHub issue #1 comment 7560553520 after the primary seal: initial diagonal impurity entirely m=0. Conditional fraction is 1 in all draws. The primary A forecast remains frozen. No cross-issue extra shared noise assumed.",
        "scoring":"B registered 20-dimensional chi-square cutoff 37.56623478662507, ten-dimensional quadrature cutoff 23.209251158954356. One-standard-error combined marginal >0.003 makes result inconclusive. Preserve coincidence and nine issued cells. No held-out outcomes were fitted.","projection_diagnostic":diagnostics}}
(HERE/"forecast-draft.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
print("Prepared ten private forecasts, two covariance matrices, nine issued cells per setting.")
