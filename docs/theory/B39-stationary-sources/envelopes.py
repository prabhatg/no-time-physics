"""Bound held clock quadratures among stationary sources with matching local records."""
import argparse
import csv
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog


def read(path):
    return json.loads(path.read_text())


def phasor(plus):
    return np.array([complex(2*x-1,2*y-1) for x,y in plus])


def detector(cal, count):
    names = ("home","null","bypass")
    matrices = np.zeros((4,3,3),complex)
    for r in cal["ports"]:
        i, j = names.index(r["before"]), names.index(r["after"])
        matrices[:,i,j] = r["frequency"] * np.r_[1, phasor(r["plus"])]
    ages = np.zeros((count+1,4),complex)
    for age in range(count+1):
        for k, matrix in enumerate(matrices):
            ages[age,k] = np.linalg.matrix_power(matrix,age)[0,0]
    live = np.array([1.,0.,0.,0.])
    hit = np.zeros(count+1)
    for age in range(1,count+1):
        next_live = np.zeros(4)
        for r in cal["counter"]:
            i = r["pointer"]
            next_live[i] += r["stay"]*live[i]
            if i<3: next_live[i+1] += r["advance"]*live[i]
            else: hit[age] = r["advance"]*live[i]
            if i: next_live[i-1] += r["retreat"]*live[i]
        live = next_live
    return cal["capture_efficiency"]["home"] * hit[:,None] * ages


def constraints(words, records, early):
    size = len(words[0])
    coeff = []
    for ctx in itertools.product((0,1),repeat=size-1):
        coeff.append([int(w[:-1]==ctx)-int(w[1:]==ctx) for w in words])
    for size in (1,2):
        rows=sorted(records[str(size)],key=lambda x:x["stamp"])
        for ones, r in enumerate(rows):
            coeff.append([float(sum(w[:size])==ones)-r["frequency"] for w in words])
    if early is not None:
        coeff.append([float(sum(w[:3])==0)-early for w in words])
    full = np.array(coeff)
    _, upper, pivots = qr(full.T, mode="economic",pivoting=True)
    rank = np.count_nonzero(np.abs(np.diag(upper))>1e-11)
    return full, full[pivots[:rank]]


def readouts(words, one, detector_weights, tick, width):
    mass, numer = [], []
    one=sorted(one,key=lambda r:r["stamp"])
    for w in words:
        age=tick-sum(round(one[i]["stamp"]/width) for i in w)
        if age<0:
            mass.append(0.)
            numer.append(np.zeros(3,complex))
        else:
            m=detector_weights[age]
            p=np.prod([phasor(one[i]["plus"]) for i in w],axis=0)
            mass.append(m[0].real)
            numer.append(p*m[1:])
    return np.array(mass),np.array(numer)


def extremum(ci, full, A, h, floor, direction):
    # y = p * hmax/(p.h), so (h/hmax).y = 1 and sum y <= hmax/floor.
    scale=h.max()
    Aeq=np.vstack((A,h/scale))
    b=np.r_[np.zeros(len(A)),1.]
    result=linprog(direction*ci/scale,A_eq=Aeq,b_eq=b,
            A_ub=np.ones((1,len(h))),b_ub=[scale/floor],bounds=(0,None),
            method="highs-ds",options={"primal_feasibility_tolerance":1e-9,
                                      "dual_feasibility_tolerance":1e-9})
    if result.status==2:
        return None
    if not result.success:
        raise ArithmeticError(result.message)
    p=result.x/result.x.sum()
    den=p@h
    score=p@ci/den
    res=max(abs(p.sum()-1),float(abs(full@p).max()),max(0.,-p.min()),max(0.,floor-den),
            abs(score-direction*result.fun))
    if res>3e-8:
        raise ArithmeticError(f"witness residual {res}")
    return score,p,den,res


def write(path, rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:(f"{v:.12g}" if isinstance(v,(float,np.floating)) else v)
                        for k,v in row.items()})


def main(experiment,output):
    cal=read(experiment/"short-records.json")
    triple=read(experiment/"three-record.json")
    plan=read(experiment/"plan.json")
    rec=cal["home_returns"]
    N=plan["deadline_half_slots"]
    floor=plan["eligibility"]
    det=detector(cal,N)
    all_rows, witnesses, summary=[],[],[]
    for route,size in plan["blind_launch_commands"].items():
        words=list(itertools.product((0,1),repeat=size))
        for budget, early in (("one_pair",None),("one_pair_earliest_triple",triple[route]["earliest_probability"])):
            full,A=constraints(words,rec,early)
            worst=None
            failed=set()
            feasible=set()
            max_res=0.
            for t in range(1,N+1):
                h,z=readouts(words,rec["1"],det,t,plan["bin_width"])
                if h.max()<floor: continue
                for k,label in enumerate(("A","B","exchange")):
                    for axis,v in (("x",z[:,k].real),("y",z[:,k].imag)):
                        low=extremum(v,full,A,h,floor,1)
                        if low is None: continue
                        high=extremum(v,full,A,h,floor,-1)
                        if high is None: raise ArithmeticError("mismatched feasible set")
                        lo,hi=low[0],high[0]
                        width=(hi-lo)/2
                        row={"route":route,"budget":budget,"end":t*plan["bin_width"],
                             "clock":label,"axis":axis,"low":lo,"high":hi,
                             "half_width":width,"home_mass_low":low[2],"home_mass_high":high[2]}
                        all_rows.append(row)
                        max_res=max(max_res,low[3],high[3])
                        feasible.add((t,k))
                        if width>plan["complex_limit"]+1e-8: failed.add((t,k))
                        if worst is None or width>worst[0]["half_width"]:
                            worst=(row,low[1],high[1])
            row,p,q=worst
            summary.append({**row,"eligible_channel_bins":len(feasible),
                            "bins_with_floor_above_limit":len(failed),"max_witness_residual":max_res})
            for word,p0,p1 in zip(words,p,q):
                witnesses.append({"route":route,"budget":budget,"word":"".join(map(str,word)),
                                  "low_probability":p0,"high_probability":p1})
    output.mkdir(parents=True,exist_ok=True)
    for name,rows in (("bounds.csv",all_rows),("strongest.csv",summary),("witnesses.csv",witnesses)):
        write(output/name,rows)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("experiment",type=Path)
    p.add_argument("output",type=Path)
    args=p.parse_args()
    main(args.experiment,args.output)
