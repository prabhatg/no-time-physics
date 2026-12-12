import json
import numpy as np
from itertools import product
from independent import read
from support import instrument,states,N

summary,checks,fail,targets = {},{},[],[]
def check(key,x):
    value = float(np.max(abs(x)))
    checks[key]=max(checks.get(key,0),value)
    if value>1e-10: fail.append([i,m,key,value])

success=lost=0
splits=[]
for row in json.load(open('support-lock.json')):
    i,m = row['i'],row['mode']
    L = 4*row['pilot']/N-2
    pilot,ps,cmp,V,x = instrument(i,m,L)
    w,r,s,d,H = states(i,m)
    test = np.array(ps)
    check('prob',test.sum(1)-1)
    check('unitary',V.conj().T@V-np.eye(9))
    check('counts',np.sum(row['counts'],axis=1)-N)
    success+=10*N
    lost+=sum(row['lost'])
    if m=='identity':
        ref = np.r_[pilot,test[:2].flatten(),cmp]
        base = {}
        doublet = test[2:4]
    check('twin',ref-np.r_[pilot,test[:2].flatten(),cmp])
    if m=='hidden': check('incomplete',test[2:4]-doublet)
    p = test[0]
    residual = p[0]*w-p[1]*r+p[2]*s
    for k in (1,2,3):
        # Purify uniform local source. Distant unitary cannot signal.
        Y = np.kron(x[:,None],np.eye(3)[:,:k])/np.sqrt(k)
        A = V@Y
        R = np.exp(2j*np.pi*np.outer(np.arange(k),np.arange(k))/k)/np.sqrt(k)
        reduced = (A@R)@(A@R).conj().T
        check('marginal',reduced-A@A.conj().T)
        check('mixedPorts',np.diag(reduced).reshape(3,3).sum(1)-test[k+1])
        root = np.sqrt(test[1,0])+np.sqrt(k*max(0,1-test[k+1,0]))
        check('projected',max(0,np.linalg.norm(residual[:k])-root))
    rec = summary.setdefault(m,dict(accepted=[0]*3,unsafe=[0]*3,miss=[0]*3,worst=0.))
    for k,l in product((0,1),repeat=2):
        probs,F = read(i,m,k,l)
        q = 1/6 if k==l else -.5
        check('direct',F-q*np.vdot(w,d))
        check('freeNorm',probs.sum(1)-1)
        if m=='identity': base[k,l] = F
        if m=='hidden':
            split = abs(F-base[k,l])
            splits.append(split)
            check('split',split-2*abs(q)*np.sin(.56+.061*i)*np.sin(.79+.068*i)*np.sin(.49+.057*i)**2)
            if split<=.02: fail.append([i,m,'smallSplit'])
        err = F-q*complex(*row['center'])
        radii = np.array(row['radius'])*abs(q)
        for j,u in enumerate(radii):
            if abs(err)>u+1e-10: rec['miss'][j]+=1
            if u<=.01:
                rec['accepted'][j]+=1
                if abs(err)>.01: rec['unsafe'][j]+=1
                if j==2: rec['worst']=max(rec['worst'],abs(err))
        targets.append([i,m,k,l,probs.tolist(),[F.real,F.imag],[err.real,err.imag],radii.tolist()])
for m,d in summary.items():
    if d['unsafe'][2] or d['miss'][2]: fail.append([m,'full'])
    if m in ('identity','weak') and d['accepted'][2]<12: fail.append([m,'noPositive'])
    if m=='hidden' and (d['accepted'][2] or d['unsafe'][1]<12): fail.append([m,'noDiscrimination'])
json.dump(targets,open('support-direct.json','w'),separators=(',',':'))
print(json.dumps(dict(summary=summary,checks=checks,fail=fail,split=[min(splits),max(splits)],
                      success=success,lost=lost),indent=1))
