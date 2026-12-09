"""Threshold transport in a finite battery-backed two-route link."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from functools import lru_cache

def orderings(n,m):
    for aa in combinations(range(n+m),n):
        aa=set(aa)
        yield ''.join('A' if i in aa else 'B' for i in range(n+m))

def source(kind,c):
    if c['order']=='all':return orderings(c['n'],c['m'])
    n,m=c['n'],c['m']
    return ['A'*n+'B'*m] if c['order']=='earlyA' else ['B'*m+'A'*n]

def instrument(k,c,w):
    # Each local request either spends one stored energy packet to move
    # a route carrier, or trips a passive empty-reserve flag. Each route's
    # last hop returns its own latch to the anchor, without a timed deadline.
    cell=c['fuel']; spent=store=heat=0; comp=0.
    pos={'A':0,'B':0}; returns={}; stiffness=10.
    for op in w:
        if cell==0:
            if c['recover'] and store:
                store-=1;cell+=1
            else:continue
        cell-=1;spent+=1;pos[op]+=1
        if op=='B' and c['store']:
            store+=1
        else:heat+=1
        if pos[op]==c['target'+op] and op not in returns:
            returns[op]=(spent,dict(pos))
        # Forced coupling: one case is a common spring, one is a driver that
        # latches elastic teeth separately on the two routes.
    assert cell+store+heat==c['fuel']
    if k=='T433':z=float('A' in returns and 'B' in returns)
    elif k=='T434':
        # Latch on route A samples B's actual motor tooth count at that event.
        z=returns['A'][1]['B'] if 'A' in returns else 0
    elif k=='G495':
        # A inserts springs in series, B inserts parallel stiffening leaves in
        # the core. Read two static force positions and difference them.
        stiffness=10.+pos['B']*2.
        def mark(F0):return (2+F0/stiffness)+sum(.04+F0/25. for _ in range(pos['A']))
        z=mark(.7)-mark(.2)
    elif k=='G496':
        # Stored packets are available to a calibrated separate recovery motor.
        # Each motor packet retracts a tooth and raises a calibrated weight;
        # the stabilized load height is the spatial readout.
        y=0.;saved=store
        for _ in range(c['releases']):
            if saved<1:break
            saved-=1;y+=.125
        z=y
    elif k=='G497':
        # Two-terminal elastic bridge: after the run anodic and cathodic
        # teeth change two arms of a grounded two-node network. Observe an
        # internal mark rather than an accessible terminal compliance.
        a=4+pos['A'];b=4+pos['B']; cross=2.
        # right-ground and left-ground anchors plus a crosslink; right mark is
        # solved by Gaussian elimination under a load on the left mark.
        aa,ab,ba,bb=a+cross,-cross,-cross,b+cross
        forcing=float(F(c['load']))
        z=(0-ba*(forcing/aa))/(bb-ba*(ab/aa))
    else: raise ValueError(k)
    return z,[spent,cell,store,heat,pos['A'],pos['B'],returns]

def observe(k,c):
    vals=[]; details=[]
    for w in source(k,c):
        val,log=instrument(k,c,w)
        vals.append(val);details.append([w,log])
    return sum(vals)/len(vals),details

def endpoint_distribution(c):
    # Integer counts of fair shuffles reaching each physical partial state,
    # propagated without generating individual words or sampling a clock.
    n,m=c['n'],c['m'];a_target=c['targetA'];b_target=c['targetB']
    state=Counter({(0,0,c['fuel'],0,0,0,-1):1})
    for _ in range(n+m):
        nxt=Counter()
        for (i,j,bank,store,a,b,record),mult in state.items():
            for s in 'AB':
                if s=='A' and i==n or s=='B' and j==m:continue
                if c['order']=='earlyA' and s=='B' and i<n:continue
                if c['order']=='earlyB' and s=='A' and j<m:continue
                bb,ss=bank,store; aa,ab=a,b; rec=record
                if bb>0 or (c['recover'] and ss>0):
                    if bb>0:bb-=1
                    else:ss-=1
                    if s=='B' and c['store']:ss+=1
                    if s=='A':
                        aa+=1
                        if aa==a_target:rec=ab
                    else:ab+=1
                nxt[i+(s=='A'),j+(s=='B'),bb,ss,aa,ab,rec]+=mult
        state=nxt
    return state

def forecast(k,c,rival):
    d=endpoint_distribution(c)
    if rival and k=='T433':
        # Same fitted single-route reliability model assumes independent returns.
        na=sum(v for (i,j,bb,ss,a,b,r),v in d.items() if a>=c['targetA'])
        nb=sum(v for (i,j,bb,ss,a,b,r),v in d.items() if b>=c['targetB'])
        return float(F(na*nb,sum(d.values())**2))
    if rival and k=='T434':
        reduced={**c,'recover':False}
        d=endpoint_distribution(reduced)
    vals=[]
    for (i,j,bb,ss,a,b,r),w in d.items():
        if k=='T433':x=int(a>=c['targetA'] and b>=c['targetB'])
        elif k=='T434':x=max(0,r)
        elif k=='G495':x=.5*(1/(10.+2*b)+(0. if rival else a/25.))
        elif k=='G496':x=.125*min(c['releases'],b if rival else ss)
        elif k=='G497':
            ca,cb=(a+b)/2,(a+b)/2
            if not rival:ca,cb=a,b
            x=2*float(F(c['load']))/((4+ca)*(4+cb)+2*(8+ca+cb))
        vals.append(w*x)
    return sum(vals)/sum(d.values())
