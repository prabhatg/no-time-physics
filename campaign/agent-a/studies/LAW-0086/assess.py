import numpy as np
from collections import defaultdict
from itertools import product
import json
from analyzer import scan,phase
from closure import N,words,contact,eps,tau
from predict import upper,C
fail=[]
checks=defaultdict(list)
def chk(key,x):
    z=float(np.max(np.abs(x)))
    checks[key].append(z)
    if z>1e-10:fail.append([i,m,key,z])
def new():return {k:[0]*3 for k in ('accepted','unsafe','miss','maxAccepted')}
stats=defaultdict(new)
target=[]
success=lost=0
for row in json.load(open('closure-lock.json')):
    i,m=row['i'],row['mode']
    success+=44*N
    lost+=sum(row['lost'])
    rec=stats[m]
    if m=='clear':
        saved={}
        localref=row['local']
    if m=='twin':chk('sameSamples',np.array(row['local'])-localref)
    eta=.32+.036*i
    nu=.38+.032*i
    beta=(-1)**i*(.51+.08*i)
    L=4*row['pilot']/N-2
    chk('weight',max(0,max(abs(np.array(row['split'])/N-np.array([1,L,1])/(2+L)))-eps/np.sqrt(8)))
    chk('residualUCB',max(0,((2*np.cos(eta)-L)/(2+L))**2-upper(row['dark'],N)))
    for j,t in enumerate([nu,nu-eta]):
        v=complex(*(2*np.array(row['quad'][2*j:2*j+2])/N-1))
        chk('upstream',max(0,abs(v-np.cos(t)*np.exp(1j*beta))-eps))
    for Q in (3,4,5):
        V=[]
        for word,obs in zip(words,row['local'][Q-3]):
            y=np.array([contact(i,m,Q,word,z) for z in (1,-1j)])
            chk('port',y.sum(1)-1)
            chk('store',y[:,2])
            v=complex(*(y[:,0]-y[:,1]))
            V.append(v)
            chk('quad',max(0,abs(v-complex(*(2*np.array(obs)/N-1)))-eps))
        G=V[0]*V[1]*V[2].conjugate()
        true=phase(i,m,Q)*(-1 if m=='twin' else 1)*(np.exp(-.47j) if m=='disturbed' else 1)
        chk('composition',G-true)
        chk('tau',max(0,abs(G-complex(*row['closure'][Q-3][:2]))-tau))
        # Rephase both branches of each local state by the same coordinate change.
        U=np.exp(.37j*(i+Q))
        chk('frame',np.conj(U)*U*G-G)
    for k,l in product(range(2),repeat=2):
        Q=5-k-l
        y=scan(i,m,k,l)
        chk('norm',y.sum(1)-1)
        diff=y[:,1]-y[:,0]
        F=complex(diff[0]-diff[2],diff[3]-diff[1])/2
        dc=-1/12 if k==l==1 else 0.
        q=1/6 if k==l else -.5
        chk('baseline',diff.mean()-dc)
        chk('direct',F-q*np.exp(1j*beta)*np.cos(eta+nu)*phase(i,m,Q))
        if m=='clear':saved[k,l]=F
        if m=='twin':
            split=abs(F-saved[k,l])
            checks['split'].append(split)
            if split<=.02:fail.append([i,m,k,l,'weak'])
        results=[]
        for j,shell in enumerate((None,4,Q)):
            a,b,spread=(1,0,0) if shell is None else row['closure'][shell-3]
            pred=q*complex(*row['center'])*complex(a,b)
            radius=abs(q)*row['base' if shell is None else 'rad']
            raw=(dc+(np.array([1,1j,-1,-1j])*pred).real)
            delta=float(max(abs(raw-diff)))/2
            error=abs(pred-F)
            accept=bool(radius<=.01 and spread<=2*tau)
            if error>radius+1e-10 or delta>radius/2+1e-10:rec['miss'][j]+=1
            if accept:
                rec['accepted'][j]+=1
                rec['maxAccepted'][j]=max(rec['maxAccepted'][j],error)
                if error>.01:rec['unsafe'][j]+=1
            results.append([[pred.real,pred.imag],error,delta,radius,accept])
        target.append([i,m,k,l,y.tolist(),[F.real,F.imag],results])
for key in ('recoil','clear','reversed'):
    if stats[key]['miss'][2] or stats[key]['accepted'][2]<12:fail.append([key,'matched'])
if stats['disturbed']['accepted'][2]:fail.append('order')
for key,j,floor in [('twin',2,12),('reversed',0,12),('recoil',1,6)]:
    if stats[key]['unsafe'][j]<floor:fail.append([key,'weakChallenge'])
json.dump(target,open('closure-targets.json','w'),separators=(',',':'))
print(json.dumps(dict(fail=fail,stats=stats,success=success,lost=lost,checks={k:[len(v),min(v),max(v)] for k,v in checks.items()}),indent=1))
