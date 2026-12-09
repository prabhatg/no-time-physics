from pathlib import Path
import csv,json,sys,subprocess
from register import PLANS
W=Path(__file__).resolve().parents[2];R=W/"lane118"
def get(d,name):
    with (d/name).open() as f:return list(csv.DictReader(f))
def f(v):return f"{float(v):.7g}"
def tables(s,rows):
    header=["Issued","Returned","No reunion","Late","Exhausted","Success / returned","Success / issued","Rival / returned","Rival / issued","Mean reading / returned","Signal / issued"]
    keys=("issued","returned","missed","late","exhausted","candidate_given_return","candidate_per_issued","rival_given_return","rival_per_issued","mean_given_return","signal_per_issued")
    return "| "+" | ".join(header)+" |\n|"+"---|"*len(header)+"\n| "+" | ".join(f(s[k]) for k in keys)+" |"
def finish(b):
    summaries=[];notes={}
    for eid,title,estimate,observed,rival,units,expected,q,desc in PLANS[b]:
        d=R/eid;cfg=json.loads((d/"study.json").read_text());s=get(d,"scores.csv")[0]
        rows=[r for r in get(d,"paths.csv") if r["status"]=="returned"]
        worst=max(rows,key=lambda r:abs(float(r["rival_err"])))
        hi=float(s["worst_rival"]);cl=float(s["worst_candidate"])
        hits=round(float(s["rival_given_return"])*len(rows))
        cand=round(float(s["candidate_given_return"])*len(rows))
        names={"T333":("finite null comb","coarse comb"),"T334":("actuator-calibrated z","free scalar z"),"G395":("rest-frame actuator loss","lab impulse"),
               "G396":("home radar range","first target mark"),"G397":("tension-aware length","empty echo conversion"),
               "T345":("instant inverse","bare clock"),"T346":("delayed spin composition","zero-lag x"),
               "T347":("half-lag composition","unchanged long-lag error"),"G408":("quasistatic work","terminal force times displacement"),
               "G409":("optical length","empty acoustic ruler"),"T358":("ordered z contrast","additive zero"),
               "T359":("half-strength ordered contrast","half the full contrast"),"G420":("sheared edge","unchanged edge"),
               "G421":("reversed-order span shift","order-independent span"),"G422":("ordered marked-corner sum","zero marked-corner sum")}
        a,alt=names[eid]
        finding=f"The {a} met 0.01 on {cand}/{len(rows)} reunions (worst error {f(cl)} {units}). The {alt} met it on {hits}/{len(rows)}; its largest error was {f(hi)} {units}."
        details=f'In preparation {worst["case"]}, the alternative predicted {f(worst["alternative"])} against the independent reading {f(worst["observed"])} {units}. The candidate predicted {f(worst["candidate"])}. Measured signed values spanned {f(s["min_reading"])} to {f(s["max_reading"])}. This is the largest absolute alternative error, selected after scoring. All legs, target and traveler rapidities, light-front counts and local impulses are retained in paths.csv, including the interaction geometry on missed or delayed reunions.'
        if eid=="T333":
            details+=" The apparent clock agreement needs the Minkowski light cone, matched source frequency, segment boundaries, and the square-root comb law. The finite front estimate can disagree at a floor crossing; the physical marker counts need no elapsed-time input at readout."
        if eid=="T333":
            direct=[sum(float(r[f"leg{j}_proper"]) for j in range(3)) for r in rows]
            details+=f" The inserted Lorentz proper intervals span {f(min(direct))} to {f(max(direct))} time units; individual integer front records, supplied home times and per-leg proper-time contributions are in paths.csv."
        if eid=="T334":
            details+=" A collision conserves total energy and momentum while its local z pulse perturbs a freely precessing clock. A matching recoil-free calibration therefore cannot establish that clocks respond only to a common scalar proper time."
        if eid=="T334":
            details+=f' A second material agreeing on the zero and +unit calibration has a 0.17 J(J−1) term. Full-vector readings split by up to {f(max(float(r["other_bare_gap"]) for r in rows))} on held collisions.'
        if eid=="T345":
            details+=f' Across all three components the instant inverse left at most {f(s["max_instant"])} error; introducing the 0.19 proper-time command lag gave a largest error of {f(s["max_lag"])}. The same immediate compensation left up to {f(s["other_material_max"])} error on the calibration-degenerate quadratic material.'
        if eid=="T347":
            ratios=[float(r["short_error"])/float(r["lag_error"]) for r in rows if float(r["lag_error"])>1e-10]
            details+=f' The short/long error ratio ranged {f(min(ratios))} to {f(max(ratios))}; {s["halving_worsens"]} paths worsened under halving. The gain remains frozen.'
        if eid=="G408":details+=" The spring input is a slow ramp supplied by an independent powered clamp. There is no identification of total clamp work with the kinetic energy lost in the preceding collisions."
        if b==133:details+=f' The area closure error across both operations was {f(s["area_closure"])}. The largest order effect in the zero-gain spin control was {f(s["zero_spin"])}.'
        if eid=="G422":details+=" An exact polynomial reduction independently certifies the determinant and two-impulse corner sum; see identity.py. This identity concerns this elastic sheet law only, not a general theorem about clocks."
        if eid=="G422" and hits==len(rows):details+=" The primary 0.01 sensitivity could not reject the zero model. The preserved sub-threshold contrast cannot identify the competing law at this resolution."
        docs=f"# {eid} · {title}\n\n{finding}\n\n{details}\n\n## Full launch denominator\n\n{tables(s,rows)}\n\n## Interpretation\n\n{desc} This simulation supplies flat spacetime, c, special-relativistic elastic impact, ordered contacts and independent probe response laws. The held-out success is conditional on this apparatus. The data do not derive the metric, quantum dynamics or a universal calibration across unrestricted matter.\n"
        (d/"result.md").write_text(docs)
        (d/"README.md").write_text(f"# {eid} · {title}\n\nSee [protocol](protocol.md), [prescore forecast](forecast.md), [raw histories](paths.csv) and [result](result.md). From this directory run `bash replay.sh` to regenerate forecast.csv, paths.csv, scores.csv and figure.svg from the frozen inputs.\n")
        subprocess.run(["git","add","."],cwd=d,check=True)
        subprocess.run(["git","commit","-qm","Retain all issued launches, scored controls, independent solver results and interpretations"],cwd=d,check=True)
        summaries.append(dict(id=eid,title=title,finding=finding,level=cfg["level"]))
        notes[eid]=(s,rows)
    if b==123:
        t=notes["T334"][0];s=notes["T333"][0]
        finding=f'Two finite recoil encounters returned {s["returned"]}/{s["issued"]} launched preparations by the deadline. The fine light-front comb recovered proper intervals to {f(s["worst_candidate"])} time units, but the free scalar clock missed a recoil-coupled spin z by {f(t["worst_rival"])}.'
        title="Reunion after two finite relativistic recoils";interp="A measured actuator momentum change predicted the spin only with an explicit signed material coupling. The scalar phase and the finite front clock shared a supplied Lorentz geometry. The deformed spatial ruler additionally required a tension calibration.";nxt="Apply the calibrated inverse mechanical pulse locally at each collision and let its latency vary. Check whether agreement survives free precession before the correction arrives."
    elif b==128:
        s=notes["T345"][0]
        finding=f'Immediate inverse kicks brought the independently propagated material clock and scalar clock within {f(s["max_instant"])} Bloch units. A 0.19-unit response lag left up to {f(s["max_lag"])}.'
        title="Finite latency in local recoil-clock compensation";interp="An inverse local interaction physically cancels the material pulse when they are adjacent. Separating the two pulses allows the free x precession to rotate their effective axes. An independent clamp/nodal ruler, optical timing and acoustic speed show what remains uncalibrated by repairing a clock.";nxt="Close a compensated drive around two different axes, then swap their order. Compare the material clock and two marked corners under the same transducer calibration."
    else:
        s=notes["T358"][0];g=notes["G421"][0]
        finding=f'Interchanging the axes of a zero-sum control loop split signed spin z by up to {f(s["worst_rival"])} and the marked edge span by {f(g["worst_rival"])} adopted length units. Both planar maps preserved area to {f(g["area_closure"])}.'
        title="Two-axis recoil control on a clock and a marked elastic sheet";interp="The same actuator calibration predicts signed order effects in a spin and a spatial instrument once distinct rotation and shear laws are supplied. The closed drive can preserve area and scalar pulse sum while producing different actual readings.";nxt="Measure the cross-actuation gain in a separate bench calibration, then test the order contrast on another physical sheet and another clock material with the drive-axis coupling held fixed."
    out=dict(title=title,finding=finding,interpretation=interp,next=nxt,supplied="Flat 1+1 Minkowski metric, c=1, beam wavelengths, prescribed event ordering, 1D elastic impact of two independent finite actuators, externally positioned collision targets, proper-time/phase conversion and reference angular frequency, radians per impulse, explicit rod, wave speed and clamp constitutive laws. Static coordinate units and bench drive supplied. No measured value or derivation of ℏ or G.",studies=summaries)
    (R/f"B{b}.json").write_text(json.dumps(out,indent=2)+"\n")
if __name__=="__main__":finish(int(sys.argv[1]))
