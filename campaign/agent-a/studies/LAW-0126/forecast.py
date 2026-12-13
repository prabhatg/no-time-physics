"""Separate sign calibration, policy, return and cost ledgers."""
from graph import *
from itertools import product
from collections import defaultdict
from math import log2
import mpmath as mp
mp.mp.dps=80
V=(1+mp.sqrt(5))/4
P=(1+V*mp.mpf(9)/25)/2
def binom(n,k,p):return comb(n,k)*p**k*(1-p)**(n-k)
def qualifying(n,p):return sum(binom(n,k,p) for k in range(n//2+1,n+1))

def local(phase,policy,steering):
    amp=defaultdict(complex)
    for j,t,a,b in product(range(4),[0,1],[1,-1],[1,-1]):
        x,y=j+1-t,3-j+t
        sig={'copy':a,'reverse':-a,'positive':1,'negative':-1}[policy]
        phase0=phase*(a*sig if steering else 1)
        key=(min(x,3),x==4,min(y,3),y==4,a,sig,b)
        amp[key]+=np.sin(np.pi*(j+1)/5)*a**(1-t)*(phase0*b)**t/(2*np.sqrt(5))
    out=np.zeros(5)
    for k,w in amp.items():
        assert sum(k[:4])==4
        a,s,b=k[4:]
        out+=abs(w)**2*np.array([1,a,b,a*b,s*b])
    check(out[0],1)
    return out
def audit():
    rows=[]
    for policy,steer in product(('copy','reverse','positive','random'),(False,True)):
        choices=['positive','negative'] if policy=='random' else [policy]
        r=sum(np.prod([(1+.6*a*b)/2 for a,b in zip(x,x[1:])])/2*
              local(np.prod(x),mode,steer)/len(choices)
              for x in product((-1,1),repeat=4) for mode in choices)
        for z in (1,-1,1j,-1j):
            check(local(z,'copy',steer)[3],float(V)*z.real)
        w={'copy':1,'reverse':-1}.get(policy,0);c=float(V)*.36
        check(r[3:],np.array([c*w if steer else c,c if steer else c*w]))
        rows.append(dict(policy=policy,steer=steer,B=r[2],AB=r[3],pay=r[4],Q=qualifying(4,(1+r[4])/2)))
    save('controls',rows)
def bounds():
    rows=[]
    for n in (4,6,1024):
        h=n//2;mean=n*P;var=n*P*(1-P);a=int(mean+var/(mean-h))
        nodes=[0,h,n] if a>=n else [h,a,a+1]
        weights=[]
        for i in nodes:
            j,k=[v for v in nodes if v!=i]
            weights.append(((mean-j)*(mean-k)+var)/((i-j)*(i-k)))
        for j,t in enumerate([1,mean,mean**2+var]):
            assert abs(sum(x**j*w for x,w in zip(nodes,weights))-t)<1e-62
        assert min(weights)>=0
        def minor(k):
            if a>=n:return mp.mpf(k)*(k-h)/(n*(n-h))
            return 1-mp.mpf(k-a)*(k-a-1)/((h-a)*(h-a-1))
        assert all(minor(k)<=int(k>h) for k in range(n+1))
        low=sum(w for w,j in zip(weights,nodes) if j>h)
        blind=(1-mp.mpf(comb(n,h))/2**n)/2
        assert (low>blind)==(n>=6)
        fmt=lambda v:mp.nstr(v,25)
        rows.append(dict(r=n,support=str(nodes),weights=' '.join(map(fmt,weights)),copy=fmt(qualifying(n,P)),
            blind=fmt(blind),minPaired=fmt(low),minJoint=fmt(low*5/98),minWindow=fmt(low/64),
            tagBits=4*n))
    save('scale',rows)
def ledger():
    H,R,S,m=graph()
    e,v=eigh(H,driver='evd')
    p=pinched(e,v,1e-11);b=20;d=3
    rows=[]
    for pol,pa in [('copy',float(P)),('reverse',float(1-P)),('blind',.5),('random',.5)]:
        for noisy in (0,1):
            f,err,lost,wrong=(.1,.05,.2,.05) if noisy else (0,0,0,0)
            u=(1-2*err)*pa+err;Q=qualifying(4,u)
            hit=(1-f)*Q
            # Blocked chain 0...b with endpoint launch. Endpoint dephased weight 3/(2(b+2)).
            active=hit*p
            failed=(1-f)*(1-Q)
            early=active[:b].sum()+failed*(1-1.5/(b+2))
            vals=[f,early,failed*1.5/(b+2),active[b],active[b+1:R[0]].sum(),
                active[R[:m]].sum(),active[S[:m]].sum(),active[R[m:]].sum(),active[S[m:]].sum()]
            check(sum(vals),1)
            row=dict(zip('failed prefix blockedEnd eligibleEnd flight rotorBefore latchBefore rotorAfter latchAfter'.split(),vals))
            rows.append(dict(policy=pol,noisy=noisy,p=u,Q=Q,**row,
                correctRead=vals[-1]*(1-lost)*(1-wrong),wrongRead=vals[-1]*(1-lost)*wrong,missing=lost*vals[-1]))
    save('ledger',rows)
    print(rows[0]);print(rows[1]);print(rows[4])
    assert rows[0]['latchAfter']-rows[4]['latchAfter']>.01
    pay=[]
    for k in range(5):
        for j in range(m+1):
            if k<=2 and j>0:continue
            count=max(0,j-d)
            sent=int(k>=3)
            assert 0<=count<=4
            load=2*k-sent;stake=8-2*k
            cell=count;armed=4-count
            assert load+stake+sent+cell+armed==12
            pay.append(dict(K=k,receipt=j,load=load,stake=stake,mechanical=sent,
                chargedSelectors=armed,recoveredCells=cell))
    save('energy',pay)
    q=qualifying(4,P)
    z=sum(k*binom(4,k,P) for k in (3,4))/(4*q)
    print('outside B inference, bits',float(z),float(1+z*mp.log(z,2)+(1-z)*mp.log(1-z,2)))
    hist=[]
    for n in [4,6,1024]:
        # Forecast sign histories and comparator spill may require more distinct states.
        k=n//2+1
        D=2**n*comb(n,k)
        hist.append(dict(r=n,K=k,historyDimension=D,minBits=(D-1).bit_length()))
    save('history',hist)
if __name__=='__main__':audit();bounds();ledger()
