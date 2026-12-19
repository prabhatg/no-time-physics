"""Independent pooled ratios with influence errors. A rate always states its averaging convention."""
from history import log
from flint import ctx,arb as A
import numpy as np
from collections import defaultdict
ctx.prec=160
data=defaultdict(list)
for row in open('pairs.log'):
    a=row.split()
    if a[0]=='run':data[int(a[1]),int(a[2])].append(list(map(float,a[4:])))
flags=[];allz=[]
for (n,b),X in data.items():
    assert len(X)==512
    p=np.array(X).T
    count,color,field,weak=p[:4]
    weight=np.exp(-color)
    sigma=.15*n
    S=A(n)*3/20
    target=-S/(2*A.pi())*(1-(-A.pi()/S).exp()).log()
    log('target n sigma rate crossing',n,S.str(10),target.str(12),(2/S).str(10))
    if b==1:base={}
    def err(d):return np.std(d,ddof=1)/np.sqrt(len(d))
    def report(key,y,d,ref=None):
        e=err(d)
        if b==1:base[key]=(y,e)
        q,s=base[key]
        z=(y-q)/max(1e-14,np.hypot(s,e))
        fail=abs(y-q)>6*np.hypot(s,e)+1e-8
        if b>1:allz.append(abs(z))
        if fail:flags.append((key,n,b,z))
        log('result',n,b,key,y,e,z,int(fail),ref)
    for name,h in [('field',field),('vortex',color/3)]:
        a=np.exp(-h)
        report(name+'-log',np.mean(h)/8,h/8,float(target))
        report(name+'-survival',-np.log(a.mean())/8,-a/(8*a.mean()),float(target))
    report('weak',weak.mean()/8,weak/8)
    report('P0',weight.mean(),weight)
    log('range ESS',n,b,count.min(),count.max(),weight.sum()**2/(weight@weight))
    j=4
    for R in [1,2,4,7,8]:
        prev=None
        for T in [.25,.5,1]:
            N,W=p[j:j+2];j+=2
            mu=np.exp(-sigma*R*T);cap=np.exp(-min(2,sigma*R)*T)
            a=weight/weight.mean()
            raw=np.mean(a*W);delta=a*(W-raw)
            cv=raw-W.mean()+mu;d=delta-W
            tag=str(R)+'/'+str(T)
            report('N'+tag,N.mean(),N,n*R*T)
            report('W'+tag,raw,delta,mu)
            report('cv'+tag,cv,d,mu)
            log('curve n b R T minN maxN value SE cap rejected-cap rejected-line',n,b,R,T,N.min(),N.max(),cv,err(d),cap,int(abs(cv-cap)>6*err(d)+1e-8),int(abs(cv-mu)>6*err(d)+1e-8))
            if prev:
                t0,m,e=prev
                if cv>6*err(d) and m>6*err(e):
                    slope=np.log(m/cv)/(T-t0);se=err(e/m-d/cv)/(T-t0)
                    log('slope n b R T value SE cap line',n,b,R,T,slope,se,min(2,sigma*R),sigma*R)
                else:log('unresolved',n,b,R,T)
            prev=T,cv,d
log('boost total max flags',len(allz),max(allz),len(flags))
for x in flags:print('flag',*x)
