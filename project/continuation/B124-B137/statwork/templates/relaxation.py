"""Additional T364 prospective test: right-site response over fixed-field sweeps."""
from collections import defaultdict
import csv
from math import exp
from predict import energy,states,transition
from evaluator import enumerate_paths

def ideal_dist(c,field):
    micro=states(len(c['profile']))
    weights=[exp(-c['beta']*energy(s,field,c)/10) for s in micro]
    total=sum(weights)
    return dict(zip(micro,[x/total for x in weights]))

def profile(c,law):
    field=c['relax_field']
    prob=ideal_dist(c,0)
    data=[sum(p*s[-1] for s,p in prob.items())]
    for _ in range(512):
        for bond in (0,1,2):
            nxt=defaultdict(float)
            for s,prior in prob.items():
                for t,p,_ in transition(s,bond,field,c,law):
                    nxt[t]+=prior*p
            prob=nxt
        data.append(sum(p*s[-1] for s,p in prob.items()))
    return data

def observed(c):
    # Condition path-enumerated one-sweep kernels on each of the six initial
    # masks. No tuple transition routine or Gibbs-weight helper is used.
    field=c['relax_field']
    one=dict(c,fields=[field]*3,bonds=[0,1,2],feedback=False)
    rows=enumerate_paths(one)
    init=defaultdict(float)
    kernel=defaultdict(float)
    for row in rows:
        i,j=row['initial'],row['final']
        init[i]+=row['mass']
        kernel[i,j]+=row['mass']
    for i,j in list(kernel):kernel[i,j]/=init[i]
    prob=init
    data=[]
    for _ in range(513):
        data.append(sum(p for i,p in prob.items() if i&8))
        prob={j:sum(prob[i]*kernel.get((i,j),0.) for i in prob) for j in init}
    return data

def scores(c,candidate,rival):
    y=observed(c)
    predicted=profile(c,candidate)
    other=profile(c,rival)
    eq=sum(s[-1]*p for s,p in ideal_dist(c,c['relax_field']).items())
    def half(seq):
        if abs(seq[0]-eq)<1e-12:return 0
        return next((t for t,p in enumerate(seq) if abs(p-eq)<=.5*abs(seq[0]-eq)),None)
    rows=[dict(case=c['label'],sweep=i,right_population=y[i],candidate=predicted[i],rival=other[i],
               gibbs_population=eq,half_response_sweeps=half(y),rival_half_sweeps=half(other)) for i in (0,1,2,4,8,16,32,64,128,256,512)]
    return rows,max(abs(a-b) for a,b in zip(predicted,y)),abs(y[-1]-eq)
