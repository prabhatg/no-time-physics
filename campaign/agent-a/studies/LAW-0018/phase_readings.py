"""Auxiliary phase inversions from two measured quadratures; no new acceptance threshold."""
import argparse,json
from pathlib import Path
import numpy as np
from predict import D,CAL,calibration,read_matrix
BASE=Path(__file__).resolve().parent

def means(freq,p):
    v=calibration(p)
    mat=read_matrix(v)
    e0,q90=map(lambda f:mat@f,freq.reshape(2,27))
    C=4*v["q"]/9
    label_complex=complex(1-e0[0]/C,(q90[0]-.5)/C)
    clock_complex=complex(2*e0[3]-1,2*q90[3]-1)
    return np.array([np.angle(label_complex),np.angle(clock_complex),np.angle(clock_complex)/v["alpha"]])

def estimate(case,p):
    freq=np.array([case["blocks"][k]["counts"] for k in ["E0_RX","EQ_RY"]]).reshape(2,27)/D["issued_per_block"]
    h=1e-6
    J=np.column_stack([(means(freq,p+h*e)-means(freq,p-h*e))/(2*h) for e in np.eye(len(p))])
    cov=(J*(p*(1-p)/CAL["cohort_n"]))@J.T
    for i in (0,1):
        Jf=[]
        for e in np.eye(27):
            step=np.zeros((2,27));step[i]=h*e
            Jf.append((means(freq+step,p)-means(freq-step,p))/(2*h))
        jac=np.array(Jf).T
        cov+=jac@(np.diag(freq[i])-np.outer(freq[i],freq[i]))@jac.T/D["issued_per_block"]
    vals=means(freq,p)
    diff=np.array([1.,0.,-1.])
    return {"phase_echo_rad":float(vals[0]),"phase_ramsey_rad":float(vals[1]),"phase_ramsey_over_alpha_rad":float(vals[2]),
            "joint_covariance":cov.tolist(),"individual_standard_errors":np.sqrt(np.diag(cov)).tolist(),
            "echo_minus_scaled_ramsey_rad":float(diff@vals),"difference_standard_error":float(np.sqrt(diff@cov@diff))}

def reference_calibration(p):
    def readings(pilots):
        calibrated=calibration(pilots)
        return np.r_[calibrated["angles"].ravel(),calibrated["alpha"]]
    step=1e-6
    slopes=np.column_stack([(readings(p+step*e)-readings(p-step*e))/(2*step) for e in np.eye(len(p))])
    covariance=(slopes*(p*(1-p)/CAL["cohort_n"]))@slopes.T
    return {"coordinates":["Fminus_positive_rad","Fminus_negative_rad","Fplus_positive_rad","Fplus_negative_rad","alpha"],
            "estimates":readings(p).tolist(),"standard_errors":np.sqrt(np.diag(covariance)).tolist(),
            "covariance":covariance.tolist()}

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--raw",required=True,type=Path);ap.add_argument("--out",required=True,type=Path)
    a=ap.parse_args()
    p=np.array(list(CAL["counts"].values()))/CAL["cohort_n"]
    cases=json.loads(a.raw.read_text())["cases"]
    result={k:estimate(cases[k],p) for k in ["fixed_plus","asymmetric","refocus"]}
    result["independent_pilots"]=reference_calibration(p)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
