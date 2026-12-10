"""Analyze observable samples and paired records without using any switch values."""
from collections import defaultdict
from math import fsum,sqrt
import csv
def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def save(name,data):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n')
        w.writeheader();w.writerows(data)
def parse(name):
    d=defaultdict(dict)
    for x in rows(name):
        d[x['world'],x['route'],x['group']][x['left'],x['right']]=float(x['mass'])
    for law in d.values():assert abs(fsum(law.values())-1)<1e-10
    return d

def live(x):return x!='X'
def call(x):return x[0] in 'ISD'
def R(x):return int(x[-1]=='1')
def A(x):return (64*int(x[1]) - 10) if x[0]=='D' else 0
def f(law,func):return fsum(v*func(l,r) for (l,r),v in law.items())
def stats(law,c):
    l=f(law,lambda x,y:live(x))
    pair={(x,y):w for (x,y),w in law.items() if live(x) and live(y)}
    p=fsum(pair.values())
    first=f(law,lambda x,y:A(x))/l
    second=f(law,lambda x,y:A(x)**2)/l
    joint=f(pair,lambda x,y:A(x)*A(y))/p
    cov=joint-f(pair,lambda x,y:A(x))*f(pair,lambda x,y:A(y))/p**2
    rr=f(pair,lambda x,y:R(x)*R(y))
    return dict(control=f(c,lambda x,y:int(x)), both_control=c['1','1'], both=p,
        left_only=fsum(w for (x,y),w in law.items() if live(x) and not live(y)),
        right_only=fsum(w for (x,y),w in law.items() if live(y) and not live(x)),
        neither=law['X','X'],call=f(law,lambda x,y:call(x))/l,
        silent=f(law,lambda x,y:x[0]=='?')/l,wrong=f(law,lambda x,y:x[0] in 'IS')/l,
        mean=first,variance=second-first**2,cov=cov,returned=f(law,lambda x,y:R(x))/l,
        both_return=rr/p,joint_calls=f(pair,lambda x,y:call(x)*call(y))/p,both_return_issued=rr)
def delta(u,v):
    assert u.keys()==v.keys()
    return max(abs(u[i]-v[i]) for i in u)

def population():
    pairs=parse('pairs');cal=parse('controls')
    tests=[];forecasts={}
    for h in rows('forecast'):
        w=h.pop('world');route=h.pop('route');group=h.pop('group')
        k=w,route,group
        forecasts[k]={key:float(v) for key,v in h.items()}
        actual=stats(pairs[k],cal[k])
        assert actual.keys()==h.keys()
        for metric,v in actual.items():
            target=float(h[metric]);e=abs(target-v)
            tests.append(dict(world=w,route=route,group=group,metric=metric,
                expected=target,actual=v,absolute_error=e,status='pass' if e<1e-10 else 'fail'))
    save('scores',tests)
    invariants=[]
    for scope,d in [('body',pairs),('control',cal)]:
        for (w,r,g),law in d.items():
            if w!='source':continue
            for other in (['bank','tag'] if r=='straight' else ['tag']):
                invariants.append(dict(scope=scope,route=r,group=g,compare='source vs '+other,
                      maximum_gap=delta(law,d[other,r,g])))
    save('aliases',invariants)
    assert max(row['maximum_gap'] for row in invariants)<1e-10
    assert abs(cal['source','crossed','source']['1','1']-cal['bank','crossed','source']['1','1']-9/64)<1e-10
    print(len(tests),'population checks.',sum(t['status']=='fail' for t in tests),'failed.',
          len(invariants),'full pair aliases verified.')
    return forecasts

def exposure(h):
    dist=defaultdict(list)
    for x in rows('blocks'):
        dist[x['world'],x['trial']].append((x['L0'],x['R0'],x['R1'],float(x['prob']),int(x['count'])))
    out=[];cross=[];summary=[]
    for (world,trial),data in dist.items():
        metrics=[('control',int,'both_control')] if trial=='control' else [
            ('score',lambda x:A(x)*16/5,'cov'),('return',lambda x:R(x)*16/5,'both_return')]
        n=sum(x[-1] for x in data)
        assert n==(200000 if trial=='control' else 64000000)
        if trial=='body':
            for group,j in [('source',1),('bank',2)]:
                row=dict(world=world,group=group,issued=n)
                for label,u,v in [('both',1,1),('left_only',1,0),('right_only',0,1),('neither',0,0)]:
                    row[label]=sum(x[-1] for x in data if live(x[0])==u and live(x[j])==v)
                row['both_call']=sum(x[-1] for x in data if call(x[0]) and call(x[j]))
                row['both_return']=sum(x[-1] for x in data if R(x[0]) and R(x[j]))
                summary.append(row)
        hist={}
        for metric,fn,key in metrics:
            terms=[(fn(l)*(fn(r)-fn(t)),p,k) for l,r,t,p,k in data]
            target=h[world,'crossed','source'][key]-h[world,'crossed','bank'][key]
            mu=fsum(x*p for x,p,k in terms)
            assert abs(mu-target)<1e-10
            var=fsum((x-mu)**2*p for x,p,k in terms)
            se=sqrt(var/n);est=fsum(x*k for x,p,k in terms)/n
            z=(est-target)/se
            out.append(dict(world=world,metric=metric,expected=target,variance=var,estimate=est,
                            n=n,se=se,z=z,warning=abs(z)>4.5))
            hist[metric]=[(x-mu,p) for x,p,k in terms]
        for m,a in hist.items():
            for k,b in hist.items():
                cov=fsum(x*y*p for (x,p),(y,_) in zip(a,b))
                cross.append(dict(world=world,trial=trial,i=m,j=k,block_cov=cov,mean_cov=cov/n))
    save('contrasts',out);save('covariance',cross);save('admissions',summary)
    print('Maximum abs z %.4f. Warnings %d.'%(max(abs(x['z']) for x in out),sum(x['warning'] for x in out)))
if __name__=='__main__':exposure(population())
