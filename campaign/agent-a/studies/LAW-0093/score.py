import json,itertools
import numpy as np
from predict import predict,guide,infer
from evaluate import reflect
F,O=[{tuple(c):np.array(v) for c,v in json.load(open(p+'.json'))} for p in ('locked','observed')]
assert F.keys()==O.keys() and len(O)==48
diff=np.array([abs(F[c]-O[c]) for c in O])
print('cases, rows, metrics, max and misses',diff.shape,diff.max(),(diff>.01).sum())
assert diff.max()<1e-9
for u in (1,.25,.64):
    q=reflect(0,u,0)/reflect(0,0,0)
    r=reflect(.4,u,0)/reflect(.4,0,0)
    print('u, pilot 0, pilot .4, inferred u at angle -/+ .001',u,q,r,[infer(u,s) for s in [-.001,.001]])
    assert abs(q+1)<1e-12 and abs(r-guide(.4,u,0))<1e-12
def get(u,w=.6,mode='closed',d=0,m=1,t=0):
    return O[u,w,mode,d,m,t]
for w in (0,.1,.3,.6,1):
    a,b=get(1,w),get(.25,w)
    print('w',w,'max contrast gap',abs(a[:,5]-b[:,5]).max(),'first 2 max',abs(a[:2]-b[:2]).max(),'missed contrast rows',sum(abs(a[:,5]-b[:,5])>.01))
for u in (1,.25):
    a=get(u)
    print('standard',u,'columns P01-P10, J_S, J_R, miss')
    print(a[:,[5,6,7,4]])
    print('max history |closed-finite|, |closed-export|, load',*[abs(a[:,5]-v[:,5]).max() for v in [get(u,.6,'finite'),get(u,.6,'export'),get(u,d=1)]])
    print('defect vs finite',abs(get(u,t=1)-get(u,.6,'finite')).max())
    print('mirror sum impulses',abs(a[:,6:8]+get(u,m=-1)[:,6:8]).max())
    print('export',get(u,.6,'export')[:,5])
limited=np.array([abs(O[c]-F[(1,*c[1:])]) for c in O if c[0]==.25])
print('limited misses per column and rows', (limited>.01).sum(axis=(0,1)),(limited.max(axis=2)>.01).sum(), 'of', limited.shape)
for e in itertools.product([-.001,.001],repeat=2):
    err=np.array([abs(O[c]-predict(c,e)) for c in O])
    print('phase errors',e,'worst',err.max(),'contrast',err[:,:,5].max(),'misses',(err>.01).sum())
for c,l in json.load(open('entropy.json')):
    a=np.array(l)
    probs=-np.diff(np.r_[a[:,1],0])
    print('memory',c,'receipt 8',l[-1], 'branch weighted S,H',probs@a[:,2:], 'stop entropy',-probs@np.log(probs))
