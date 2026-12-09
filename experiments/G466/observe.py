"""Independent hidden evaluator: stress balance then explicit path tree.

This file does not import the transfer predictor or the calibration table.
The microscopic specimen and detector coefficients are the synthetic input.
"""
import json
import math
from pathlib import Path
from collections import defaultdict
P=json.loads(Path('protocol.json').read_text())
U=json.loads(Path('specimen.json').read_text())
N=len(U['domain_labels'])
def specimen(mask,force):
    bits=[(mask>>i)&1 for i in range(N)]
    walls=[int(i>0 and bits[i-1]!=z) for i,z in enumerate(bits)]
    # Static balance at each internal junction implies equal tensile stress.
    # Each right-hand domain contains the excess length of its left interface.
    es=[1+.25*z+.07*y for z,y in zip(bits,walls)]
    ks=[1/(.16 if z else .1) for z in bits]
    x=[l+force/k for l,k in zip(es,ks)]
    strain=sum(k*(y-l)**2/2 for y,k,l in zip(x,ks,es))
    internal=.32*sum(bits)+.60*sum(walls)+strain
    span=sum(x)
    clockA=sum(.375*z for z in bits)/N
    # Unit inertia and one reference cycle per gate, torsional stiffness in
    # radians^2 per reference interval^2. The optical analyzer counts cycles.
    torsion=(2*math.pi)**2*(1+1.5*((span-N*(1+.1*force))/N))**2
    clockB=math.sqrt(torsion)/(2*math.pi)-1
    return internal,span,clockA,clockB,walls

def bench(case):
    f0,beta=case['force'],case['beta']
    metric=P['metric']
    cached={(s,f):specimen(s,f) for f in {f0,*[f for i,f in case.get('contacts',[])]} for s in range(1<<N)}
    def equilibrium(f,b):
        wt=[math.exp(-b*(cached[i,f][0]-f*cached[i,f][1])) for i in range(1<<N)]
        z=math.fsum(wt)
        return [e/z for e in wt]
    initial=equilibrium(f0,beta)
    if P['batch']==151:
        def enthalpy(s):
            e,l,*_=cached[s,f0]
            return e-f0*l
        if metric=='capacity':
            h=1e-5; t=1/beta
            def mean_at(t1):
                return math.fsum(q*enthalpy(s) for s,q in enumerate(equilibrium(f0,1/t1)))
            ans=(mean_at(t+h)-mean_at(t-h))/(2*h)
        else:
            ans=0
            for s,p in enumerate(initial):
                _e,l,A,B,walls=cached[s,f0]
                marks={'ramsey':math.cos(2*math.pi*case['gate']*A),'split':case['gate']*(B-A),'span':l,'wallpair':sum(i*j for i,j in zip(walls,walls[1:]))/(N-2)}
                ans+=p*marks[metric]
        return ans,{'issued_mass':1.,'returned_mass':1.,'exhausted_mass':0.,'missed_mass':0.,'terminal_paths':len(initial)}
    leaves=[]; rec=defaultdict(float); nodes=0
    def follow(idx,s,f,flips,A,B,work,heat,q,mob):
        nonlocal nodes
        if idx==len(case['contacts']):
            nodes+=1
            walls=cached[s,f][4]; span=cached[s,f][1]
            marks={'clock':A,'clocksplit':B-A,'work':work,'heat':heat,'remanence':span,'no_flip':flips==0,
                   'fringe':math.cos(2*math.pi*A),'overflow':flips>case['budget'],'wall':any(walls) and flips>=2}
            leaves.append(q*marks[metric])
            # Primary physical readout has a dedicated terminal channel. A
            # second, finite flip logger can exhaust. Count each issued path.
            rec['returned_mass' if flips<=case['budget'] else 'exhausted_mass']+=q
            return
        site,newf=case['contacts'][idx]
        e0,l0,*_=cached[s,f]
        e1,l1,*_=cached[s,newf]
        work-=.5*(newf-f)*(l0+l1)
        lo=s&~(1<<site); hi=lo|(1<<site)
        def weight(t):
            u,x,*rest=cached[t,newf]
            return math.exp(-beta*(u-newf*x))
        ph=weight(hi)/(weight(hi)+weight(lo))
        for t,pt in ((lo,mob*(1-ph)+(1-mob)*(s==lo)),(hi,mob*ph+(1-mob)*(s==hi))):
            e2,l2,a,bb,_=cached[t,newf]
            release=e1-e2+newf*(l2-l1)
            follow(idx+1,t,newf,flips+(s!=t),A+a,B+bb,work,heat+release,q*pt,mob)
    mobilities=[1.] if P['batch']==152 else [.2,.9]
    for s,p in enumerate(initial):
        for m in mobilities: follow(0,s,f0,0,0.,0.,0.,0.,p/len(mobilities),m)
    return math.fsum(leaves),{'issued_mass':1.,'returned_mass':rec['returned_mass'],'exhausted_mass':rec['exhausted_mass'],'missed_mass':0.,'terminal_paths':nodes}

if __name__=='__main__':
    rows=[dict(case=c['name'],measured=ans,**ledger) for c in P['cases'] for ans,ledger in [bench(c)]]
    Path('measurements.json').write_text(json.dumps(rows,indent=2)+'\n')
