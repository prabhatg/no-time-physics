"""Compare estimates after closing the blind decoder."""
import json,numpy as np
from math import pi
Y=[json.loads(x) for x in open('inferred.jsonl')]
target=np.array([1,.12,.12,np.sqrt(.06**2*2+.08**2-.035**2)])
ref=np.loadtxt('baseline.dat',dtype=int)
X=[json.loads(x) for x in open('records.jsonl')]
D=[]
# Match unique input packets against the existing published baseline.
# Neither reconstructed geometry nor measurement outcomes are used for matching.
for row in X:
    vals=[row[0]]+sum([np.ravel(j).tolist() for j in row[1:4]],[])
    match=ref[np.all(ref[:,2:2+len(vals)]==vals,axis=1)]
    assert len(match)==1
    D.append(match[0,:2])
D=np.asarray(D)
assert len(np.unique(D,axis=0))==len(D)==len(ref)==96
print('neutral records exactly match baseline',len(X))
for T in (20,30,40):
    sel=[y for y,x in zip(Y,D) if x[0]==T]
    a=np.array([y[0] for y in sel])
    assert len(sel)==32
    print(T,'RMS',*(f'{v:.8f}' for v in np.sqrt(np.mean((a/T/target-1)**2,axis=0))))
    w=np.array([y[3] for y in sel])
    print('W per generator, SEM %.9f %.9f'%(w.mean(),w.std(ddof=1)/len(sel)**.5),'nats',*(f'{x:.6f}' for x in np.mean([y[2] for y in sel],axis=0)))
    for j in (0,1):
        rows=[y[1][j] for y in sel]
        phi=np.hstack([r[0] for r in rows])
        area=np.mean([r[3] for r in rows])
        nc=np.hstack([r[4] for r in rows])
        print(j,'pairs, misses, nonzero, wrap',len(phi),sum(len(r[0])==0 for r in rows),int((abs(phi)>1e-10).sum()),int((abs(phi)>pi).sum()))
        print('phase SD0, P+ shift SD0, inclusive two-hop, area, -logW/area, SU deficit',*['%.8g'%z for z in
            [np.mean(phi**2)**.5,.12*np.mean(np.sin(phi)**2)**.5,np.mean([r[2] for r in rows]),area,np.log(7.5)/area,np.mean(nc)]])
