"""Full tensor-product Hamiltonian, no use of the physical-sector reduction."""
import argparse
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.linalg import expm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from predict import ROOT, load, save


def full(case, rule, g, limit):
    product = np.kron
    b, mu = int(case["b"]), float(case["mu"])
    width = 2*limit+1
    size = 4*width
    ident = np.eye(size)
    annihilate = np.array([[0.,1.],[0.,0.]])
    a = product(product(annihilate,np.eye(2)),np.eye(width))
    r = product(product(np.eye(2),annihilate),np.eye(width))
    n_l, n_r = a.T@a, r.T@r
    electric = product(np.eye(4),np.diag(np.arange(-limit,limit+1)+.5))
    lower = product(np.eye(4),np.diag(np.ones(width-1),1))
    transfer = r.T@a@lower
    hop = transfer if rule=="dressed" else r.T@a
    h_e = electric@electric/2
    h_m = mu*n_r
    h_i = g*(hop+hop.T)
    h = h_e+h_m+h_i
    g_l = electric - (b+.5)*ident - (n_l-ident)
    g_r = (b+.5)*ident - electric - n_r
    gauss_fail = np.diag((np.diag(g_l)!=0)|(np.diag(g_r)!=0)).astype(float)
    phase = np.exp(1j*(.63*np.diag(g_l)-.41*np.diag(g_r)))
    psi0 = np.zeros(size,complex)
    left = case["start"]=="L"
    occupation = 2 if left else 1
    flux_label = b if left else b-1
    psi0[occupation*width+flux_label+limit]=1
    psi=expm(-1j*h*float(case["time"]))@psi0
    def mean(op):
        return np.vdot(psi,op@psi).real
    def initial(op):
        return np.vdot(psi0,op@psi0).real
    data=dict(case=case["case"],rule=rule,right=mean(n_r),flux=mean(electric),field=mean(h_e),
              matter=mean(h_m),interaction=mean(h_i),total=mean(h),gauss_L2=mean(g_l@g_l),
              gauss_R2=mean(g_r@g_r),leakage=mean(gauss_fail),dressed_Q=mean(1j*(transfer.T-transfer)))
    diagnostics=dict(norm=np.vdot(psi,psi).real,charge=mean(n_l+n_r),
                     net_charge=mean(n_l+n_r-ident),initial_field=initial(h_e),initial_matter=initial(h_m),
                     initial_interaction=initial(h_i),initial_total=initial(h),
                     delta_field=mean(h_e)-initial(h_e),delta_matter=mean(h_m)-initial(h_m),
                     delta_interaction=mean(h_i)-initial(h_i),delta_total=mean(h)-initial(h),
                     commutator_L=np.max(np.abs(g_l@h-h@g_l)),commutator_R=np.max(np.abs(g_r@h-h@g_r)),
                     gauge_difference=np.max(np.abs(phase[:,None]*h*phase.conj()[None,:]-h)),
                     probability_current=mean(1j*(h@n_r-n_r@h)),
                     bad_shift_monomials=int(np.count_nonzero((np.diag(g_l)[:,None]!=np.diag(g_l)[None,:]) & (hop!=0))) )
    return data,diagnostics


def main(out,ref):
    out.mkdir(parents=True,exist_ok=True)
    g=float(load(ref/"calibration.csv")[0]["g_over_J"])
    p_fit=float(load(ref/"calibration.csv")[0]["right_probability"])
    frozen={(k["case"],k["rule"]):k for k in load(ref/"forecast.csv")}
    obs,diag,checks=[],[],[]
    err=1e-10
    def check(test,value,op,threshold):
        ok = value<threshold if op=="<" else value>threshold
        checks.append({"test":test,"value":value,"relation":op,"threshold":threshold,"pass":int(ok)})
    for c in load(ROOT/"cases.csv"):
        for rule in ("dressed","bare"):
            tag=f"{c['case']}/{rule}"
            data,audit=full(c,rule,g,2)
            expanded,_=full(c,rule,g,3)
            obs.append(data)
            diag.append(dict(case=c["case"],rule=rule,**audit,larger_cutoff_right=expanded["right"]))
            row=frozen[c["case"],rule]
            for key in data.keys()-{"case","rule"}:
                check(tag+"/forecast_"+key,abs(float(row[key])-data[key]),"<",err)
            check(tag+"/normalization",abs(audit["norm"]-1),"<",err)
            check(tag+"/neutral_total_charge",abs(audit["net_charge"]),"<",err)
            check(tag+"/energy_drift",abs(audit["delta_total"]),"<",err)
            for key in ("commutator_L","commutator_R","gauge_difference","bad_shift_monomials"):
                if rule=="dressed": check(tag+"/"+key,abs(audit[key]),"<",err)
                else: check(tag+"/"+key,audit[key],">",.1)
            if rule=="dressed":
                check(tag+"/link_current",abs(audit["probability_current"]-g*data["dressed_Q"]),"<",err)
                if c["case"]=="cutoff":
                    check(tag+"/release_on_larger_cutoff",expanded["right"],">",.01)
                    check(tag+"/hard_wall",data["right"],"<",err)
                else:check(tag+"/cutoff_refinement",abs(data["right"]-expanded["right"]),"<",err)
            if c["case"]=="calibration":
                check(tag+"/common_calibration",abs(data["right"]-p_fit),"<",err)
    lookup={(r["case"],r["rule"]):r for r in obs}
    audit={(r["case"],r["rule"]):r for r in diag}
    for case,sign in [("transfer_down",-1),("transfer_up",1)]:
        check(case+"/right_arrival",lookup[case,"dressed"]["right"],">",.99)
        check(case+"/field_energy_delivery",abs(audit[case,"dressed"]["delta_field"]-sign),"<",err)
        check(case+"/matter_balance",abs(audit[case,"dressed"]["delta_matter"]+sign),"<",err)
    check("rival_leakage",lookup["transfer_down","bare"]["leakage"],">",.1)
    check("rival_occupation_split",abs(lookup["transfer_down","dressed"]["right"]-lookup["transfer_down","bare"]["right"]),">",.10)
    check("same_population_opposite_bias",abs(lookup["detuned_positive","dressed"]["right"]-lookup["detuned_negative","dressed"]["right"]),"<",err)
    check("opposite_field_energy",abs(audit["detuned_positive","dressed"]["delta_field"]+audit["detuned_negative","dressed"]["delta_field"]),"<",err)
    check("mixed_interaction_energy",abs(audit["mixed_ledger","dressed"]["delta_interaction"]),">",.01)
    check("reverse_arrival_left",1-lookup["return_transfer","dressed"]["right"],">",.99)
    save(out/"observations.csv",obs)
    save(out/"ledger.csv",diag)
    save(out/"checks.csv",sorted(checks,key=lambda x:x["test"]))
    plt.rcParams["svg.hashsalt"]="T34"
    f,(ax,bx)=plt.subplots(1,2,figsize=(9,3.6),layout="constrained")
    labels=["calibration","transfer_down","detuned_positive","cutoff"]
    names=["Calib.","Resonant","Detuned","Cutoff edge"]
    x=np.arange(len(labels))
    for i,(rule,color) in enumerate([("dressed","#166f73"),("bare","#c2683a")]):
        ax.bar(x+(i-.5)*.36,[lookup[k,rule]["right"] for k in labels],.36,label=rule,color=color)
    ax.set(xticks=x,xticklabels=names,ylabel="Right-site probability",ylim=(0,1.12),title="Common calibration and transfer")
    ax.legend(fontsize=8)
    clusters=["transfer_down","transfer_up","mixed_ledger"]
    for i,(key,label,col) in enumerate([("delta_field","Field","#166f73"),("delta_matter","Matter","#c2683a"),("delta_interaction","Interaction","#76639a")]):
        bx.bar(np.arange(3)+(i-1)*.24,[audit[k,"dressed"][key] for k in clusters],.24,color=col,label=label)
    bx.axhline(0,color="black",lw=.5);bx.set(xticks=range(3),xticklabels=["Down-field","Up-field","Mixed"],ylabel="Energy change (J)",title="Dressed energy ledger")
    bx.legend(fontsize=8)
    f.savefig(out/"figure.svg",metadata={"Date":None});plt.close(f)
    print(f"{sum(r['pass'] for r in checks)}/{len(checks)} checks passed")
    return all(x["pass"] for x in checks)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out", type=type(ROOT), default=ROOT)
    p.add_argument("--reference", type=type(ROOT), default=ROOT)
    args=p.parse_args()
    raise SystemExit(0 if main(args.out,args.reference) else 1)
