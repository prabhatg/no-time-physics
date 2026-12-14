import numpy as np,json,hashlib
from collections import defaultdict
from apparatus import experiment,calibrate
from predict import infer
from design import design
stats=defaultdict(list)
failed=[]
def check(k,v,limit=1e-10,lower=-1):
    val=float(abs(v))
    stats[k].append(val)
    if not lower<val<limit: failed.append([case,k,val])
def extract(probs,seq):
    w=np.exp(-2j*np.pi*np.arange(len(seq))/len(seq))
    signs=np.array([-1,1])
    F=[2*np.mean(w*np.sum(p*signs,axis=(1,2,3))) for p in probs]
    H=4*np.einsum('i,j,ijabkl,k,l->abkl',w,w,seq,signs,signs)/len(w)**2
    reset=probs[0].sum((1,2))@signs
    return F,H,4*np.mean(np.outer(w*reset,w*reset))
def encode(x):
    if isinstance(x,complex):return [x.real,x.imag]
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError
rows=[]
inputs=json.load(open('forecast.json'))
raw={}
fringes={}
for case,item in zip(design(),inputs,strict=True):
    assert list(case)==item['case']
    f,x,y,mode=case
    pred={k:complex(*v) for k,v in item['pred'].items()}
    X,Y=[{g:calibrate(f,r,mode,g) for g in (1,2)} for r in [x,y]]
    probs,seq,E,res=experiment(case)
    raw[case]=[*probs,seq]
    check('ledger',res)
    (u,v,z),cells,r=extract(probs,seq)
    fringes[case]=u
    measured=dict(F1=u,F2=v,rival=z,H=cells.sum(),reset=r)
    for key,w in measured.items():check('analytic_'+key,w-pred[key])
    out,coarse,radius=infer(X,Y,cells)
    if mode.startswith('stop'):
        assert out is None
    else:
        check('transfer',out-v)
        check('radius',radius,.001)
        for name,w in [('reset',r),('raw',cells.sum()),('average',coarse)]:
            stats[name].append(float(abs(w-v)))
        if mode=='uniform':
            check('dark',max(abs(u),abs(v),abs(cells.sum())))
        else:
            check('signal',min(abs(u),abs(v),abs(cells.sum())),10,.05)
            check('signRival',out-z,10,.1)
    if mode=='quiet':
        for count,t,k,eps in [(4,np.complex64,'single',1e-5),(8,np.complex128,'refinement',1e-10)]:
            P,Q,_,err=experiment(case,count,t)
            F,H,R=extract(P,Q)
            check(k,max(err,abs(F[1]-infer(X,Y,H)[0]),abs(F[1]-v),abs(F[0]-u),abs(H.sum()-cells.sum()),abs(R-r)),eps)
    k,l=np.indices((2,2))
    rows.append(dict(case=case,measured=measured,estimated=out,average=coarse,radius=radius,
        initial=E,heat=float(np.mean(np.sum(seq*(k+l),axis=(2,3,4,5)))),
        zeros=float(np.mean(seq[...,0,0].sum((2,3)))),resetHeat=float(2*probs[0][...,1].sum((1,2)).mean()),
        residual=res,sha256=[hashlib.sha256(a.tobytes()).hexdigest() for a in raw[case]]))
loops=[]
for case in design():
    f,x,y,m=case
    if m=='quiet':
        for a,b in zip(raw[case],raw[f,x,y,'gauge']):check('gauge',np.max(abs(a-b)))
    if m=='binary':
        other=(f,x,y,'sixth')
        check('sameSingle',np.max(abs(raw[case][0]-raw[other][0])))
        if 0 in [x,y]:
            u,v=[extract(raw[q][:3],raw[q][3])[0][1] for q in (case,other)]
            check('split',u-v,10,.1)
    if m=='stop+':
        other=(0,0,1,'stop-')
        for i in [0,3]:check('sameBlocked',np.max(abs(raw[case][i]-raw[other][i])))
        check('blockedSplit',rows[-1]['measured']['F2']-rows[-2]['measured']['F2'],10,.1)
for f in range(2):
    for x,y,z in [(0,1,2),(2,1,0)]:
        for m in ['quiet','binary','sixth']:
            val=fringes[f,x,y,m]*fringes[f,y,z,m]*fringes[f,z,x,m]
            loops.append([f,x,y,z,m,val])
            check('loopImag',val.imag)
            assert val.real>0
with open('records.json','w') as file:json.dump(rows,file,default=encode,indent=1)
with open('frequencies.npz','wb') as file:
    np.savez_compressed(file,**{f'r{i}_{j}':v for i,group in enumerate(raw.values()) for j,v in enumerate(group)})
for name in ['reset','raw','average']:
    if sum(t>.001 for t in stats[name])<16:failed.append(name)
print(json.dumps(dict(metrics={key:[len(vals),min(vals),max(vals),sum(t>.001 for t in vals)] for key,vals in stats.items()},loops=loops,fail=failed),default=encode,indent=1))
