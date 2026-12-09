"""Reduced-source and translated-level-density calculation. Uses no apparatus output."""
import json
from pathlib import Path
import math

HERE = Path(__file__).resolve().parent
D = json.loads((HERE/"design.json").read_text())
M = D["source_m_order"]


def forecast(c, dissipate=False):
    s = math.sin(D["probe_tilt_rad"]/2)
    h = math.cos(D["probe_tilt_rad"]/2)
    a, b = -1/3, 2*math.sqrt(2)/3
    marker_gap = 1-c["kappa"]
    recoil = s*s*a*a*b*b*marker_gap
    port = s*s*b*b*marker_gap/2
    coherence = 0.5*h*s*a*b*marker_gap*math.cos(c["zphase"])
    if c["source_dephase"] or dissipate:
        coherence = 0.
    # All registered terminal phases are 0 or pi, hence only a real coherence enters.
    rho = [[1-recoil,coherence,0],[coherence,recoil,0],[0,0,0]]
    beta = c["beta"]
    x, y = (1+math.cos(beta))/2, (1-math.cos(beta))/2
    u = math.sin(beta)/math.sqrt(2)
    rot = [[x,-u,y],[u,math.cos(beta),-u],[y,u,x]]
    levels = D["initial_levels"]
    p = []
    for k in range(D["battery_levels"]):
        total = 0.
        for i, m in enumerate(M):
            for j, n in enumerate(M):
                for l, ell in enumerate(M):
                    initial_j, initial_l = k+m-n, k+m-ell
                    if initial_j not in levels or initial_l not in levels:
                        continue
                    if initial_j != initial_l and not c["battery_coherent"]:
                        continue
                    total += rot[i][j]*rot[i][l]*rho[j][l]/len(levels)
        p.append(total)
    assert max(0,-min(p))<1e-13 and abs(sum(p)-1)<1e-13
    work = sum(k*v for k,v in enumerate(p))-sum(levels)/len(levels)
    def time(k):
        return D["gate_t0"]+D["gate_per_level"]*(k-D["gate_level_origin"])
    def clock(t):
        return ((1+math.sin(D["omega_rad_per_time_unit"]*t))/2,
                math.exp(-D["decay_rate_per_time_unit"]*t))
    rb, sv = zip(*(clock(time(k)) for k in range(len(p))))
    mean = time(work+sum(levels)/len(levels))
    # Joint forecast covariance for the mean of (k_final-k_initial,bright,alive,both).
    # k_initial is an independent calibration cohort with identical exposure.
    means=[0.]*4
    raw=[[0.]*4 for _ in range(4)]
    for k,pk in enumerate(p):
        if pk<1e-18:
            continue
        for r in (0,1):
            for d in (0,1):
                prob=pk*(rb[k] if r else 1-rb[k])*(sv[k] if d else 1-sv[k])
                obs=[k,r,d,r*d]
                for i in range(4):
                    means[i]+=prob*obs[i]
                    for j in range(4):
                        raw[i][j]+=prob*obs[i]*obs[j]
    cov=[[raw[i][j]-means[i]*means[j] for j in range(4)] for i in range(4)]
    cov[0][0]+=sum((k-sum(levels)/len(levels))**2 for k in levels)/len(levels)
    scale=D["issues_per_case"]
    return {"reading_order":["signed_work_into_battery","ramsey_bright","survival","both_clock_records"],
            "sampling_covariance_per_estimated_mean":[[v/scale for v in row] for row in cov],
            "port_dark":port,"source_one":recoil,"both":recoil/2,
            "source_coherence_real":coherence,"terminal_level_probabilities":p,
            "signed_work_into_battery":work,
            "ramsey_bright":sum(a*b for a,b in zip(p,rb)),
            "survival":sum(a*b for a,b in zip(p,sv)),
            "both_clock_records":sum(a*b*c for a,b,c in zip(p,rb,sv)),
            "mean_gate":mean,"mean_only_ramsey":clock(mean)[0],"mean_only_survival":clock(mean)[1]}


if __name__ == "__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,required=True)
    out={name:{model:forecast(c, model=="terminal_dephasing")
                for model in ("retained","terminal_dephasing")} for name,c in D["cases"].items()}
    ap.parse_args().out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
