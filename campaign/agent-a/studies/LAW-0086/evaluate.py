import json
from itertools import product
from collections import Counter,defaultdict
from math import sqrt
import numpy as np
from receiver import direct
from lab import prepare,settings
from predict import C

checks=defaultdict(list)
fail=[]
def check(key,x,tol=1e-10):
    v=float(np.max(np.abs(x)))
    checks[key].append(v)
    if v>tol:fail.append([power,i,m,key,v])

targets={}
stats={}
trials=defaultdict(Counter)
records=[]
for row in json.load(open('locked.json')):
    i,m,power=row['i'],row['mode'],row['power']
    N=2**power
    t=trials[power]
    t['success']+=N*14
    t['failed']+=sum(row['lost'])
    t['failedReference']+=sum(row['lost'][3:7])+row['lost'][9]
    t['attempts']+=sum(row['lost'])+14*N
    L=row['pilot']*4/N-2
    pilot,p,ports,obs=settings(i,m,L)
    w,r,s,d,J,pair,old=prepare(i,m)
    check('counts',[sum(row['h'])-N,sum(row['test'])-N])
    check('norm',[sum(p)-1,sum(ports)-1,np.linalg.norm(pair)-1,np.linalg.norm(old)-1])
    check('split',p-np.array([1,L,1])/(2+L))
    check('weightUCB',max(0,max(abs(np.array(row['h'])/N-p))-sqrt(C/(2*N))))
    check('portUCB',max(0,max(np.r_[ports[0],obs[:6]]-row['upper'])))
    check('quadLimit',max(0,max(np.linalg.norm((2*obs[-4:]-2*np.array(row['hits'][-4:])/N).reshape(2,2),axis=1))-sqrt(4*C/N)))
    # Independent density calculations and remote change of basis.
    rho=pair@pair.conj().T
    U=np.array([[1,1j],[1j,1]])/sqrt(2)
    check('remote',(pair@U)@(pair@U).conj().T-rho)
    check('purity',1-2*obs[6]-np.trace(rho@rho))
    check('joint',1-2*obs[3]-np.vdot(d,rho@d))
    reduced=lambda x:np.trace(x.reshape(4,2,4,2),axis1=1,axis2=3)
    check('visible',1-2*obs[2]-np.trace(reduced(rho)@reduced(np.outer(d,d.conj()))))
    def loss(A):
        return p[2]*(1-p[2])*np.linalg.norm(A-J.conj().T@A)**2
    check('reverse',obs[[0,1,4,5]]-[loss(old),loss(pair),loss(d),sum(a*loss(v) for a,v in zip(p,[w,r,s]))])
    check('comparison',2*obs[-4:]-1-np.array([x for v in (r,s) for x in (np.vdot(v,d).real,np.vdot(v,d).imag)]))
    check('test',ports[0]-np.linalg.norm(p[0]*w-p[1]*r+p[2]*(J.conj().T@s))**2)
    residual=p[0]*w-p[1]*r+p[2]*s
    a,b,c,f,g,h=map(sqrt,obs[:6])
    D=sqrt(ports[0])
    check('swapLeak',max(0,g-b-sqrt(2)*f))
    check('directional',max(0,abs(np.vdot(residual,d))-D-g))
    check('unitOnly',max(0,np.linalg.norm(residual)**2-D-h))
    if m=='stable':
        ref=np.r_[pilot,p,ports,obs]
    if m in ('fourth','pump','scalar'):
        alt=np.r_[pilot,p,ports,obs]
        check('matched',np.r_[ref[:8]-alt[:8],ref[-4:]-alt[-4:]])
        if m=='scalar':check('scalarTwin',ref-alt)
    rec=stats.setdefault(str(power)+'-'+m,dict(accepted=[0]*5,unsafe=[0]*5,outside=[0]*5,maxError=[0.]*5))
    avg,weighted=0j,0j
    for k,l in product((0,1),repeat=2):
        key=(i,m,k,l)
        if key not in targets:
            weight,scan=direct(*key)
            delta=np.diff(scan,axis=1).ravel()
            F=complex(delta[0]-delta[2],delta[3]-delta[1])/2
            targets[key]=(weight,scan,F)
        weight,scan,F=targets[key]
        q=1/6 if k==l else -.5
        dc=-1/12 if k==l==1 else 0.
        exact=np.vdot(w,d)*(-1 if m=='scalar' else 1)
        check('direct',F-q*exact)
        check('writer',weight-(3/8 if k==l else 1/8))
        check('dc',np.mean(np.diff(scan,axis=1))-dc)
        check('normalized',np.sum(scan,axis=1)-1)
        avg+=weight*F
        weighted+=weight*(1 if k==l else -1)*F
        if m in ('fourth','pump','scalar') and power==23:
            split=abs(F-targets[i,'stable',k,l][2])
            checks[m+'Split'].append(split)
            if split<=.02:fail.append([power,i,m,'split',k,l,split])
        center=q*complex(*row['center'])
        diff=dc+(center*np.array([1,1j,-1,-1j])).real
        prob=np.stack([1-diff,1+diff],axis=1)/2
        err=F-center
        raw=float(np.max(abs(prob-scan)))
        check('probabilityBound',max(0,raw-abs(err)/2))
        radii=abs(q)*np.array(row['radii'])
        for j,radius in enumerate(radii):
            if abs(err)>radius+1e-10:rec['outside'][j]+=1
            if radius<=.01:
                rec['accepted'][j]+=1
                rec['maxError'][j]=max(abs(err),rec['maxError'][j])
                if abs(err)>.01 or raw>.01:rec['unsafe'][j]+=1
        records.append([power,i,m,k,l,[err.real,err.imag],raw,radii.tolist()])
    check('ignore',avg)
    check('signed',weighted-exact/4)

for key,rec in stats.items():
    n,m=key.split('-')
    if m!='scalar' and (any(rec['outside'][2:]) or any(rec['unsafe'][2:])):fail.append([key,'transfer'])
    if m in ('fourth','pump','fresh') and any(rec['accepted'][2:]):fail.append([key,'badAccept'])
    if m=='scalar' and rec['accepted']!=stats[n+'-stable']['accepted']:fail.append([key,'scalarDecision'])
for n,j in [(23,2),(23,3),(33,4)]:
    if stats[str(n)+'-stable']['accepted'][j]<12:fail.append([n,j,'silent'])
for j,m in enumerate(('fourth','pump')):
    if stats['23-'+m]['unsafe'][j]<12:fail.append([m,'missedChallenge'])
json.dump([[*k,p,y,[z.real,z.imag]] for k,(p,y,z) in targets.items()],open('targets.json','w'),separators=(',',':'))
json.dump(records,open('errors.json','w'),separators=(',',':'))
print(json.dumps(dict(fail=fail,stats=stats,trials=trials,checks={k:[len(v),min(v),max(v)] for k,v in checks.items()}),indent=1))
