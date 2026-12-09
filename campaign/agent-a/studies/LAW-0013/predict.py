"""Two three-state reductions; no full-space apparatus or data dependency."""
import json
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
load=lambda k:json.loads((root/k).read_text())
D,C=load("design.json"),load("calibration.json")


def estimate(row):
    z=2*row["plus"]/row["issued"]-1
    return z,max(1-z*z,1/row["issued"])/row["issued"]


def parameters():
    x,vx=estimate(C["A_return_X"])
    theta=np.arccos(x)
    sy,_=estimate(C["hop_minus_Y"])
    assert abs(np.sin(theta)-sy)<.003 and sy>0
    components=[theta]
    variances=[vx/(1-x*x)]
    for switch in ["zero","active"]:
        x,vx=estimate(C[switch+"_X"])
        y,vy=estimate(C[switch+"_Y"])
        norm2=x*x+y*y
        assert abs(norm2-1)<.004
        components.append(np.arctan2(y,x))
        variances.append((x*x*vy+y*y*vx)/norm2**2)
    return np.array(components),np.diag(variances)


def pair(i,j,theta,phase):
    u=np.eye(3,dtype=complex)
    u[i,i]=u[j,j]=np.cos(theta)
    u[i,j]=u[j,i]=-1j*np.sin(theta)
    u[3-i-j,3-i-j]=np.exp(1j*phase)
    return u


def cumulative(m,n,t,phi):
    # First instrument has one particle. Unvisited pair is empty.
    A=np.linalg.matrix_power(pair(1,2,t,0.),m) @ pair(0,1,t,0.)
    contrast=np.linalg.matrix_power(A,n)[0,0].real
    # Two particles on three sites give one hole. Unvisited hole means occupied pair.
    surv=np.diag([np.cos(t),np.cos(t),1.]) @ np.linalg.matrix_power(pair(1,2,t,phi),m) @ pair(0,1,t,phi)
    v=np.array([0,1,0],dtype=complex)
    last=1.
    first=[]
    for _ in range(n):
        v=surv@v
        stay=float(np.vdot(v,v).real)
        first.append(last-stay)
        last=stay
    return np.array([(1-contrast)/2,1-last,*first,last])


def forecast(params,model):
    theta,z,p=params
    return np.concatenate([cumulative(m,n,theta,(z if model=="one_particle_only" or key=="zero" else p))
                           for _,m,n,key in D["cases"]])


if __name__=="__main__":
    params,cov=parameters()
    orders=[["negative","catch_by_reunion",*[f"catch_lap_{i+1}" for i in range(n)],"no_catch"] for _,_,n,_ in D["cases"]]
    output={"parameters":params.tolist(),"calibration_covariance":cov.tolist(),
            "columns_by_case":orders,"models":{}}
    for model in ["shared_collision","one_particle_only"]:
        centre=forecast(params,model)
        step=1e-5
        jac=np.column_stack([(forecast(params+v*step,model)-forecast(params-v*step,model))/(2*step) for v in np.eye(3)])
        shared=jac@cov@jac.T
        # Registered marginal bounds use Bonferroni-conservative normal multiplier.
        count_var=np.maximum(0,centre*(1-centre))/D["issues_per_reader"]
        # Small fixed allowance for parameter curvature at probability boundaries.
        half=.0002+4.5*np.sqrt(count_var+np.maximum(0,np.diag(shared)))
        output["models"][model]={"forecast":centre.tolist(),"halfwidth":half.tolist(),"calibration_jacobian":jac.tolist()}
    (root/"forecasts.json").write_text(json.dumps(output,separators=(",",":"))+"\n")
