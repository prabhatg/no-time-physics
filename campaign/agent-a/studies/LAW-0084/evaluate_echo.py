import json,numpy as np
from itertools import product
from collections import defaultdict,Counter
from echo import states,two,dark,eps,N
from register import convert
def direct(i,sign,k,l):
    # Construct amplitudes independently of the loan/return model.
    eta,nu=.38+.05*i,.33+.025*i
    angle=.16*i
    pulse=angle+eta+sign*nu
    w=np.array([np.cos(angle),np.sin(angle)])
    d=np.array([np.cos(pulse),np.sin(pulse)])*np.exp(1j*((-1)**i*(.15+.047*i)))
    coeff={0:1}
    for b in [k,l]:
        nxt=defaultdict(float)
        for j,v in coeff.items():
            nxt[j]+=v/2
            nxt[j+1]+=(2*b-1)*v/2
        coeff=nxt
    weight=sum(v*v for v in coeff.values())
    ports=[]
    for t in (1,1j,-1,-1j):
        p=[]
        for bit in (0,1):
            total=np.zeros((5,2),complex)
            for j,v in coeff.items():
                total[j]+=v*w/2
                total[j+2]+=v*(2*bit-1)*t*d/2
            p.append(np.linalg.norm(total)**2/weight)
        ports.append(p)
    return np.array(ports)
records=[]
fail=[]
summary=defaultdict(Counter)
metrics=defaultdict(list)
def chk(k,v,upper=1e-10):
    a=float(np.max(abs(v)))
    metrics[k].append(a)
    if a>upper:fail.append([i,rule,sign,k,a])
for item in json.load(open('locked3.json')):
    i,rule,sign,L=[item[k] for k in ['i','rule','sign','L']]
    count=summary[rule]
    w,r,s,d=states(i,rule,sign)
    c1,c2=np.vdot(r,d),np.vdot(s,d)
    ideal=2*np.vdot(w,r).real*c1-c2
    exact=np.vdot(w,d)
    p=dark(w,r,s,L)
    chk('darkGeometry',np.linalg.norm(w-L*r+s)-(2+abs(L))*np.sqrt(p[0]))
    chk('darkUCB',max(p[0]-item['upper'],0))
    for coef,k0 in [(c1,'u'),(c2,'v')]:chk('samples',coef-complex(*(2*np.array(item[k0])/N-1)),eps)
    if sign==-1:
        prev=np.r_[two(r,d),two(s,d),p]
        f=exact
        count['uniqueHits']+=6*N
        count['uniqueMisses']+=sum(item['losses'])
    elif rule=='replace':
        chk('sameCalibration',prev-np.r_[two(r,d),two(s,d),p])
        chk('split',abs(f-exact)/6,2)
        if abs(f-exact)/6<=.02:fail.append(['weakSplit',i])
    else:
        count['uniqueHits']+=2*N
        count['uniqueMisses']+=sum(item['losses'][4:])
    for k,l in product((0,1),repeat=2):
        out=direct(i,sign,k,l)
        F=2*np.mean(np.array([1,-1j,-1,1j])*(out[:,1]-out[:,0]))
        q=1/6 if k==l else -.5
        chk('target',F-q*exact);chk('prob',out.sum(1)-1)
        error=abs(F-q*complex(*item['center']))
        radius=abs(q)*item['radius']
        chk('excess',max(0,error-radius))
        if rule=='repeat':chk('ideal',F-q*ideal)
        count['rows']+=1
        if abs(F-q*ideal)>.01:count['exactMiss']+=1
        if radius<=.01:
            count['accepted']+=1
            count['maxAccepted']=max(count['maxAccepted'],float(error))
        if abs(q)*(abs(L)+1)*eps<=.01:
            count['uncorrected']+=1
            if error>.01:count['unsafe']+=1
        records.append(dict(i=i,rule=rule,sign=sign,bits=[k,l],F=F,ports=out,error=error,radius=radius))
if summary['repeat']['accepted']<48 or summary['replace']['accepted'] or summary['replace']['exactMiss']<32:fail.append('decision')
json.dump(records,open('echo-targets.json','w'),default=convert,separators=(',',':'))
print(json.dumps(dict(fail=fail,summary=summary,metrics={k:[len(v),min(v),max(v)] for k,v in metrics.items()}),indent=1))
