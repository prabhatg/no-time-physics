"""Two finite contact queues, mechanically coupled only through their shared bond."""
import math
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

def words(n,m):
    for idx in combinations(range(n+m),n):
        idx=set(idx)
        yield ''.join('A' if i in idx else 'B' for i in range(n+m))

def orders(n,m,choice):
    if choice=='all': return list(words(n,m))
    return ['A'*n+'B'*m if choice=='earlyA' else 'B'*m+'A'*n]

def inspect_word(word,c):
    """A local interlock reads the counts stored at each port on contact.
    The return uses an independently geared mechanical tooth counter and a
    two-state phase pickup. Stroke per contact is in calibration units.
    No wall-clock arguments or evolution between contacts are present."""
    a=b=links=0
    meter=F(); spin=1+0j
    reserve=c['repair']
    trace=[]
    k=F(c['k']); excess=F(c['d']) if c['shared'] else F()
    for symbol in word:
        if symbol=='A':
            delta=1+k*b
            angular=delta
            a+=1
        else:
            delta=1+k*a
            angular=delta+excess*a
            links+=a if c['shared'] else 0
            if c['feedback']:
                used=min(a,reserve)
                angular-=excess*used
                reserve-=used
            b+=1
        meter+=delta
        spin*=complex(math.cos(float(angular)/12),math.sin(float(angular)/12))
        trace.append([symbol,a,b,links,reserve])
    # All registered trajectories lie inside the unwrapped readout window.
    phase=math.atan2(spin.imag,spin.real)*12
    return a,b,links,reserve,float(meter),phase,trace

def invlaw(n,m):
    # Polynomial recurrence for inversion multiplicities. An appended B adds
    # one new A-before-B pair for each preceding A.
    polys={(0,0):Counter({0:1})}
    for i in range(n+1):
        for j in range(m+1):
            if i+j==0:continue
            z=Counter()
            if i:z+=polys[i-1,j]
            if j:z+=Counter({l+i:v for l,v in polys[i,j-1].items()})
            polys[i,j]=z
    return polys[n,m]

def gap(f): return max(f.values())-min(f.values())

def observe(k,c):
    runs=orders(c['n'],c['m'],c['order'])
    vals=[]; extra=[]
    for w in runs:
        a,b,l,credit,meter,spin,trace=inspect_word(w,c)
        if k=='T430': val=spin-meter
        if k=='T431': val=spin-meter
        if k=='T432': val=spin-meter
        if k in ('G493','G494'):
            initial=l
            if k=='G494':
                # One physical release pin frees one locked contact, costs a separate token.
                for _ in range(c['reset_requests']):
                    if l and credit: l-=1;credit-=1
            # Ceramic guide plus l identical inserts, each an independently
            # marked element in series. Each sees the same test force.
            p=float(F(c['load']))
            span=2+p/10
            for _ in range(l):span+=.08+p/40
            val=span if k=='G493' else c['reset_requests']-(initial-l)
        vals.append(val);extra.append([w,trace,credit])
    if k=='T432':
        mean=sum(vals)/len(vals)
        z=sum((v-mean)**2 for v in vals)/len(vals)
    else: z=sum(vals)/len(vals)
    return z,extra

def forecast(k,c,rival):
    n,m=c['n'],c['m']; d=float(F(c['d'])) if c['shared'] else 0
    h=invlaw(n,m) if c['order']=='all' else Counter({n*m if c['order']=='earlyA' else 0:1})
    total=sum(h.values())
    if k=='T430':return 0 if rival else sum(d*j*w for j,w in h.items())/total
    if k=='T431':
        if rival:return 0.
        return sum(d*max(0,j-c['repair'])*w for j,w in h.items())/total
    if k=='T432':return 0 if rival else d*d*n*m*(n+m+1)/12
    if k=='G493':
        p=float(F(c['load']))
        return 2+p/10+(0 if rival or not c['shared'] else sum(j*w for j,w in h.items())/total)*(.08+p/40)
    if k=='G494':
        return sum((c['reset_requests']-min(c['reset_requests'],j if c['shared'] else 0,10**6 if rival else c['repair']))*w for j,w in h.items())/total
    raise ValueError(k)
