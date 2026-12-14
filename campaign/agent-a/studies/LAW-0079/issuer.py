"""Independent event evaluator with explicit battery, ports and supports."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,sys
import numpy as np

# Port N, launch, load 1, load 2, flying transmitted/reflected, S, R.
# Columns are remaining flight energy, clock, returned memory, source,
# reflector, receiver recoil, return recoil, and the corresponding momenta.
ports=np.array([
 [0]*12,
 *[[9,0,0,1,0,0,0,1,-1,0,0,0]]*4,
 [5,0,0,1,4,0,0,-1,-1,2,0,0],
 [0,8,0,1,0,1,0,0,-1,0,1,0],
 [0,0,4,1,4,0,1,0,-1,2,0,-1]],dtype=int)
rails=[1,1,2]
def check(state):
    total=0
    for (charge,*labels),amp in state.items():
        assert charge in range(0,41,10)
        e=sum(n*ports[j] for n,j in zip(rails,labels))
        assert charge+sum(e[:7])==40 and sum(e[7:])==0
        for n,j in zip(rails,labels):
            # Kinetic energy, mass 4n, unit 1/8
            assert np.array_equal((n*ports[j,8:])**2,n*n*ports[j,3:7])
        total+=abs(amp)**2
    assert abs(total-1)<1e-12

def run(loads,mat,interleave,empty=False):
    state={(40,0,0,0):1+0j}
    check(state)
    def event(i,step):
        nonlocal state
        new={}
        def put(code,coeff,debit=0):
            key=list(idx)
            key[0]-=debit
            key[i+1]=code
            k=tuple(key)
            new[k]=new.get(k,0)+amp*coeff
        n=rails[i]
        for idx,amp in state.items():
            old=idx[i+1]
            if step==0 and not empty:
                put(0,.6)
                put(1,.8,10*n)
            elif old==0:
                put(0,1)
            elif step in (1,2):
                assert old==step
                # Solve the real two-component boundary equations.
                m=float(loads[step-1])*n
                x,y=np.linalg.solve([[1,m],[-m,1]],[1,m])
                put(step+1,x+1j*y)
            elif step==3:
                assert old==3
                t,r=[(12/13,5/13),(.8,.6)][mat]
                put(4,t)
                put(5,r)
            else:
                assert old in (4,5) and step==4
                put(old+2,1)
        state=new
        check(state)
    for i in range(3):event(i,0)
    order=([(i,k) for k in range(1,5) for i in (2,0,1)] if interleave else
           [(i,k) for i in range(3) for k in range(1,5)])
    for i,k in order:event(i,k)
    vec=np.zeros((3,3,3),complex)
    bat=np.zeros(5)
    ledger=np.zeros((27,12))
    for (b,*labels),amp in state.items():
        j=tuple((0,6,7).index(h) for h in labels)
        vec[j]=amp
        bat[b//10]+=abs(amp)**2
        ledger[np.ravel_multi_index(j,(3,3,3))]=sum(n*ports[h] for h,n in zip(labels,rails))
    clocks=[]
    for i in range(3):
        # Measure two complementary balanced output probabilities.
        a,d,_=np.moveaxis(vec,i,0)
        clocks.append((np.linalg.norm(a+d)**2-np.linalg.norm(a-d)**2)/2+
                      1j*(np.linalg.norm(a-1j*d)**2-np.linalg.norm(a+1j*d)**2)/2)
    a,b=vec[1,1,0],vec[0,0,1]
    dark=0 if empty else abs(a/abs(a)-b/abs(b))**2/4
    prob=abs(vec.flatten())**2
    return dict(vec=vec.flatten(),clocks=clocks,bat=bat,ledger=ledger,dark=dark,
                means=prob@ledger,miss=[np.sum(abs(np.take(vec,2,axis=i))**2) for i in range(3)])

def field(w,h,mat):
    # Whole-layer block solve with an independent rectangular incidence construction
    C=np.c_[np.kron(-np.diff(np.eye(h+1),axis=0),np.eye(w)),
            np.kron(np.eye(h),np.diff(np.eye(w+1),axis=0))]
    n,m=C.shape
    k=np.arange(m)
    g,v=(np.ones(m),np.ones(m)) if mat==0 else (.5+(k%3)/4,1+((2*k+1)%5)/4)
    H=np.block([[C.T,-np.diag(g)],[np.zeros((m,n)),np.diag(v)]])
    I=np.eye(3*m+n)
    S=I.copy()
    parity=(np.arange(n)%w+np.arange(n)//w)%2
    for layer in [2,0,1,0,2]:
        K=np.zeros_like(I)
        ids=np.arange(n,m+n) if layer==2 else np.flatnonzero(parity==layer)
        K[:2*m,ids+2*m]=H[:,ids]
        K=(K-K.T)/(128 if layer==1 else 256)
        S=np.linalg.solve(I-K,(I+K)@S)
    # Principal phase via the diagonal cosine block, nonzero branch only
    assert np.linalg.norm(S.T@S-I)<1e-10
    U,f,_=np.linalg.svd((32*(S-S.T))[:2*m,2*m:],full_matrices=False)
    visible=(U[0]**2*f/2)>1e-9
    ix=np.flatnonzero(visible)[[-1,0]]
    angles=np.arccos(np.diag(U.T@S[:2*m,:2*m]@U)[ix])
    lo,hi=f[ix]
    return [lo,hi,lo*angles[1]/angles[0]-hi]

def issue(root):
    packet=[]
    truth=[]
    def add(a,b,mat):
        records=[]
        for x in [a,b]:
            records.append([int((1-x*x).numerator)*(1+x*x).denominator,
                int((1-x*x).denominator)*(1+x*x).numerator,
                int((2*x).numerator)*(1+x*x).denominator,
                int((2*x).denominator)*(1+x*x).numerator])
        packet.append([records,[[12,5,13],[4,3,5]][mat]])
        v=run([a,b],mat,False)
        q=run([a,b],mat,True)
        assert all(np.allclose(v[k],q[k],atol=1e-13,rtol=0) for k in v)
        truth.append(v)
    for a,b,s,m in product([F(1,8),F(1,5),F(1,3)],[F(1,7),F(1,4)],[1,-1],range(2)):
        c=(a+b)/(1-a*b)
        for x,y in [(s*a,s*b),(s*c,F(0)),(-s*b,-s*a),(F(0),-s*c)]:
            add(x,y,m)
    for a,m in product([F(1,8),F(1,5),F(1,3)],range(2)):add(a,-a,m)
    empty=run([0,0],0,False,True)
    assert empty['bat'][4]==1 and not empty['means'].any()
    (root/'records.json').write_text(json.dumps(packet)+'\n')
    np.savez_compressed(root/'reference.npz',**{k:np.array([r[k] for r in truth]) for k in truth[0]},
                         field=[field(x,y,h) for x,y in [(3,4),(5,3)] for h in [0,2]])
if __name__=='__main__':issue(Path(sys.argv[1]))
