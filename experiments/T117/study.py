import json
from pathlib import Path
import numpy as np
from collision import (census, geometry, forward, backward, clock_fields,
                       finite_trajectories, write_csv)

study = json.loads(Path("design.json").read_text())
cfg = json.loads(Path("inputs.json").read_text())
eid = study["id"]
is_gate = eid == "T118"
persistent = eid == "T119"
names = ("doublet", "ladder", "exchange")


def encoded(z):
    return [[float(a.real),float(a.imag)] for a in z]


def decoded(pairs):
    return np.array([complex(a,b) for a,b in pairs])


def conditions():
    for route,layout in cfg["layouts"].items():
        for end in ([cfg["gate_deadline"]] if is_gate else cfg["horizons"]):
            yield route, end, *geometry(layout,end,is_gate)


def freeze():
    p=census()
    table = {}
    for route,end,v,events in conditions():
        rec = {}
        for model,rates in [("local",True),("lab",False)]:
            readings = forward(v,events,p,rates)
            rec[model] = {k:encoded(z) for k,z in readings.items()}
        table[f"{route}-{end}"]=rec
    Path("predictions.json").write_text(json.dumps(table,sort_keys=True,indent=1)+"\n")


def score():
    preds=json.loads(Path("predictions.json").read_text())
    truthp=cfg["persistent_reflections"] if persistent else [cfg["true_reflection"]]
    results=[]; raw=[]; scores=[]; monte=[]; gaps=[]; samples=[]
    parity=0
    for ci,(route,end,v,events) in enumerate(conditions()):
        candidate=preds[f"{route}-{end}"]
        totals = dict.fromkeys(candidate["local"],0.)
        for block in range(cfg["blocks"]):
            sim=finite_trajectories(v,events,truthp,3711800+ci*100+block,cfg["block_launches"])
            for key,m in sim.items():
                totals[key]+=m/cfg["blocks"]
                for f,z in enumerate(m):
                    monte.append([route,end,block+1,key,f,z.real,z.imag,cfg["block_launches"]])
        for key in candidate["local"]:
            references=[backward(v,events,p,key) for p in truthp]
            truth=np.mean(references,axis=0)
            prob=truth[0].real
            local=decoded(candidate["local"][key]); lab=decoded(candidate["lab"][key])
            values=[("mass",float(local[0].real),float(lab[0].real),float(prob))]
            # Clock readings at 'end' for gated runs would be timeout-conditioned.
            # Report the timeout mass but exclude its unobserved phase.
            eligible=prob>=cfg["eligibility"] and not (is_gate and key=="end")
            if eligible:
                if local[0].real <= 0: raise ValueError("Candidate assigns zero mass to eligible observation")
                for name,l,b,z in zip(names,clock_fields(local/local[0]),
                                      clock_fields(lab/lab[0]),clock_fields(truth/prob)):
                    values.append((name,l,b,z))
            for f,z in enumerate(truth):
                raw.append([route,end,key,f,z.real,z.imag,totals[key][f].real,totals[key][f].imag])
            gaps.append(float(np.max(np.abs(truth-totals[key]))))
            if not persistent:
                cross=forward(v,events,truthp[0])[key]
                parity=max(parity,float(np.max(np.abs(cross-truth))))
            else:
                for p,ref in zip(truthp,references):
                    parity=max(parity,float(np.max(np.abs(forward(v,events,p)[key]-ref))))
            for name,l,b,z in values:
                l,b,z=complex(l),complex(b),complex(z)
                for model,pred in [("local",l),("lab",b)]:
                    error=abs(pred-z)
                    passed=int(error<=cfg["clock_threshold"])
                    results.append([route,end,key,name,model,prob,pred.real,pred.imag,z.real,z.imag,error,passed])
                    if name!="mass": scores.append((route,end,key,name,model,error,passed))
                if name=="doublet" and key!="end" and prob>.01: samples.append((route,end,key,prob,l,z))
    write_csv("observations.csv",["route","deadline","gate_time_at_ray","observable","model","reference_mass","pred_re","pred_im","obs_re","obs_im","absolute_error","pass"],results)
    write_csv("raw-moments.csv",["route","deadline","gate_time_at_ray","frequency_index","exact_re","exact_im","path_MC_re","path_MC_im"],raw)
    write_csv("raw-blocks.csv",["route","deadline","block","gate_time_at_ray","frequency_index","sum_re_per_launch","sum_im_per_launch","launches"],monte)
    summary={"p":census(),"primary_count":0,"primary_fails":0,"max_error":0.,"rival_fails":0,
             "mc_max_unconditional_error":max(gaps),"matrix_parity":parity}
    for model,key in [("local","primary"),("lab","rival")]:
        ss=[s for s in scores if s[4]==model]
        worst=max(ss,key=lambda s:s[5])
        summary[key+"_count"]=len(ss); summary[key+"_fails"]=sum(1-s[6] for s in ss)
        summary[key+"_worst"]=[*worst[:4],worst[5]]
        if model=="local": summary["max_error"]=worst[5]
    summary["max_mass_error"]=max(r[10] for r in results if r[3]=="mass" and r[4]=="local")
    if is_gate:
        summary["timeout"]={r[0]:r[5] for r in results if r[2]=="end" and r[3]=="mass"}
    return summary
