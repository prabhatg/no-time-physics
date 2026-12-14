import numpy as np, json
from collections import defaultdict
from balanced import caliber,target
from corrected import convert
from infer import delta,N
def val(v):return complex(*v)
def fringe(r):return 2*np.mean(np.array([1,-1j,-1,1j])*(r[:,1]-r[:,0]))
metrics=defaultdict(list)
failed=[]
def record(key,x,upper=1e-10):
    a=float(np.max(abs(x)))
    metrics[key].append(a)
    if a>upper:failed.append([key,z,k,l,a])
def arrays(seq):
    return np.array(seq)[...,0]+1j*np.array(seq)[...,1]
rows=[]
matches={}
bins=defaultdict(lambda:np.zeros(4,int))
observed=set()
miss=hits=0
for fixture in json.load(open('correction.json')):
    z=fixture['device']
    mode,o,a,x,p,phi,theta,lam=z
    k=l=0
    data,charge,fid,res=caliber(z)
    A,B,C=map(arrays,fixture['calibration'])
    exact=np.array([*A,*B.ravel(),*C])
    sample=2*np.array(fixture['counts'])/N-1
    record('Hoeffding',sample-np.c_[exact.real,exact.imag],delta)
    record('chargeCI',fixture['charged']/N-p,delta/2)
    miss+=sum(map(sum,fixture['misses']))
    hits+=24*N
    record('ledger',max(res,abs(charge-p)))
    record('gauge',caliber(z,phase=1.247)[0]-data)
    weighted=avg=0j
    for forecast in fixture['forecasts']:
        k,l=forecast['bits']
        wt,r=target(z,k,l)
        F=fringe(r)
        record('pred',F-val(forecast['rule']))
        record('writer',wt-(3 if k==l else 1)/8)
        record('norm',r.sum(1)-1)
        record('gauge',r-target(z,k,l,phase=.912)[1])
        if mode not in observed:
            record('precision',max(np.max(abs(target(z,k,l,np.complex64)[1]-r)),np.max(abs(caliber(z,np.complex64)[0]-data))),1e-5)
        weighted+=wt*(2*k-1)*(2*l-1)*F
        avg+=wt*F
        if mode in ('twist+','slip'):
            key=(a,x,k,l,mode,0 if mode=='slip' else o)
            fixed=np.r_[A,C,np.diag(B) if mode=='twist+' else [fid],p]
            if mode=='twist+':matches[key]=(fixed,F)
            elif o==-1:matches[key]=(fixed,F)
            else:
                prev,g=matches[key]
                record('sameSlip',prev-fixed)
                record('slipSplit' if a==x==0 else 'otherSlip',F-g,2)
        if mode=='twist-':
            prev,g=matches[a,x,k,l,'twist+',o]
            record('sameTwist',prev-np.r_[A,C,np.diag(B),p])
            record('twistSplit',F-g,2)
        if mode=='slip' and not a:record('return',fid-1)
        d=forecast['bound'];ideal=forecast['ideal']
        for name in ['old','chain','matrix']:
            for group in [mode,'all' if name!='matrix' or mode!='outside' else 'excluded']:
                b=bins[name,group]
                b[0]+=1
                if name not in d:continue
                e=abs(F-val(d[name]))
                radius=d[name+'R']
                if radius<=.01:
                    b[1]+=1;b[2]+=int(e>.01)
                    if group=='all':record(name+'Accepted',e,10)
                b[3]+=int(e>radius+1e-10)
            if name not in d:continue
            if name=='chain' or name=='matrix' and mode!='outside':
                record(name+'Excess',max(0,e-radius))
            if name=='matrix' and mode!='outside':
                record('idealMatrix',F-val(ideal[name]))
        rows.append(dict(device=z,bits=[k,l],ports=r,weight=wt,F=F))
    observed.add(mode)
    record('average',avg)
    record('weighted',weighted-.25*np.sqrt(p)*np.exp(1j*phi)*lam*np.cos(x+theta-a))
for route in ['EEN','EWN','WSE','NNW','SEN','EEE']:
    for mirror in [1,-1]:
        v=np.array([{'E':(1,0),'N':(0,mirror),'W':(-1,0),'S':(0,-mirror)}[r] for r in route])
        pred=3+2*np.triu(v@v.T,1).sum()
        record('span',pred-v.sum(0)@v.sum(0))
        area=sum(u[0]*w[1]-w[0]*u[1] for u,w in zip(v.cumsum(0),v))
        if mirror==1:prev=area;gram=v@v.T
        else:
            record('area',area+prev);record('mirror',gram-v@v.T)
            if route=='EEN':assert area
for label,n,goal in [('twist',sum(v>.1 for v in metrics['twistSplit']),8),
                     ('slip',min(metrics['slipSplit'])>.1,1),
                     ('old',bins['old','all'][2],4),('chain',bins['chain','all'][1],80),
                     ('matrix',bins['matrix','all'][1],120),('outside',bins['matrix','outside'][2],8)]:
    if n<goal:failed.append([label,int(n),goal])
json.dump(rows,open('outcomes.json','w'),default=convert,separators=(',',':'))
print(json.dumps(dict(fail=failed,metrics={k:[len(v),min(v),max(v),sum(x>.1 for x in v)] for k,v in metrics.items()},
    counts={k+'_'+g:v.tolist() for (k,g),v in bins.items()},acceptedEvents=hits,missedEvents=miss),indent=1))
