"""Independently score an explicit z-basis pointer and analytic branch forecasts."""
import argparse
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from tables import ANGLE, ROOT, matrix_rows, readout, rows, visibility, write


def actual(row,enabled):
    a,b,c=[float(row[k]) for k in "abc"]
    pos=np.zeros((40,40))
    # Upper launch edge is absent from this scalar adjacency, then dressed explicitly.
    for branch in ((2,3,4,1),(0,5,6,7,1),(1,*range(8,40))):
        for x,y in zip(branch,branch[1:]):
            w={(0,5):b,(4,1):c}.get((x,y),1.)
            pos[x,y]=pos[y,x]=-w
    h=np.kron(pos,np.eye(6))
    for site,contact in enumerate(row["upper"]+row["lower"],2):
        if contact in ("A","B"):
            material,g=(1,2/3) if contact=="A" else (2,1.)
            for z in (0,1):
                i,j=6*site+z,6*site+2*material+z
                h[i,j]=h[j,i]=g
    for material,z in np.ndindex(3,2):
        i,j=2*material+z,12+2*material+(z^int(enabled))
        h[i,j]=h[j,i]=-a
    k=-1j*h
    chain=np.arange(48,240)
    k[chain,chain]=-.25
    launch=np.zeros((240,240),complex)
    launch[0,0]=1
    cov=solve_continuous_lyapunov(k,-launch)
    residual=np.max(abs(k@cov+cov@k.conj().T+launch))
    blocks=cov.reshape(40,6,40,6)
    def port(first,stop):
        return .5*sum(blocks[x,:,x,:] for x in range(first,stop))
    return dict(near=port(8,10),far=port(10,40)),residual


def project(d,phase_cos,phase_sin,sign):
    pointer=np.array([1.,sign*complex(phase_cos,phase_sin)])/np.sqrt(2)
    return np.einsum("a,iajb,b->ij",pointer.conj(),d.reshape(3,2,3,2),pointer)


def main(out,reference):
    out.mkdir(exist_ok=True,parents=True)
    combos,observed,all_mats,proj_mats,checks,comparisons=[],[],[],[],[],[]
    def check(case,name,v,op,limit):
        passes=v<limit if op=="<" else v>limit
        checks.append(dict(case=case,test=name,value=v,relation=op,limit=limit,passed=int(passes)))
    refs={}
    for row in rows(reference/"reference_density.csv"):
        key=(row["route"],row["reference"],row["port"])
        if key not in refs:
            refs[key]=np.zeros((3,3),complex)
        refs[key][int(row["i"]),int(row["j"])]=complex(float(row["real"]),float(row["imag"]))
    fr={(r["route"],r["registration"],r["port"],r["phi"],int(r["outcome"])):r
        for r in rows(reference/"fringe_predictions.csv")}
    summaries={}
    for row in rows(ROOT/"routes.csv"):
        route=row["route"]
        for switch in ("on","off"):
            ports,defect=actual(row,switch=="on")
            check(route+"_"+switch,"Lyapunov_residual",defect,"<",1e-8)
            check(route+"_"+switch,"total_first_click_mass_error",abs(sum(d.trace().real for d in ports.values())-1),"<",1e-8)
            for port,d in ports.items():
                case="_".join((route,switch,port))
                check(case,"minimum_joint_density_eigenvalue",np.linalg.eigvalsh(d).min(),">",-1e-9)
                all_mats.extend(matrix_rows(d,route=route,registration=switch,port=port))
                unread=np.trace(d.reshape(3,2,3,2),axis1=1,axis2=3)
                deph=d.reshape(3,2,3,2).copy()
                deph[:,0,:,1]=0
                deph[:,1,:,0]=0
                deph=deph.reshape(6,6)
                for state_type,rho in (("coherent",d),("z_dephased",deph)):
                    vals=[]
                    for angle,cs,sn in ANGLE:
                        for sign in (1,-1):
                            mat=project(rho,cs,sn,sign)
                            obs=readout(mat)
                            observed.append(dict(route=route,registration=switch,port=port,
                                state=state_type,phi=angle,outcome=sign,**obs))
                            if sign==1:
                                vals.append(obs)
                            if state_type=="coherent":
                                predicted=fr[route,switch,port,angle,sign]
                                err=max(abs(obs[k]-float(predicted[k])) for k in ("mass","s_B","B_plus"))
                                check(case+"_"+angle+"_"+str(sign),"joint_fringe_error",err,"<",1e-8)
                            else:
                                check(case+"_"+angle+"_"+str(sign),"dephased_matrix_error",np.max(abs(mat-unread/2)),"<",1e-9)
                    mvis=visibility([v["mass"] for v in vals])
                    pvis=visibility([v["B_plus"] for v in vals])
                    combos.append(dict(route=route,registration=switch,port=port,state=state_type,
                                       mass_visibility=mvis,Bplus_visibility=pvis))
                    if switch=="off" or state_type=="z_dephased":
                        check(case+"_"+state_type,"null_equatorial_visibility",max(mvis,pvis),"<",1e-9)
                    elif port=="far":
                        summaries[route,"vis"]=pvis
                dplus=refs[route,"ordinary",port]/2
                dminus=refs[route,"pi" if switch=="on" else "ordinary",port]/2
                for label,obs,pred in (("X+",project(d,1,0,1),dplus),("X-",project(d,1,0,-1),dminus),("unread",unread,dplus+dminus)):
                    o,p=readout(obs),readout(pred)
                    proj_mats.extend(matrix_rows(obs,route=route,registration=switch,port=port,outcome=label))
                    comparisons.append(dict(route=route,registration=switch,port=port,outcome=label,
                       observed_mass=o["mass"],predicted_mass=p["mass"],observed_Q_B=o["Q_B"],predicted_Q_B=p["Q_B"],
                       matrix_error=np.max(abs(obs-pred))))
                    check(case+"_"+label,"reference_full_matrix_error",np.max(abs(obs-pred)),"<",1e-8)
                    if port=="far":
                        summaries[route,switch,label]=o
                        if label!="unread":
                            check(case+"_"+label,"branch_mass",o["mass"],">",.02)
                            check(case+"_"+label,"absolute_mass_error",abs(o["mass"]-p["mass"]),"<",1e-8)
                            check(case+"_"+label,"conditional_B_error",abs(o["Q_B"]-p["Q_B"]),"<",1e-7)
    contrasts=[]
    for row in rows(ROOT/"routes.csv"):
        r=row["route"]
        plus=summaries[r,"on","X+"]["Q_B"]; minus=summaries[r,"on","X-"]["Q_B"]
        on=summaries[r,"on","unread"]["Q_B"]; off=summaries[r,"off","unread"]["Q_B"]
        check(r,"X_plus_restore_conditional",abs(plus-off),"<",1e-7)
        contrasts.append(dict(route=r,X_plus=plus,X_minus=minus,X_branch_gap=abs(plus-minus),
            unread_tag_on=on,unread_tag_off=off,unread_shift=abs(on-off),positive_B_visibility=summaries[r,"vis"]))
    for col,limit in (("X_branch_gap",.02),("positive_B_visibility",.02),("unread_shift",.01)):
        check("substantive",col,max(v[col] for v in contrasts),">",limit)
    for name,data in (("full_z_density",all_mats),("projected_density",proj_mats),("readouts",comparisons),
                      ("angle_readings",observed),("visibilities",combos),("rival_contrasts",contrasts),("checks",checks)):
        write(out,name+".csv",data)
    plt.rcParams["svg.hashsalt"]="T18"
    fig,(ax,bx)=plt.subplots(1,2,figsize=(8.2,3.6),layout="constrained")
    colors=("#177784","#be5b2b")
    ticks=np.arange(3)
    for j,d in enumerate(contrasts):
        r=d["route"]
        ax.bar(ticks+(j-.5)*.32,[d["X_plus"],d["X_minus"],d["unread_tag_on"]],.32,label=r,color=colors[j])
        vals=[v["B_plus"] for v in observed if (v["route"],v["registration"],v["port"],v["state"],v["outcome"])==(r,"on","far","coherent",1)]
        bx.plot(np.arange(5),[*vals,vals[0]],"o-",color=colors[j],label=r)
    ax.axhline(0,color="black",lw=.6)
    ax.set(xticks=ticks,xticklabels=["X+","X−","Unread"],ylabel="Conditional signed B reading",title="Far-click ensembles")
    bx.set(xticks=range(5),xticklabels=["0","π/2","π","3π/2","2π"],xlabel="Pointer analyzer phase (radians)",
           ylabel="Joint probability per launch",title="Far, pointer +, B analyzer +")
    ax.legend()
    fig.savefig(out/"T18.svg",metadata={"Date":None})
    plt.close(fig)
    print(sum(c["passed"] for c in checks),"/",len(checks),"criteria passed")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=ROOT)
    ap.add_argument("--reference",type=Path,default=ROOT)
    args=ap.parse_args()
    main(args.out,args.reference)
