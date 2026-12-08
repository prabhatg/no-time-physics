"""Direct position-domain four-component Ramsey-tag propagation and score."""
import argparse
from pathlib import Path
import os
import sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import expm
from inputs import ROOT,N,GAINS,X,Z,table,read,cases,launch,support,DOSES


def direct(spec,tag,dial,prepared):
    pos,orb,pol=prepared
    # Ordering +R,+L,-R,-L. No spin selection at reception.
    psi=np.kron(np.array([1.,1.])/np.sqrt(2),pol)[:,None]*orb
    generator=spec["theta"]*np.kron(np.eye(2),X)
    zero=expm(-1j*generator)
    local_mass=X if tag=="mass" else np.eye(2)
    active=expm(-1j*(generator+(GAINS[tag]*dial/2)*np.kron(Z,local_mass)))
    mask=support(spec,pos)
    for _ in range(N):
        if spec["region"]=="uniform":
            collision=active@psi
        else:
            collision=zero@psi
            if np.any(mask):
                collision[:,mask]=active@psi[:,mask]
        psi[0]=np.roll(collision[0],1); psi[1]=np.roll(collision[1],-1)
        psi[2]=np.roll(collision[2],1); psi[3]=np.roll(collision[3],-1)
    plus,minus=psi[:2],psi[2:]
    def prob(v): return np.vdot(v,v).real
    pplus,pminus=prob(plus),prob(minus)
    f=2*np.vdot(minus,plus)
    xp,xm=prob((plus+minus)/np.sqrt(2)),prob((plus-minus)/np.sqrt(2))
    yp,ym=prob((plus-1j*minus)/np.sqrt(2)),prob((plus+1j*minus)/np.sqrt(2))
    centers=[np.dot(pos,np.sum(abs(v)**2,axis=0))/p for v,p in ((plus,pplus),(minus,pminus))]
    return dict(F_re=f.real,F_im=f.imag,X=xp-xm,Y=yp-ym,visibility=abs(f),p_X_plus=xp,p_X_minus=xm,
                p_Y_plus=yp,p_Y_minus=ym,p_Z_plus=pplus,p_Z_minus=pminus,
                x_given_spin_plus=centers[0],x_given_spin_minus=centers[1],
                center_difference=centers[0]-centers[1])


def reference(spec,prepared):
    pos,orb,pol=prepared
    psi=pol[:,None]*orb
    start=np.dot(pos,np.sum(abs(psi)**2,axis=0))
    coin=expm(-1j*spec["theta"]*X)
    for _ in range(N):
        mid=coin@psi
        psi[0]=np.roll(mid[0],1);psi[1]=np.roll(mid[1],-1)
    final=np.dot(pos,np.sum(abs(psi)**2,axis=0))
    return (final-start)/N


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    inputs=read("predictions.csv")
    plans={row["case"]:row for row in cases()}
    result,checks,summary,comparisons=[],[],{},[]
    def check(case,tag,name,value,op,limit):
        rules={"<":np.less,">":np.greater,"<=":np.less_equal,">=":np.greater_equal}
        checks.append(dict(case=case,tag=tag,test=name,value=value,relation=op,limit=limit,
                           passed=int(rules[op](value,limit))))
    bench=read("tag_calibration.csv")
    for tag in GAINS:
        vals=[r for r in bench if r["tag"]==tag]
        check("calibration",tag,"held_out_rest",max(float(z["rest_prediction_error"]) for z in vals
              if float(z["dial"])!=.25),"<",1e-11)
        check("calibration",tag,"nonzero_response",float(vals[1]["Y"]),">",.01)
    for case,spec in plans.items():
        prep=launch(spec)
        v0=reference(spec,prep)
        if spec["region"]=="uniform" and case!="M2_narrow":
            check(case,"free","centroid_speed",abs(v0-spec["v"]),"<",.0015)
        for p in (row for row in inputs if row["case"]==case):
            tag=p["tag"]; g=float(p["dose"]); dial=float(p["dial"])
            obs=direct(spec,tag,dial,prep);rate=obs["Y"]/(g*N)
            f=complex(obs["F_re"],obs["F_im"]);fp=complex(float(p["F_re"]),float(p["F_im"]))
            err=abs(f-fp);v_err=abs(obs["visibility"]-float(p["visibility"]))
            actual_limits=(float(p["bound"])+1e-11 if spec["region"]!="uniform" else 1e-8)
            result.append(dict(case=case,material=spec["material"],region=spec["region"],sigma=spec["sigma"],
                               theta=spec["theta"],k=spec["k"],v_target=spec["v"],v_measured=v0,
                               tag=tag,g=g,dial=dial,N=N,**obs,Y_per_gN=rate,
                               predicted_F_re=fp.real,predicted_F_im=fp.imag,complex_error=err,
                               visibility_error=v_err,limit=actual_limits))
            testkey=f"{case}/g={g:g}"
            norm=max(abs(obs["p_X_plus"]+obs["p_X_minus"]-1),abs(obs["p_Y_plus"]+obs["p_Y_minus"]-1),
                     abs(obs["p_Z_plus"]+obs["p_Z_minus"]-1))
            readerr=max(abs(obs["X"]-f.real),abs(obs["Y"]+f.imag))
            check(testkey,tag,"unit_probability",norm,"<",1e-9)
            check(testkey,tag,"analyzer_vs_density",readerr,"<",1e-9)
            check(testkey,tag,"finite_fringe_error",err,"<",actual_limits)
            check(testkey,tag,"visibility_error",v_err,"<",actual_limits)
            if spec["region"]=="empty":
                check(testkey,tag,"empty_exact_fringe",abs(f-1),"<",1e-10)
            if g==DOSES[0]:
                summary[case,tag]=rate
                if spec["region"]=="uniform":
                    if tag=="visit": check(case,tag,"moving_visit",abs(rate-1),"<",.00005)
                    elif case!="M2_narrow":
                        check(case,tag,"moving_mass",abs(rate-float(p["plane_rate"])),"<",.002)
                    if abs(spec["v"])<1e-12: check(case,tag,"rest_agreement",abs(rate-1),"<",.0015)
                else:
                    check(case,tag,"untagged_weak_insertion",abs(rate-float(p["untagged_k1"])/N),"<",.0001)
            if g==DOSES[-1]: summary[case,tag,"strongvis"]=obs["visibility"]
        visit=summary[case,"visit"];mass=summary[case,"mass"]
        comparisons.append(dict(case=case,region=spec["region"],theta=spec["theta"],k=spec["k"],
                     v_predicted=spec["v"],v_measured=v0,visit_rate=visit,mass_rate=mass,
                     visit_minus_mass=visit-mass,mass_plane_formula=np.cos(spec["k"])*np.sqrt(1-spec["v"]**2),
                     lorentz_predicted=np.sqrt(1-spec["v"]**2),lorentz_measured=np.sqrt(1-v0**2),
                     carrier_R_G93=spec["carrier_R"]))
    for case in ("M2_s1_v8","M1_s8_v8","M2_s8_v8"):
        check(case,"pair","moving_split",summary[case,"visit"]-summary[case,"mass"],">",.35)
    check("M2_s1_v8","mass","finite_lattice_vs_Lorentz",abs(summary["M2_s1_v8","mass"]-.6),">",.015)
    for case in ("M1_s8_v8","M2_s8_v8"):
        check(case,"mass","fine_mass_vs_Lorentz",abs(summary[case,"mass"]-.6),"<",.002)
    minvis=min(summary[key,"mass","strongvis"] for key in ("M1_s1_v6","M2_s1_v6","M1_s1_v8","M2_s1_v8"))
    check("moving","mass","finite_visibility_loss",1-minvis,">",1e-5)
    for tag in GAINS:
        check("M2_patch",tag,"positive_exposure",summary["M2_patch",tag],">",.01)
    check("M2_patch","pair","local_signed_split",summary["M2_patch","visit"]-summary["M2_patch","mass"],">",.01)
    for file,rows in [("readings.csv",result),("comparison.csv",comparisons),("checks.csv",checks)]:
        table(out/file,rows)
    draw(out,comparisons,result)
    print(f"{sum(t['passed'] for t in checks)}/{len(checks)} checks passed.")
    for t in checks:
        if not t["passed"]: print("Frozen miss",t)


def draw(out,rows,data):
    import matplotlib
    matplotlib.use("Agg");matplotlib.rcParams.update({"svg.hashsalt":"T31_Ramsey","svg.fonttype":"none"})
    from matplotlib import pyplot as plt
    fig,(a,b)=plt.subplots(1,2,layout="constrained",figsize=(9.6,3.75))
    vv=np.linspace(0,.8,100)
    a.plot(vv,np.sqrt(1-vv*vv),color=".4",ls="--",label="Lorentz")
    a.axhline(1,color="#2d725b",ls=":",label="Uniform visit")
    for prefix,color in (("M1","#126479"),("M2","#a44830")):
        sel=[r for r in rows if r["case"].startswith(prefix+"_s1_")]
        a.plot([r["v_measured"] for r in sel],[r["mass_rate"] for r in sel],
               marker="o",c=color,label=f"Mass tag, θ={.1 if prefix=='M1' else .2:g}")
    a.set(xlabel="Centroid speed / blank speed",ylabel="Weak Ramsey reading per front",
          title="Same rest calibration, different moving readings")
    a.legend(frameon=False,fontsize=8)
    for c,tag,style in (("M2_s1_v8","mass","o-"),("M2_s1_v8","visit","s--"),("M2_patch","mass","^-"),("M2_patch","visit","D--")):
        subset=[r for r in data if r["case"]==c and r["tag"]==tag]
        b.plot([r["g"] for r in subset],[r["visibility"] for r in subset],style,
               label=("Uniform " if c=="M2_s1_v8" else "Patch ")+tag)
    b.set(xlabel="Calibrated dose g (rad/front)",ylabel="Full spin-fringe visibility",
          title="Finite-dose readout, θ=0.2 at v=0.8")
    b.legend(frameon=False,fontsize=8)
    fig.savefig(out/"T31_tags.svg",metadata={"Date":None});plt.close(fig)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--out",type=Path,required=True)
    run(ap.parse_args().out)
