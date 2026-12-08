"""Score local event receipts and a source/field/support ledger against frozen forecasts."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from apparatus import equilibrium,delays,beacon,echoes,COUPLING,MICRO
from common import HERE,N,K,M,RULES,periods,rows,write


def main(out,ref):
    out.mkdir(exist_ok=True,parents=True)
    expected={(r["case"],r["model"]):r for r in rows(ref/"predictions.csv")}
    clockstd=periods()
    medium=equilibrium(6,1)
    measurements,ledger,cells,nonces,checkrows,rivals=[],[],[],[],[],[]
    def check(name,v,op,t):
        ok=v==t if op=="eq" else v>t
        checkrows.append(dict(test=name,value=v,relation=op,limit=t,passed=int(ok)))
    calibration=rows(ref/"calibration.csv")[0]
    for rule in RULES:
        result=beacon(6,"A",*delays(medium,rule))
        check("one_clock_fit/"+rule,result["delta_source_ticks"],"eq",int(calibration["last"])-int(calibration["first"]))
    measured={}
    for c in rows(HERE/"cases.csv"):
        name=c["case"];source,charge,x=map(int,(c["s"],c["q"],c["x"]))
        p=equilibrium(source,charge)
        energy=sum((b-a)**2/2 for a,b in zip(p,p[1:]))
        left,right=p[1]-p[0],p[N-1]-p[N]
        max_amp=max(abs(COUPLING*z) for z in p)
        ledger.append(dict(case=name,source_site=source,scalar_charge=charge,source_potential=p[source],
                   outward_flux_left=left,outward_flux_right=right,left_support_charge=-left,right_support_charge=-right,
                   field_energy=energy,quasistatic_cartridge_work=charge*p[source]/2,max_absolute_delay_perturbation=max_amp))
        check(name+"/boundary_flux",left+right,"eq",charge)
        check(name+"/energy_work",energy,"eq",charge*p[source]/2)
        check(name+"/ground",max(abs(p[0]),abs(p[N])),"eq",0)
        for i in range(1,N):
            check(name+f"/field_balance_{i}",2*p[i]-p[i-1]-p[i+1],"eq",charge if i==source else 0)
        for rule in RULES:
            d,ray=delays(medium if rule=="fixed_medium" else p,rule)
            for i in range(N+1):
                cells.append(dict(case=name,model=rule,site=i,actual_field=p[i],delay_profile_field=medium[i] if rule=="fixed_medium" else p[i],
                    clock_step_micro=d[i],ray_halftile_micro=ray[i],lapse=F(MICRO,d[i])))
            check(name+"/"+rule+"/positive_period",min(d),"gt",0)
            b=beacon(x,"B",d,ray)
            e=echoes(x,d,ray)
            nonces.extend(dict(case=name,model=rule,**h) for h in e)
            et=e[-1]["returned_A_stamp"]-e[0]["emitted_A_stamp"]
            ct=b["delta_source_ticks"]
            ratio=F(K*clockstd["B"],clockstd["A"]*ct)
            base=F(24*x,clockstd["A"])
            one=F(et,M)
            obs=dict(clock_B_delta_ticks=ct,relative_B_rate=ratio,signed_rate_shift=ratio-1,
                     radar_train_ticks=et,per_echo_ticks=one,per_echo_excess=one-base)
            measured[name,rule]=obs
            measurements.append(dict(case=name,model=rule,x=x,charge=charge,source=source,**obs,
                first_beacon_stamp=b["first_source_stamp"],last_beacon_stamp=b["last_source_stamp"],
                emitted_beacons=2,beacon_ring_stage_events=b["ring_stage_events"],
                radar_pairs=len(e),completed_rail_edges=2*x*len(e),immediate_reflector=True))
            for key,v in obs.items():check(name+"/"+rule+"/"+key,v,"eq",F(expected[name,rule][key]))
            check(name+"/"+rule+"/unique_receipts",len({h["nonce"] for h in e}),"eq",M)
            check(name+"/"+rule+"/return_causal",int(all(h['emission_micro']<h['reflection_micro']<h['reunion_micro'] for h in e)),"eq",1)
    for c in rows(HERE/"cases.csv"):
        k=c["case"]; real=measured[k,"common"]
        for r in ("material_only","fixed_medium"):
            pred=expected[k,r]
            rivals.append(dict(case=k,rival=r,
                B_stamp_forecast_error=F(pred["clock_B_delta_ticks"])-real["clock_B_delta_ticks"],
                radar_train_forecast_error=F(pred["radar_train_ticks"])-real["radar_train_ticks"],
                per_echo_forecast_error=F(pred["per_echo_ticks"])-real["per_echo_ticks"]))
        check(k+"/two_material_hypotheses_agree",measured[k,"material_only"]["clock_B_delta_ticks"],"eq",real["clock_B_delta_ticks"])
        if c["s"]=="6" and c["q"]=="1":
            for field in ("clock_B_delta_ticks","radar_train_ticks"):
                check(k+"/passive_profile_identical/"+field,measured[k,"fixed_medium"][field],"eq",real[field])
    get=lambda k,f:measured[k,"common"][f]
    check("holdout_substantive_radar_gap",max(abs(r["per_echo_forecast_error"]) for r in rivals if r["rival"]=="material_only"),"gt",F(1,2))
    for f in ("per_echo_excess","clock_B_delta_ticks"):
        baseline=get("removed",f)
        check("opposite/"+f,get("reversed",f)-baseline,"eq",-(get("farther",f)-baseline))
        check("doubling/"+f,get("stronger",f)-baseline,"eq",2*(get("farther",f)-baseline))
    check("positive_charge_rest_slowing",-get("farther","signed_rate_shift"),"gt",0)
    check("removal_rest",get("removed","relative_B_rate"),"eq",1)
    check("removal_radar",get("removed","per_echo_excess"),"eq",0)
    check("same_local_field_rest",get("left","relative_B_rate"),"eq",get("right","relative_B_rate"))
    check("different_path_excess",get("right","per_echo_excess")-get("left","per_echo_excess"),"gt",0)
    check("boundary_rest",get("boundary","relative_B_rate"),"eq",1)
    check("boundary_radar",get("boundary","per_echo_excess"),"gt",0)
    for f in ("per_echo_ticks","clock_B_delta_ticks"):
        check("fixed_medium_removal_discriminator/"+f,abs(measured["removed","fixed_medium"][f]-get("removed",f)),"gt",0)
    for f,data in (("local_receipts",measurements),("source_ledger",ledger),("field_sites",cells),
                   ("nonce_ledger",nonces),("rival_residuals",rivals),("checks",checkrows)):
        write(out,f+".csv",data)
    plt.rcParams["svg.hashsalt"]="G95"
    fig,(ax,bx)=plt.subplots(1,2,figsize=(9,3.3),layout="constrained")
    xaxis=list(range(N+1))
    for s,q,color in ((6,1,"#006d77"),(6,2,"#b86231"),(3,1,"#785789")):
        ph=equilibrium(s,q)
        ax.plot(xaxis,list(map(float,ph)),marker=".",label=f"site {s}, q={q}",color=color)
    ax.set(title="Supported scalar source",xlabel="Site (reference tiles)",ylabel="Scalar potential (model units)");ax.legend(fontsize=8)
    labels=("left","right","farther","boundary")
    bx.bar(range(len(labels)),[float(get(k,"per_echo_excess")) for k in labels],color="#006d77",label="Common response")
    bx.axhline(0,color="#b86231",ls="--",label="Material clocks only")
    bx.set(xticks=range(len(labels)),xticklabels=["3","9","8","12"],xlabel="Reflector site, source at 6 and q=+1",
           ylabel="Excess A ticks per echo",title="Two-way radar shifts")
    bx.legend(fontsize=8)
    fig.savefig(out/"G95.svg",metadata={"Date":None});plt.close(fig)
    print(sum(r["passed"] for r in checkrows),"/",len(checkrows),"exact checks passed")
    if any(not r["passed"] for r in checkrows):print([r for r in checkrows if not r["passed"]])


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=HERE);ap.add_argument("--reference",type=Path,default=HERE)
    args=ap.parse_args();main(args.out,args.reference)
