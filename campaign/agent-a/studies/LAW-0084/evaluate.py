import json
from sector import issue,experiments,devices,product
from register import convert
import numpy as np
from collections import defaultdict,Counter
meters=defaultdict(list);fails=[]
def check(name,x,lim=1e-10):
    v=float(np.max(abs(x)))
    meters[name].append(v)
    if v>lim:fails.append([z,name,v])
out=[];summaries=defaultdict(Counter)
def fringe(y):return np.mean((y[:,1]-y[:,0])*np.array([1,-1j,-1,1j]))*2
frozen=iter(json.load(open('locked2.json')))
for z in devices():
    i,mode,o,p,d,eta,nu,phi,theta,alpha=z
    P,Q=experiments(z,1)
    P2,Q2=experiments(z,-1)
    check('samePorts',P-P2);check('sameCharge',Q-Q2)
    targets=[]
    for k,l in product([0,1],repeat=2):
        ports=[issue(z,t,k,l) for t in (1,-1)]
        check('probability',np.array(ports).sum(-1)-1)
        f,g=map(fringe,ports)
        q=1/6 if k==l else -.5
        theory=q*np.sqrt(d)*np.exp(1j*phi)
        check('double',max(abs(f-theory*np.cos(eta+nu)),abs(g-theory*np.cos(eta-nu))))
        targets.append(dict(bits=[k,l],ports=ports,F=[f,g],q=q))
    out.append(dict(z=z,targets=targets))
    for power in (19,24,28):
        item=next(frozen)
        assert item['z']==z and item['power']==power
        n=2**power
        delta=np.sqrt(2*np.log(2*65536/.01)/n)
        check('count',2*(np.array(item['counts'])/n-P[:,:,0]/P.sum(-1)),delta)
        check('charge',np.array(item['charge'])/n-Q,delta/2)
        pred=item['pred'];ideal=item['ideal']
        total=summaries[power]
        total['success']+=n*24
        total['lost']+=sum(map(sum,item['loss']))
        total['charge']+=n*2
        for tar in targets:
            q=tar['q'];f,g=tar['F']
            total['rows']+=2
            if p<.1:
                assert pred is None;total['floor']+=2;continue
            check('midpoint',(f+g)/2-q*complex(*ideal['center']))
            check('sharp',abs(f-g)/2-abs(q)*ideal['residual'])
            if mode in (2,3) and not abs(f-g)>.02:fails.append('weak separation')
            center=q*complex(*pred['center'])
            margin=abs(q)*pred['margin']
            radius=margin+abs(q)*pred['residual']
            if mode in (2,3) and radius<=.01:fails.append('strong accepted')
            for target in [f,g]:
                e=abs(target-center)
                check('excess',max(0,e-radius))
                if e>margin+1e-10:total['outside_naive']+=1
                if margin<=.01 and e>.01:total['unsafe_naive']+=1
                if radius<=.01:
                    total['accepted']+=1;total['class'+str(mode)]+=1
                    total['worst']=max(total['worst'],float(e))
                    check('accepted',e,.01)
                else:total['diskRefusal']+=1
if summaries[28]['accepted']<40 or summaries[28]['accepted']<=summaries[19]['accepted']:fails.append('acceptance')
json.dump(out,open('targets.json','w'),default=convert,separators=(',',':'))
print(json.dumps(dict(fail=fails,summary=summaries,metrics={name:[len(v),max(v)] for name,v in meters.items()}),indent=1))
