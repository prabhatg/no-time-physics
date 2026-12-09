"""Predict equilibrium and finite ordered contacts from local motif weights.

Path marks propagate by a tilted transition matrix (first moment or Fourier
mark), with finite recorder counters as additional states. No measurement code
is imported here.
"""
import cmath
import itertools
import json
import math
from collections import defaultdict
from pathlib import Path

S = json.loads(Path('protocol.json').read_text())
M = json.loads(Path('calibration.json').read_text())
N = 4
delta = -math.log(M['monomer_hot_fraction']/(1-M['monomer_hot_fraction']))
J = math.log(M['dimer_odds_ratio'])/2
d = M['monomer_mark_1_at_F0']-M['monomer_mark_0_at_F0']
a = M['monomer_mark_0_at_F0']
c0 = M['monomer_mark_0_at_F1']-a
c1 = M['monomer_mark_1_at_F1']-a-d
w = M['mixed_dimer_mark_at_F0']-2*a-d
gain = M['pinned_A_excess_cycles']/d
states = list(itertools.product((0,1), repeat=N))

def motifs(s):
    walls = [x!=y for x,y in zip(s,s[1:])]
    return sum(s), sum(walls), sum(x and y for x,y in zip(walls,walls[1:]))

def characteristics(s, f, k):
    n,u,v = motifs(s)
    rest = N*a+d*n+w*u
    compliance = N*c0+(c1-c0)*n
    length = rest+f*compliance
    g = delta*n+J*u+k*v-f*rest-f*f*compliance/2
    A = M['pinned_A_excess_cycles']*n/N
    B = gain*(length/N-a-f*c0)
    return g,length,A,B

def dist(f,b,k):
    # Site transfer: append a cell with a one-cell factor, one interface
    # factor and an optional consecutive-interface factor.
    front = {():1.}
    for _ in range(N):
        after={}
        for s,wt in front.items():
            for z in (0,1):
                iz = bool(s and s[-1]!=z)
                v = len(s)>1 and iz and s[-2]!=s[-1]
                e = delta*z-f*(a+d*z)-f*f*(c1 if z else c0)/2
                e += (J-f*w)*iz+k*v
                after[s+(z,)]=wt*math.exp(-b*e)
        front=after
    tot=sum(front.values())
    return {s:p/tot for s,p in front.items()}

def score(case, rival=False):
    metric=S['metric']
    f=case['force']
    b=case['beta']
    k=.75 if rival and S['batch']==151 else 0.
    p0=dist(f,b,k)
    if S['batch']==151:
        def average(fn): return sum(p*fn(s) for s,p in p0.items())
        if metric=='ramsey': return average(lambda s:math.cos(2*math.pi*case['gate']*characteristics(s,f,k)[2]))
        if metric=='split': return average(lambda s:case['gate']*(characteristics(s,f,k)[3]-characteristics(s,f,k)[2]))
        if metric=='span': return average(lambda s:characteristics(s,f,k)[1])
        if metric=='capacity':
            mu=average(lambda s:characteristics(s,f,k)[0])
            return b*b*average(lambda s:(characteristics(s,f,k)[0]-mu)**2)
        return average(lambda s:motifs(s)[2]/(N-2))
    anneal = rival and S['batch']==152
    mobility=[(1.,1.)] if S['batch']==152 else ([(M['mean_open'],1.)] if rival else [(x,.5) for x in M['marked_mobilities']])
    result=0.
    for m,mix in mobility:
        # (microstate, number of flips) -> population, weighted first
        # moment or complex phase. The record-independent drift is additive.
        pop={(s,0):(p,p+0j if metric=='fringe' else 0.) for s,p in p0.items()}
        previous=f
        for site,force in case['contacts']:
            nxt=defaultdict(lambda:[0.,0j])
            eq=dist(force,b,k) if anneal else {}
            for (s,count),(prob,mark) in pop.items():
                gs,ls,As,Bs=characteristics(s,force,k)
                prev=characteristics(s,previous,k)[0]
                flipped=list(s); flipped[site]=1-flipped[site]; flipped=tuple(flipped)
                gf=characteristics(flipped,force,k)[0]
                pf=m/(1+math.exp(b*(gf-gs)))
                destinations=eq.items() if anneal else ((flipped,pf),(s,1-pf))
                for t,pt in destinations:
                    gt,lt,At,Bt=characteristics(t,force,k)
                    flips=sum(x!=y for x,y in zip(s,t))
                    v=nxt[t,count+flips]
                    v[0]+=prob*pt
                    inc={'clock':At,'clocksplit':Bt-At,'work':gs-prev,'heat':gs-gt}.get(metric,0.)
                    new=mark*cmath.exp(2j*math.pi*At) if metric=='fringe' else mark+prob*inc
                    v[1]+=pt*new
            pop=nxt; previous=force
        for (s,count),(p,mark) in pop.items():
            if metric=='remanence': val=p*characteristics(s,previous,k)[1]
            elif metric=='no_flip': val=p*(count==0)
            elif metric=='overflow': val=p*(count>case['budget'])
            elif metric=='wall': val=p*(motifs(s)[1]>0 and count>=2)
            else: val=mark.real
            result+=mix*val
    return result

if __name__=='__main__':
    rows=[{'case':c['name'],'candidate':score(c),'rival':score(c,True)} for c in S['cases']]
    Path('forecasts.json').write_text(json.dumps(rows,indent=2)+'\n')
