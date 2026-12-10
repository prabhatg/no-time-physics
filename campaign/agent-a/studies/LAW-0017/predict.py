"""Portable three-stage return predictor, including all raw issue and missing cells."""
import itertools
import json
import math
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
load=lambda f:json.loads((ROOT/f).read_text())
D=load("design.json")
PILOT=load("T575-calibration.json")
CELLS=list(itertools.product(range(2),range(2),range(3),range(3)))
GROUPS=D["groups"]
MODELS=("routed","preload","half_slip","perfect_slip","routed_hidden")


def columns(z1,z2,y1,y2):
    retained=y1!=2 and y2!=2
    d=(z1-z2)*(int(y1==1)-int(y2==1)) if retained else 0
    return [d,(int(y1==1)+int(y2==1))/2,int(retained)]


FEATURE=np.vstack([np.eye(len(CELLS)),np.array([columns(*s) for s in CELLS]).T])


def fit():
    n=PILOT["cohort_n"]
    p=PILOT["count"]["forward_in_rotor_marks"]/n
    q=PILOT["count"]["decay_before_cw_reference"]/n
    d=q/(1-q)
    gp,gm=D["gate_rates_plus_minus"]
    cov=np.zeros((5,5))
    cov[0,0]=p*(1-p)/n
    cov[1,1]=q*(1-q)/n/(1-q)**4
    cov[2:4,2:4]=D["relative_gate_common_se"]**2*np.outer([gp,gm],[gp,gm])
    cov[2:4,2:4]+=D["relative_gate_independent_se"]**2*np.diag([gp**2,gm**2])
    cov[4,4]=D["reader_loss_se"]**2
    return np.array([p,d,gp,gm,D["survival_reader_loss"]]),cov


def measurement_tables(params,model):
    p,d,gp,gm,lost=params
    surv=[(nu/(nu+d))**D["K"] for nu in (gm,gp)]
    pos=np.array([[(1-s)*(1-lost),s*(1-lost),lost] for s in surv])
    tables=[]
    for x in [0.,1.,.5,0.,1.]:
        crossed={"routed":x,"routed_hidden":x,"preload":0.,"half_slip":.5,"perfect_slip":1-x}[model]
        table=[]
        for z1,z2,y1,y2 in CELLS:
            store=(p if z1 else 1-p)*(p if z2 else 1-p)
            own=pos[z1,y1]*pos[z2,y2]
            exchanged=pos[z2,y1]*pos[z1,y2]
            table.append(store*((1-crossed)*own+crossed*exchanged))
        tables.append(table)
    return np.asarray(tables)


def predict(params,model):
    return measurement_tables(params,model)@FEATURE.T


if __name__=="__main__":
    params,cal=fit()
    out={"groups":GROUPS,"models":{},"calibration_order":["p_plus","d","nu_plus","nu_minus","loss"],
         "calibration":params.tolist(),"calibration_covariance":cal.tolist(),"cell_order":CELLS}
    for model in MODELS:
        if model=="routed_hidden":
            out["models"][model]={"same_as":"routed"}
            continue
        cells=measurement_tables(params,model)
        centre=predict(params,model)
        step=1e-6
        J=np.stack([(predict(params+step*h,model)-predict(params-step*h,model))/(2*step)
                    for h in np.eye(len(params))],axis=-1)
        cal_var=np.einsum("...i,ij,...j->...",J,cal,J)
        sampling=cells@(FEATURE**2).T-centre**2
        minimum=np.asarray(D["min_issues_per_group"])[:,None]
        u=math.log(2*centre.size/.005)
        ranges=np.array([1]*len(CELLS)+[2,1,1])
        # Conditional Bernstein measurement error plus delta-method calibration uncertainty.
        half=(np.sqrt(2*np.maximum(0,sampling)*u/minimum)+2*ranges*u/(3*minimum)
              +5*np.sqrt(np.maximum(0,cal_var))+.000015)
        out["models"][model]={"mean":centre.tolist(),"halfwidth":half.tolist(),
                              "calibration_jacobian":np.round(J,10).tolist()}
    (ROOT/"forecasts.json").write_text(json.dumps(out,separators=(",",":"))+"\n")
