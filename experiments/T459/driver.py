"""Exact event-race predictions and an independent labeled-mode apparatus."""
import collections
import csv
import functools
import json
import math
import sys
from pathlib import Path

P=json.loads(Path('protocol.json').read_text())
M=json.loads(Path('calibration.json').read_text())
# An independent force gauge read the extension at two pinned recoil populations.
K0=1/(M['unit_load_empty']-M['unloaded_empty'])
K1=1/(M['unit_load_one']-M['unloaded_one'])-K0
D=M['unloaded_one']-M['unloaded_empty']
# Directional microscopic transition rate from a single prepared mode triple.
K=M['single_triple_rate']

def counts(c,j):
    return c['h']-j,c['c']+j,c['m']+j

def degeneracy(c,j):
    return math.prod(math.comb(n,x) for n,x in zip(c['sizes'],counts(c,j)))

def gate_rate(c,z,rival):
    if P['batch']!=173 or rival: return c['gamma']
    return c['gamma']*z/c['fuel']

def conduct(c,j,rival):
    if P['batch']<172:return 1.
    if P['batch']==172 and rival:return M['single_edge_transmission_ratio']**min(1,max(0,c['c']+j))
    # The transition state is the edge after j net forward events; tagging
    # an additional cold excitation increases its activation barrier.
    return M['single_edge_transmission_ratio']**(c['c']+j)

def rates(c,j,z,rival):
    h,cold,mech=counts(c,j)
    H,C,S=c['sizes']
    f=h*(C-cold)*(S-mech); b=(H-h)*cold*mech
    if P['batch']==171 and rival:
        f=int(f>0)*c['h']*(C-c['c'])*(S-c['m'])
        b=int(b>0)*(H-c['h'])*c['c']*c['m']
    return (K*f*conduct(c,j,rival), K*b*conduct(c,j-1,rival),gate_rate(c,z,rival),c['watch'])

def microscope(c,j,z):
    # Sample the representative occupation bitstring. Exchangeability of
    # modes within each bank makes every labeling equivalent. Explicitly
    # count unoccupied destination triples and accumulate individual rates.
    full=[[i<n for i in range(size)] for size,n in zip(c['sizes'],counts(c,j))]
    f=b=0.
    for x in full[0]:
        for y in full[1]:
            for w in full[2]:
                if x and not y and not w:
                    f+=.20*(.56**sum(full[1]) if P['batch']>=172 else 1.)
                elif not x and y and w:
                    b+=.20*(.56**(sum(full[1])-1) if P['batch']>=172 else 1.)
    g=sum(c['gamma']/c['fuel'] for _ in range(z)) if P['batch']==173 else c['gamma']
    return (f,b,g,c['watch'])

# State = net forward transfers, transfer count, gate count, fuel, sign of
# previous event, ever F before first gate, ever F immediately followed by R.
def start(c):return (0,0,0,c['fuel'],0,False,False)
def move(c,state,kind):
    j,k,t,z,prev,early,pair=state
    write=(kind==2 or (kind<2 and c['write']))
    zz=z-int(write) if P['batch']==173 else z
    if kind==3:return state,'missed'
    if kind==2:
        u=(j,k,t+1,zz,0,early,pair)
        if t+1==c['gates']:return u,'returned'
    else:
        step=1 if kind==0 else -1
        u=(j+step,k+1,t,zz,step,early or (step==1 and t==0),pair or (step==-1 and prev==1))
        if k+1>c['cap']:return u,'exhausted'
    if P['batch']==173 and zz==0:return u,'exhausted'
    return u,''

def controlled_length(c,m,observed):
    if not observed:return M['unloaded_empty']+D*m+c['load']/(K0+K1*m)
    # Solve tensile balance for parallel springs attached to one movable tip.
    rest=2.4+.09*m
    left,right=rest-4,rest+4
    for _ in range(55):
        x=(left+right)/2
        restoring=sum(v*(x-rest) for v in [2.5]+[.7]*m)
        if restoring<c['load']:left=x
        else:right=x
    return (left+right)/2

def terminal(c,u,status,obs=False):
    j,k,t,z,prev,early,pair=u
    f=(k+j)//2
    ok=status=='returned'
    metric=P['metric']
    if metric=='count': return f*ok
    if metric=='early':return float(early and ok)
    if metric=='length':return controlled_length(c,c['m']+j,obs)*ok
    if metric=='entropy':
        if obs:
            def multiplicity(v):
                import itertools
                return math.prod(sum(1 for s in itertools.combinations(range(n),x)) for n,x in zip(c['sizes'],counts(c,v)))
            return math.log(multiplicity(j)/multiplicity(0))*ok
        return (math.log(degeneracy(c,j))-math.log(degeneracy(c,0)))*ok
    if metric=='closed':return float(k>=2 and j==0 and ok)
    if metric=='pair':return float(pair and ok)
    if metric=='pause':return float(k==0 and ok)
    if metric=='reciprocity':
        # Conditional null. On the pumped positive control, bath affinity
        # adds a specified chemical log-rate increment per net transfer.
        if not obs:return c['affinity']*j*ok
        sign=1 if j>=0 else -1
        accum=0.
        for v in range(min(0,j),max(0,j)):
            fwd=microscope(c,v,z)[0]*math.exp(c['affinity']/2)
            rev=microscope(c,v+1,z)[1]*math.exp(-c['affinity']/2)
            accum+=math.log(fwd/rev)
        return (sign*accum-math.log(degeneracy(c,j)/degeneracy(c,0)))*ok
    if metric=='success':return float(ok)
    if metric=='detectorheat':return .3*(c['fuel']-z)
    if metric=='lostkick':return abs(j)*int(not ok)
    return 0.

def evaluator(c,rival=False,observed=False):
    # Outputs: primary per issued mass; all three status probabilities.
    if c['fuel']==0 and P['batch']==173:return (0.,0.,0.,1.)
    time_metric=P['metric']=='waiting'
    # Predictor solves backward first-step renewal equations. The apparatus
    # propagates probability/holding-time moments forwards from the initial
    # state. Declared terms use distinct kinetic calculations as above.
    def intensity(st):
        j,_,_,z,*_=st
        f,b,g,w=microscope(c,j,z) if observed else rates(c,j,z,rival)
        return tuple(c.get("scale",1.)*x for x in (f*math.exp(c['affinity']/2),b*math.exp(-c['affinity']/2),g,w))
    names={'returned':1,'missed':2,'exhausted':3}
    if not observed:
        @functools.lru_cache(None)
        def solve(s):
            intens=intensity(s); total=sum(intens)
            out=[1/total if time_metric else 0.,0.,0.,0.]
            for kind,rate in enumerate(intens):
                if not rate:continue
                u,status=move(c,s,kind)
                if status:
                    vals=[terminal(c,u,status),0.,0.,0.];vals[names[status]]=1.
                else:vals=solve(u)
                for i,v in enumerate(vals):out[i]+=rate/total*v
            return tuple(out)
        return solve(start(c))
    front={start(c):1.}
    answer=[0.]*4
    while front:
        after=collections.defaultdict(float)
        for s,weight in front.items():
            intens=intensity(s);total=math.fsum(intens)
            if time_metric:answer[0]+=weight/total
            for kind,rate in enumerate(intens):
                if not rate:continue
                mass=weight*(rate/total)
                u,status=move(c,s,kind)
                if status:
                    answer[0]+=mass*terminal(c,u,status,True)
                    answer[names[status]]+=mass
                else:after[u]+=mass
        front=after
    return tuple(answer)

if __name__=='__main__':
    forecast=sys.argv[1]=='forecast'
    target='forecast.csv' if forecast else 'readings.csv'
    with open(target,'w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['case','candidate','rival'] if forecast else ['case','observed','returned','missed','exhausted'])
        for case in P['cases']:
            if forecast:writer.writerow([case['name'],evaluator(case)[0],evaluator(case,True)[0]])
            else:writer.writerow([case['name'],*evaluator(case,observed=True)])
