"""Direct complex-matrix evolution and Born probabilities on path x spin x marker."""
import argparse
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.linalg import expm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from util import ROOT, rows, write

I=np.eye(2,dtype=complex)
S={"x":np.array([[0,1],[1,0]],complex),"y":np.array([[0,-1j],[1j,0]]),"z":np.diag([1.,-1.])}
P=(np.diag([1.,0.]),np.diag([0.,1.]))


def spin_word(spec,areas):
    unitary=I.copy()
    for p in spec.split():
        k=p.lstrip("-")
        angle=areas[k[0]]*(-1 if p.startswith("-") else 1)
        unitary=expm(-1j*angle*S[k[1]])@unitary
    return unitary


def tomography(u,rho):
    r=np.zeros((3,3))
    for j,axis in enumerate(S.values()):
        state=u@((I+axis)/2)@u.conj().T
        r[:,j]=[np.trace(s@state).real for s in S.values()]
    state=u@rho@u.conj().T
    return {**{f"R{i}{j}":r[i,j] for i,j in np.ndindex(3,3)},
            **dict(zip(("sx","sy","sz"),[np.trace(s@state).real for s in S.values()]))}


def main(out,ref):
    out.mkdir(parents=True,exist_ok=True)
    params={r["material"]:float(r["theta_fit"]) for r in rows(ROOT/"T28_calibration.csv")}
    forecasts={(r["case"],int(r["phase_index"])):r for r in rows(ref/"forecast.csv")}
    maps={(r["case"],r["arm"]):r for r in rows(ref/"forecast_maps.csv")}
    results=[]; measured_maps=[]; checks=[]; states=[]
    def test(label,value,op,threshold):
        ok=value<threshold if op=="<" else value>threshold
        checks.append({"test":label,"value":value,"relation":op,"threshold":threshold,"pass":int(ok)})
    obs={}; arm_maps={}
    for row in rows(ROOT/"cases.csv"):
        name=row["case"]
        spin=(I+sum(float(row["s"+k])*s for k,s in S.items()))/2
        u=[spin_word(row["arm_"+label],params) for label in ("A","B")]
        for label,arm_u in zip(("A","B"),u):
            arm_maps[name,label]=tomography(arm_u,spin)
            m=arm_maps[name,label]
            measured_maps.append(dict(case=name,arm=label,**m))
            test(name+"/"+label+"/tomography",max(abs(v-float(maps[name,label][k])) for k,v in m.items()),"<",1e-10)
        rho=np.kron(np.full((2,2),.5),np.kron(spin,P[0]))
        lam=float(row["marker_overlap"])
        mark=np.array([[lam,-np.sqrt(1-lam*lam)],[np.sqrt(1-lam*lam),lam]])
        c=np.kron(P[0],np.kron(u[0],I))+np.kron(P[1],np.kron(u[1],mark))
        final=c@rho@c.conj().T
        for i,j in np.ndindex(8,8):
            states.append(dict(case=name,i=i,j=j,real=final[i,j].real,imag=final[i,j].imag))
        test(name+"/positive_state",np.linalg.eigvalsh(final)[0],">",-1e-10)
        test(name+"/trace",abs(np.trace(final)-1),"<",1e-10)
        pplus=[];pminus=[]
        for k in range(8):
            e=np.exp(1j*np.pi*k/4)
            for sign,dst in ((1,pplus),(-1,pminus)):
                port=np.array([1,sign*e])/np.sqrt(2)
                proj=np.kron(np.outer(port,port.conj()),np.eye(4))
                dst.append(np.trace(proj@final).real)
        gamma=complex(pplus[0]-pplus[4],pplus[6]-pplus[2])
        obs[name]=(pplus,gamma)
        for k in range(8):
            f=forecasts[name,k]
            results.append(dict(case=name,phase_index=k,p_plus=pplus[k],p_minus=pminus[k],
                                gamma_real=gamma.real,gamma_imag=gamma.imag,visibility=abs(gamma),
                                canonical_plus=f["canonical_plus"]))
            test(name+f"/{k}/ports",max(abs(pplus[k]-float(f["p_plus"])),abs(pminus[k]-float(f["p_minus"]))),"<",1e-10)
            test(name+f"/{k}/normalization",abs(pplus[k]+pminus[k]-1),"<",1e-10)
        f=forecasts[name,0]
        test(name+"/coherence",abs(gamma-complex(float(f["gamma_real"]),float(f["gamma_imag"]))),"<",1e-10)
    def rotation_diff(a,b):
        return max(abs(arm_maps[a][f"R{i}{j}"]-arm_maps[b][f"R{i}{j}"]) for i,j in np.ndindex(3,3))
    for name in ("two_pi","commutator"):
        for label in "AB":
            test(name+"/"+label+"/same_as_empty",rotation_diff((name,label),("empty",label)),"<",1e-10)
    for name in ("order_pi","order_pi_mixed"):
        test(name+"/equal_arm_maps",rotation_diff((name,"A"),(name,"B")),"<",1e-10)
    for name in ("two_pi","commutator","order_pi","order_pi_mixed"):
        test(name+"/dark_plus",obs[name][0][0],"<",1e-10)
        test(name+"/canonical_rival_miss",abs(obs[name][0][0]-float(forecasts[name,0]["canonical_plus"])),">",.99)
    for name in ("empty","four_pi"):
        test(name+"/bright_plus",obs[name][0][0],">",1-1e-10)
    test("common_rotation_invariance",max(abs(x-y) for x,y in zip(obs["order_half"][0],obs["common"][0])),"<",1e-10)
    for name,value in [("order_half",.5+.5j),("order_half_mixed",.5-.05j),("order_half_unpolarized",.5+0j)]:
        test(name+"/spin_quadrature",abs(obs[name][1]-value),"<",1e-10)
    test("quarter_order_pi_over_two",abs(obs["order_half"][0][2]-.25),"<",1e-10)
    test("fully_marked_flat",max(abs(x-.5) for x in obs["marked"][0]),"<",1e-10)
    test("partial_mark_visibility",abs(abs(obs["partial_mark"][1])-.6),"<",1e-10)
    test("partial_mark_center",abs(obs["partial_mark"][0][0]-.2),"<",1e-10)
    # The protocol separately specifies an unpolarized empty control for the
    # same-input map ambiguity. The primary empty row in cases.csv uses +z.
    unpolarized_empty=np.kron(np.full((2,2),.5),np.kron(I/2,P[0]))
    bright_projector=np.kron(np.full((2,2),.5),np.eye(4))
    baseline=float(np.trace(bright_projector@unpolarized_empty).real)
    gap=abs(baseline-obs["commutator"][0][0])
    map_error=max(rotation_diff(("empty",arm),("commutator",arm)) for arm in "AB")
    witness=[dict(case=label,sx=0,sy=0,sz=0,marker_overlap=1,phase_index=0,
                  p_plus=prob,max_arm_map_discrepancy=map_error,pair_minimax_floor=gap/2)
             for label,prob in (("unpolarized_empty",baseline),("commutator",obs["commutator"][0][0]))]
    test("same_input_empty_bright",baseline,">",1-1e-10)
    test("same_input_pair_map_gap",map_error,"<",1e-10)
    test("same_input_pair_minimax",gap/2,">",.5-1e-10)
    write(out/"equal_map_witness.csv",witness)
    write(out/"observations.csv",results)
    write(out/"spin_tomography.csv",measured_maps)
    write(out/"joint_density.csv",states)
    write(out/"checks.csv",checks)
    plt.rcParams["svg.hashsalt"]="T40"
    fig,(ax,bx)=plt.subplots(1,2,figsize=(9,3.5),layout="constrained",sharey=True)
    phi=np.arange(9)/4
    for axis,group in [(ax,[("empty","Empty arms"),("commutator","π-axis commutator"),("marked","Orthogonal path mark")]),
                       (bx,[("order_half","Polarized spin"),("order_half_mixed","Partially polarized"),("order_half_unpolarized","Unpolarized")])]:
        for (case,title),col in zip(group,["#18747a","#bd603b","#665396"]):
            pr=obs[case][0];axis.plot(phi,pr+[pr[0]],marker="o",label=title,color=col)
        axis.set(xlabel="Analyzer phase / π",xticks=[0,.5,1,1.5,2],ylim=(-.05,1.05))
        axis.legend(fontsize=8)
    ax.set(title="Relative spinor sign",ylabel="Plus-port probability")
    bx.set(title="Quarter-turn order, x→y vs y→x")
    fig.savefig(out/"figure.svg",metadata={"Date":None});plt.close(fig)
    print(f"{sum(r['pass'] for r in checks)}/{len(checks)} checks passed")
    return all(r["pass"] for r in checks)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=type(ROOT),default=ROOT);p.add_argument("--reference",type=type(ROOT),default=ROOT)
    a=p.parse_args();raise SystemExit(0 if main(a.out,a.reference) else 1)
