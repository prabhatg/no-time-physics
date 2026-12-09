"""Forward propagation of binned counting statistics. No evaluator imports."""
from collections import defaultdict
from math import exp, log, cos
from itertools import combinations


def states(n):
    return [tuple(int(i in pair) for i in range(n)) for pair in combinations(range(n), 2)]


def energy(state, field, c):
    bonds = sum(a*b for a,b in zip(state,state[1:]))
    moment = sum(a*b for a,b in zip(state,c['profile']))
    return c['repulsion']*bonds + field*moment  # integer, in units E/10


def transition(state, bond, field, c, law):
    if state[bond] == state[bond+1]:
        return [(state, 1., 0)]
    nxt = list(state)
    nxt[bond], nxt[bond+1] = nxt[bond+1], nxt[bond]
    nxt = tuple(nxt)
    delta = (energy(nxt,field,c)-energy(state,field,c))/10
    q = c['neutral_jumps']/c['neutral_trials']
    ratio = exp(-c['beta']*delta)
    p = q*min(1.,ratio) if law=='metropolis' else 2*q*ratio/(1+ratio)
    if law=='spectator':
        flank = (state[bond-1] if bond else 0)+(state[bond+2] if bond+2<len(state) else 0)
        p *= c['flanked_jumps']/c['neutral_jumps'] if flank else 1
    return [(state,1-p,0), (nxt,p,state[bond]-state[bond+1])]


def advance(c, law):
    base = states(len(c['profile']))
    weights = [exp(-c['beta']*energy(s,0,c)/10) for s in base]
    z = sum(weights)
    population = {(s,sum(s[:2]),-1,-1,0,0,0,0):p/z for s,p in zip(base,weights)}
    for j,(bond,fld) in enumerate(zip(c['bonds'], c['fields'])):
        new = defaultdict(float)
        for (s,start_left,bit,seen,prev,ticks,w,angle),mass in population.items():
            possibilities = [(bit,seen,1.)]
            if c['feedback'] and j==2:
                truth = s[1]
                e = c['error']
                possibilities = [(truth,truth,1-e),(1-truth,truth,e)]
            for m,t,pm in possibilities:
                field = -fld if m==0 else fld
                w1 = w+energy(s,field,c)-energy(s,prev,c)
                for dest,p,sign in transition(s,bond,field,c,law):
                    key=(dest,start_left,m,t,field,ticks+abs(sign),w1,angle+sign*c['kicks'][bond])
                    new[key]+=mass*pm*p
        population = new
    final=defaultdict(float)
    for (s,st,m,t,f,n,w,ang),p in population.items():
        final[(s,st,m,t,n,w+energy(s,0,c)-energy(s,f,c),ang)]+=p
    out=defaultdict(float)
    pm=defaultdict(float)
    for (_,_,m,_,_,_,_),p in final.items():
        pm[m]+=p
    for (s,st,m,t,n,wi,ang),p in final.items():
        work=wi/10
        i=log(((1-c['error']) if m==t else c['error'])/pm[m]) if m>=0 else 0.
        ret=sum(s[:2])==st
        writes=n+int(m>=0)
        paid=ret and writes<c['budget']
        length=sum(c['rests'])+sum(x*y/k for x,y,k in zip(s,c['loads'],c['springs']))
        phase=ang*c['phase_unit']
        per=dict(ticks=n, current=ang, phase=cos(phase), common=cos(c['phase_unit']*n),
                 relaxation=s[-1], rod=length, work=work, expwork=exp(-c['beta']*work),
                 corrected=exp(-c['beta']*work-i), info=i, return_mass=float(ret),
                 funded=float(paid), exhausted=float(ret and not paid), missed=float(not ret),
                 recorder=c['token']*(min(writes,c['budget'])+int(paid)),
                 dissip=c['beta']*work, probability=1.0, clock_paid=(n if paid else 0.),
                 phase_paid=(cos(phase) if paid else 0.),
                 rod_paid=(length if paid else 0.), work_paid=(work if paid else 0.),
                 conditional_identity_num=(exp(-c['beta']*work) if paid else 0.))
        for name,value in per.items():
            out[name]+=p*value
    pfinal=defaultdict(float)
    for (s,_,_,_,_,_,_),p in final.items():
        pfinal[s]+=p
    out['heat']=sum(p*energy(s,0,c)/10 for s,p in pfinal.items())-sum(p/z*energy(s,0,c)/10 for s,p in zip(base,weights))-out['work']
    ds=sum(p/z*log(p/z) for p in weights)-sum(p*log(p) for p in pfinal.values())
    out['entropy']=ds-c['beta']*out['heat']
    out['memory_entropy']=-sum(p*log(p) for p in pm.values())
    return dict(out)
