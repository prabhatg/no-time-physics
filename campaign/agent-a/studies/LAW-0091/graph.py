"""Enumerate from the pump by legal directed moves. Propagate the two recoil sectors."""
from collections import deque
import numpy as np,scipy.linalg as la,scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from itertools import product
import cases as c
import json
def build(case):
    _,s,x,b,l=case
    # A node is (w,v,t,label), codes 0 stored, 1 ready, 2 guide, 3 through 6 detector.
    initial=(0,0,0,0)
    q=deque([initial])
    ix={None:0,initial:1}
    links=[(0,1,c.pump,0.)]
    def attach(a,to,h,phase=0):
        if to not in ix:
            ix[to]=len(ix)
            q.append(to)
        links.append((ix[a],ix[to],h,phase))
    while q:
        node=q.popleft()
        w,v,t,flag=node
        if not w:attach(node,(1,1,t,flag),c.stores[0])
        if not t:attach(node,(w,v,1,flag),c.stores[1])
        for i,pos in enumerate(node[:3]):
            if pos in (0,6):continue
            new=list(node)
            new[i]+=1
            amp=c.hop[i]
            phase=0.
            if pos<=2:
                amp*= (1+[.48,-.42,.17][i]*s*b)/np.sqrt(l)
            if pos==2:
                new[3]=flag or i+1
                phase=c.angles[i]*(x+s*b*[.6,-.5,.3][i])
            attach(node,tuple(new),amp,phase)
    H=np.zeros((len(ix),len(ix)),complex)
    for u,v,amp,theta in links:
        H[v,u]=amp*np.exp(1j*theta)
        H[u,v]=H[v,u].conjugate()
    op=[]
    for state in ix:
        w,v,t,f=state or initial
        a=[w,v,t]
        r=dict(first=[float(f==i) for i in (1,2,3)],marginal=[float(z>=3) for z in a],
               none=float(f==0),triple=float(min(a)>=3),impulse=0.,kinetic=0.,store=0.,
               reservoir=0.,latch=0.,source=0.,flight=0.,detune=0.)
        r['ordered']=[r['triple']*v for v in r['first']]
        r['pair']=[float(a[i]>=3 and a[j]>=3) for i,j in [(0,1),(1,2),(2,0)]]
        for i,z in enumerate(a):
            if z==0:r['source']+=8
            if z in (1,2):r['flight']+=8
            if z>=2:
                impulse=[1,-2,1][i]*(-1 if s<0 else 1)
                r['impulse']+=impulse
                r['kinetic']+=impulse**2/(2*c.mass[i]*l)+impulse**2/(4*c.mass[i]*l)
                r['detune']+=[-.11,0,.11][i] if z==2 else .031*(z-3)
            if z>=3:
                r['store']+=6
                r['latch' if z==3 else 'reservoir']+=2
        assert sum(r[k] for k in ('flight','source','store','latch','reservoir'))==24
        H[ix[state],ix[state]]=r['kinetic']+r['detune']
        op.append(r)
    return H,{k:np.array([r[k] for r in op]) for k in op[0]},list(ix)
