import itertools
import json
from pathlib import Path
import numpy as np
from collision import census, geometry, one_label, mask_law, write_csv

study=json.loads(Path("design.json").read_text())
cfg=json.loads(Path("inputs.json").read_text())
mechanics=study["id"]=="G181"


def conditions():
    for route,layout in cfg["layouts"].items():
        for end in cfg["horizons"]:
            yield route,layout,end,*geometry(layout,end)


def read_collectors(v, weights, rival=False, boost=False):
    E=1/np.sqrt(1-v*v); P=v*E; M=cfg["collector_rest_mass"]
    if rival:
        P=np.array([weights@P])
        E=np.sqrt(1+P*P)
        weights=np.ones(1)
    if boost:
        speed=P/(M+E)
        heat=(M/np.sqrt(1-speed**2)+(E-speed*P)/np.sqrt(1-speed**2))-M-1
    else:
        heat=np.sqrt((M+E)**2-P**2)-M-1
    return {"impulse":float(weights@P),"heat":float(weights@heat)}


def in_arc(layout,v,end):
    # Measurements take place on one prescribed laboratory slice, with a stationary half-ring collector.
    from fractions import Fraction as F
    L=F(layout["length"]); a=map(F,layout["positions"]); w=map(F,layout["velocities"])
    return np.array([int((x+b*end)%L < L/2) for x,b in zip(a,w)])


def readings(dist, arc):
    n=len(arc)
    marg=np.zeros(n); hist=np.zeros(sum(arc)+1)
    for bits,weight in dist.items():
        occupied=np.array([(bits>>i)&1 for i in range(n)])
        marg+=weight*occupied
        hist[int(occupied@arc)]+=weight
    mean=float(np.arange(len(hist))@hist)
    variance=float((np.arange(len(hist))-mean)**2@hist)
    indep=float((marg*(1-marg))@arc)
    return {"heat_mean":mean,"heat_variance":variance}, {"heat_mean":mean,"heat_variance":indep},hist


def moment_reference(events,arc):
    """Second-moment propagation uses only 6x6 tensors, without enumerating a heat configuration."""
    n=len(arc); p=cfg["true_reflection"]; mu=np.zeros(n); mu[cfg["hot_tags"]]=1
    second=np.outer(mu,mu)
    for _,kind,i,j in events:
        if kind=="collision":
            permutation=np.arange(n); permutation[i],permutation[j]=j,i
            mu=(1-p)*mu+p*mu[permutation]
            second=(1-p)*second+p*second[np.ix_(permutation,permutation)]
    mean=float(mu@arc)
    return {"heat_mean":mean,"heat_variance":float(arc@second@arc-mean**2)}


def freeze():
    result={}; p=census()
    for route,layout,end,v,events in conditions():
        if mechanics:
            weights=one_label(v,events,p)
            predicted=read_collectors(v,weights); rival=read_collectors(v,weights,rival=True)
        else:
            dist,_=mask_law(v,events,p,cfg["hot_tags"])
            predicted,rival,_=readings(dist,in_arc(layout,v,end))
        result[f"{route}-{end}"]={"local":predicted,"rival":rival}
    Path("predictions.json").write_text(json.dumps(result,indent=1,sort_keys=True)+"\n")


def score():
    frozen=json.loads(Path("predictions.json").read_text()); scores=[]; raw=[]; reference=[]; mc_diff=[]; parity=[]
    for ci,(route,layout,end,v,events) in enumerate(conditions()):
        p=cfg["true_reflection"]; n=len(v); arc=in_arc(layout,v,end)
        if mechanics:
            weights=[]
            # Backward detector response for each terminal ray; input tag is on ray zero.
            for j in range(n):
                h=np.eye(n)[j]
                for _,kind,a,b in reversed(events):
                    if kind=="collision":
                        old=h.copy()
                        h[a]+=(old[b]-old[a])*p
                        h[b]+=(old[a]-old[b])*p
                weights.append(h[0])
            weights=np.array(weights); observed=read_collectors(v,weights,boost=True)
            other=read_collectors(v,one_label(v,events,p))
            reference.extend([route,end,i,float(weight)] for i,weight in enumerate(weights))
        else:
            observed=moment_reference(events,arc)
            dist,_=mask_law(v,events,p,cfg["hot_tags"])
            other,_,hist=readings(dist,arc)
            reference.extend([route,end,k,float(w)] for k,w in enumerate(hist))
        parity.append(max(abs(other[k]-observed[k]) for k in observed))
        # Independent marker simulation, executed in eight complete launch blocks.
        blocks=[]
        for block in range(cfg["blocks"]):
            rng=np.random.Generator(np.random.PCG64(3718100+ci*100+block))
            size=cfg["block_launches"]; labels=np.broadcast_to(np.arange(n),(size,n)).copy()
            for _,kind,i,j in events:
                if kind=="collision":
                    swaps=rng.random(size)<p
                    old=labels[swaps,i].copy()
                    labels[swaps,i]=labels[swaps,j]
                    labels[swaps,j]=old
            if mechanics:
                bins=np.argmax(labels==0,axis=1)
                counts=np.bincount(bins,minlength=n)
                vals=read_collectors(v,counts/size,boost=True)
            else:
                bins=np.isin(labels,cfg["hot_tags"])@arc
                counts=np.bincount(bins,minlength=sum(arc)+1)
                vals={"heat_mean":float(bins.mean()),"heat_variance":float(bins.var())}
            for k,ct in enumerate(counts): raw.append([route,end,block+1,k,int(ct)])
            blocks.append(vals)
        for name,z in observed.items():
            estimates=np.array([row[name] for row in blocks])
            mc_diff.append(abs(estimates.mean()-z))
            for model,pred in frozen[f"{route}-{end}"].items():
                e=abs(pred[name]-z); limit=cfg["transport_abs_tolerance"]
                scores.append([route,end,name,model,pred[name],z,e,int(e<=limit),float(estimates.mean()),float(estimates.std(ddof=1)/np.sqrt(len(estimates)))])
    write_csv("observations.csv",["route","deadline","observable","model","predicted","observed","absolute_error","pass","MC_reading","MC_block_SE"],scores)
    bins="terminal_ray" if mechanics else "heat_packet_count_in_arc"
    write_csv("raw-blocks.csv",["route","deadline","block",bins,"launches"],raw)
    write_csv("raw-moments.csv",["route","deadline",bins,"reference_probability"],reference)
    out={"p":census(),"mc_max_unconditional_error":float(max(mc_diff)),"matrix_parity":float(max(parity))}
    for model,key in [("local","primary"),("rival","rival")]:
        ss=[s for s in scores if s[3]==model]
        worst=max(ss,key=lambda s:s[6]); out[key+"_worst"]=[*worst[:3],worst[6]]
        out[key+"_fails"]=sum(1-s[7] for s in ss); out[key+"_count"]=len(ss)
    out["max_error"]=out["primary_worst"][-1]
    return out
