import csv,json,sys,math
from pathlib import Path
from collections import Counter
from xml.sax.saxutils import escape
from collision import trajectory,comb_records,count_bounds
from probes import quantities
cfg=json.loads(Path("study.json").read_text())
def write(name,rows):
    with open(name,"w",newline="") as f:
        fields=list(dict.fromkeys(k for row in rows for k in row))
        wr=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");wr.writeheader()
        for r in rows:wr.writerow({k:format(float(v),".14g") if isinstance(v,float) else v for k,v in r.items()})
def read(name):
    with open(name) as f:return list(csv.DictReader(f))
def run(mode):
    if cfg["batch"]>=128 and mode=="forecast":
        Path("clock-record.md").write_text(
            "# Frozen clock readout from a local counter and actuator record\n\n"
            "B123 established a 0.000989345 proper-time-unit maximum comb discrepancy on its own returned trials. "
            "On these new held-out paths the candidate receives two actual 17-bit counter readings for each inertial leg, "
            "plus the finite actuator's momentum transfer in the incident traveler frame. Free phase advances "
            "by 0.74/1024 times the square root of the two integer counts, in radians. The rotation forecast uses "
            "no numerical worldline proper duration for that advance. The source of the two light trains, their common pitch, "
            "light-cone geometry, per-impact leg delimiters, pulse frequency, terminal read, and any specified local feedback latency are inputs. "
            "The independent evaluator drives its spin-one-half material Hamiltonian with exact Lorentz proper intervals; paths.csv retains "
            "both directional counts per leg and these evaluator times. Uncontrolled, corrected, and alternate-material readouts share this propulsion fixture. "
            "Mechanical and radar endpoints independently retain their specified dynamics.\n\n"
            "For observed integer front increments a,b at pitch p, the unknown null-coordinate increments in pitch units "
            "lie between max(0,a−1),a+1 and max(0,b−1),b+1. The proper interval per inertial leg lies between "
            "p sqrt(max(0,a−1) max(0,b−1)) and p sqrt((a+1)(b+1)); this bound does not need the hidden fractional "
            "phases. A fixed-axis rotation error is at most its angle error in Euclidean Bloch norm on a normalized state. "
            "The triangle inequality and isometry of every later rotation therefore bound any component error from sampling "
            "by 0.74 times the sum over legs of the larger deviation of either endpoint from p sqrt(ab). A contrast of two "
            "orientations uses twice this bound. The bound only covers a clock with its correct local material kick law. "
            "Each returned trial archives both total duration endpoints and the computed Bloch sampling bound.\n")
    preds={r["case"]:r for r in read("forecast.csv")} if mode=="score" else {}
    rows=[];study=cfg["id"];stage=cfg["batch"]
    for idx,c in enumerate(cfg["cases"]):
        tr=trajectory(c,mode)
        rec=dict(case=idx,status=tr["status"],widthmass=c[0],actuator_mass1=c[1],actuator_mass2=c[2],
                 y_in=c[3],actuator1_y=c[4],actuator2_y=c[5],D=c[6],dwell2=c[7],v2=tr["v2"],x2=tr["x2"])
        if str(idx) in cfg["cross_inputs"]:
            src=cfg["cross_inputs"][str(idx)]
            rec["source_drive"]=src["charge_drive"]
            rec["source_kappa"]=src["kappa"]
            rec["source_momentum_B119"]=src["charge_drive"]*src["kappa"]
            assert abs(c[1]*math.sinh(c[4])*src["c_conversion"]-rec["source_momentum_B119"])<1e-12
        if mode=="score":
            assert preds[str(idx)]["status"]==rec["status"]
            for k in ("incident1","outgoing1","outgoing2","target1_out","target2_out","drift1","drift2"):
                rec[k]=tr[k]
            rec["home_radar_emission"]=tr["drift1"]+tr["drift2"]-tr["x2"]
            rec["home_radar_reception"]=tr["drift1"]+tr["drift2"]+tr["x2"]
        if tr["status"]=="returned":
            vals=quantities(tr,c,mode,stage)
            if mode=="forecast":
                rec.update(candidate=vals[cfg["estimate"]],alternative=vals[cfg["rival"]],clock_interval_used=vals["pulse_interval_used"],generator_interval=vals["tau"])
            else:
                if stage>=128:
                    lo,hi,dev=count_bounds(tr["legs"],1/1024)
                    assert lo-1e-13<=vals["tau"]<=hi+1e-13
                    rec.update(count_duration_lower=lo,count_duration_upper=hi,bloch_sampling_bound=.74*dev)
                for n,(nu,nv) in enumerate(comb_records(tr["legs"],1/1024)):
                    rec[f"leg{n}_front_minus"]=nu;rec[f"leg{n}_front_plus"]=nv
                for n,(dt,y) in enumerate(tr["legs"]):
                    rec.update({f"leg{n}_lab_duration":dt,f"leg{n}_rapidity":y,f"leg{n}_proper":tr["tau"][n]})
                for n,e in enumerate(tr["ledger"]):rec[f"energy_transfer_{n}"]=e
                for n,J in enumerate(tr["j"]):rec[f"traveler_J{n}"]=J
                for n,J in enumerate(tr["rest_impulse_from_actuator"]):rec[f"actuator_J{n}"]=J
                exp=float(preds[str(idx)]["candidate"]);alt=float(preds[str(idx)]["alternative"]);obs=vals[cfg["observable"]]
                rec.update(candidate=exp,alternative=alt,observed=obs,err=exp-obs,rival_err=alt-obs,
                           proper_interval=vals["tau"],forecast_clock_interval=float(preds[str(idx)]["clock_interval_used"]),elapsed_home=vals["home"],energy_residual=vals["balanced_E"])
                for k in cfg["controls"]:rec[k]=vals[k]
        rows.append(rec)
    if mode=="forecast":
        write("forecast.csv",rows);return
    write("paths.csv",rows);returned=[r for r in rows if r["status"]=="returned"]
    win=lambda k:sum(abs(r[k])<=.01+1e-12 for r in returned)
    nt=len(rows);nr=len(returned);assert nr>0 and all(r["energy_residual"]<=1e-9 for r in returned)
    control={}
    if stage==133:
        control.update(area_closure=max(max(abs(r["zy_area"]-1),abs(r["yz_area"]-1)) for r in returned),
                       zero_spin=max(r["zero_spin_split"] for r in returned))
    if stage>=128:
        control.update(max_bloch_sampling_bound=max(r["bloch_sampling_bound"] for r in returned),
                       max_count_clock_deviation=max(abs(r["proper_interval"]-r["forecast_clock_interval"]) for r in returned))
    if stage==128:
        control.update(max_instant=max(r["instant_error"] for r in returned),
                       max_lag=max(r["lag_error"] for r in returned),
                       other_material_max=max(r["other_instant_error"] for r in returned),
                       halving_worsens=sum(r["short_error"]>r["lag_error"]+1e-10 for r in returned))
    result=dict(issued=nt,returned=nr,missed=sum(r["status"]=="no_reunion" for r in rows),
                late=sum(r["status"]=="late_reunion" for r in rows),exhausted=0,
                candidate_given_return=win("err")/nr,candidate_per_issued=win("err")/nt,
                rival_given_return=win("rival_err")/nr,rival_per_issued=win("rival_err")/nt,
                min_reading=min(r["observed"] for r in returned),max_reading=max(r["observed"] for r in returned),
                mean_given_return=sum(r["observed"] for r in returned)/nr,signal_per_issued=sum(r["observed"] for r in returned)/nt,
                worst_candidate=max(abs(r["err"]) for r in returned),worst_rival=max(abs(r["rival_err"]) for r in returned),
                **control)
    write("scores.csv",[result])
    x=cfg["units"];lim=max(.01,max(abs(r[k]) for r in returned for k in ("rival_err","err")))
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 345"><rect width="780" height="345" fill="white"/><g font-family="sans-serif" fill="#213243">',
         f'<text x="24" y="31">{escape(study+" · "+cfg["title"])}</text>',
         f'<text x="25" y="60">Signed prediction error ({escape(x)}), limits ±{lim:.4g}</text>',
         '<path d="M74 77V278 M68 177H747" fill="none" stroke="#405666"/>']
    for r in returned:
        for k,color,dx in (("err","#0a7979",-1.2),("rival_err","#d46426",1.2)):
            xx=80+650*r["case"]/(nt-1)+dx;yy=177-95*r[k]/lim
            svg.append(f'<circle cx="{xx:.3f}" cy="{yy:.3f}" r="2.6" fill="{color}"/>')
    svg.append(f'<text x="24" y="303">Issued preparation index 0–{nt-1}; blank positions have no reunion reading</text><text x="24" y="330">Teal: candidate · orange: alternative</text></g></svg>')
    Path("figure.svg").write_text("\n".join(svg)+"\n")
if __name__=="__main__":run(sys.argv[1])
