"""Separate pointer-free ordinary and pi-flux graphs. Integrate timed covariance."""
import argparse
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from tables import ANGLE, ROOT, matrix_rows, readout, rows, visibility, write


def generator(words,abc,flux_sign):
    # The fixed unitary gauge i^color makes time propagation real on this graph.
    spatial=np.array([0,0,1,0,1,1,0,1]+[1-i%2 for i in range(32)])
    parity=np.bitwise_xor(spatial[:,None],np.array([0,1,1])).ravel()
    mat=np.zeros((120,120))
    def add(a,b,h):
        assert parity[a]!=parity[b]
        mat[a,b]=(-1 if parity[a] else 1)*h
        mat[b,a]=-mat[a,b]
    weights={(0,2):-abc[0]*flux_sign,(0,5):-abc[1],(4,1):-abc[2]}
    for path in ((0,2,3,4,1),(0,5,6,7,1),(1,*range(8,40))):
        for a,b in zip(path,path[1:]):
            for j in range(3):
                add(3*a+j,3*b+j,weights.get((a,b),-1.))
    for site,tag in enumerate("".join(words),2):
        if tag in "AB":
            add(3*site,3*site+(1 if tag=="A" else 2),2/3 if tag=="A" else 1.)
    ix=np.arange(24,120)
    mat[ix,ix]=-.25
    return mat,1j**parity


def flux(words,abc,sign):
    k,phase=generator(words,abc,sign)
    grid,w=np.polynomial.legendre.leggauss(16)
    x=np.zeros_like(k)
    for t,weight in zip(grid,w):
        state=expm(k*((t+1)/2))[:,0]
        x+=.5*weight*np.outer(state,state)
    step=expm(k)
    duration=1
    for _ in range(27):
        if duration >= 2**18 and np.linalg.norm(step[:,0])**2 < 1e-13:
            break
        x+=step@x@step.T
        step=step@step
        duration*=2
    x=x*phase[:,None]*phase.conj()[None,:]
    state_tail=np.linalg.norm(step[:,0])**2
    blocks=x.reshape(40,3,40,3)
    def deposit(start,end):
        return .5*sum(blocks[p,:,p,:] for p in range(start,end))
    if state_tail >= 1e-13:
        raise ArithmeticError(f"Unresolved eventual-click tail {state_tail}")
    return {"near":deposit(8,10),"far":deposit(10,40)}, state_tail, duration


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    mats,predictions,angles,windows,vis=[],[],[],[],[]
    for row in rows(ROOT/"routes.csv"):
        route=row["route"]
        refs={}
        for name,sign in (("ordinary",1),("pi",-1)):
            densities,tail,duration=flux((row["upper"],row["lower"]),[float(row[k]) for k in "abc"],sign)
            refs[name]=densities
            windows.append(dict(route=route,reference=name,upper_time=duration,survival=tail,
                near=densities["near"].trace().real,far=densities["far"].trace().real))
            for port,d in densities.items():
                mats.extend(matrix_rows(d,route=route,reference=name,port=port))
        for port in ("near","far"):
            for switch in ("on","off"):
                plus=refs["ordinary"][port]/2
                minus=refs["pi" if switch=="on" else "ordinary"][port]/2
                for label,d in (("X+",plus),("X-",minus),("unread",plus+minus)):
                    predictions.append(dict(route=route,registration=switch,port=port,outcome=label,**readout(d)))
                vrows=[]
                for name,c,_ in ANGLE:
                    for sign in (1,-1):
                        d=(1+sign*c)*plus/2+(1-sign*c)*minus/2
                        vals=readout(d)
                        angles.append(dict(route=route,registration=switch,port=port,phi=name,outcome=sign,**vals))
                        if sign==1:
                            vrows.append(vals)
                vis.append(dict(route=route,registration=switch,port=port,
                    mass_visibility=visibility([v["mass"] for v in vrows]),
                    Bplus_visibility=visibility([v["B_plus"] for v in vrows])))
    write(out,"reference_density.csv",mats)
    write(out,"predictions.csv",predictions)
    write(out,"fringe_predictions.csv",angles)
    write(out,"visibility_predictions.csv",vis)
    write(out,"integration.csv",windows)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=ROOT)
    main(ap.parse_args().out)
