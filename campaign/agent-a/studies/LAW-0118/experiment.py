from observer import *
from apparatus import Body,terminal,calorimeter,specimen
import csv,random,json,gzip
from pathlib import Path
def table(name,rows):
    with open(name+'.csv','w') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def compressed(name,rows):
    Path(name+'.json.gz').write_bytes(gzip.compress(json.dumps(rows,separators=(',',':')).encode(),mtime=0))
def trial(i,data,noise,policy='adaptive',rev=False,dilate=False):
    arms=[Arm(),Arm()]
    bodies=[Body(z) for z in data]
    if dilate:
        for b in bodies:b.x*=Q(7,4)
    t=Q(0);records=[]
    # Global ledger for the prepared source, photons, detectors and emitters.
    # Rest baselines of unused and fresh detector masses are subtracted.
    bank=Q('.69')
    energy=bank+sum(b.en for b in bodies)
    momentum=bodies[0].p-bodies[1].p
    outgoing=[Q(0),Q(0)]
    caught=[Q(0),Q(0)]
    for j in range(12):
        a=choose(arms) if policy=='adaptive' else j%2
        side=1-2*a
        bank-=2*E
        outgoing[0]+=E;outgoing[1]-=side*E
        # State of the complete system while the signal is in flight.
        assert energy==bank+outgoing[0]+caught[0]+E+sum(b.en for b in bodies)
        assert momentum==outgoing[1]+caught[1]+side*E+bodies[0].p-bodies[1].p
        t,y=bodies[a].bounce(t,E)
        assert energy==bank+outgoing[0]+caught[0]+y+sum(b.en for b in bodies)
        assert momentum==outgoing[1]+caught[1]-side*y+bodies[0].p-bodies[1].p
        erased=(i%3==0 and j==0)
        # Independent absorption of two parallel channels. Lost payload goes to a dump.
        marker,payload=y/20,19*y/20
        reading=calorimeter(marker)+calorimeter(payload)
        code=None if erased else (reading*100000+noise[j])//1
        caught[0]+=y;caught[1]-=side*y
        arms[a].add(code)
        for arm,b,initial in zip(arms,bodies,data):
            M,U=arm.bounds()
            assert M.inside(b.M) and U.inside(initial[0]*initial[1])
        label,p,q=decision(arms)
        records.append([a,code,label,*p.endpoints(),*q.endpoints(),float(t),float(y),float(bank)])
        if policy=='adaptive' and label:break
    # Seal all predictions before communicating the release.
    pred=[a.predict() for a in arms]
    wide=decision(arms,I(Q(50,51),Q(51,50)))[0]
    results=[None,None]
    for a in ([1,0] if rev else [0,1]):results[a]=terminal(bodies[a],t)
    clean=[terminal(Body(z),Q(0)) for z in data]
    P=results[0]['F']-results[1]['F']
    P0=clean[0]['F']-clean[1]['F']
    def contains(box,value):return float(box.l)-1e-12<=value<=float(box.h)+1e-12
    assert contains(p,P) and contains(q,P0)
    assert not label or min(P*label,P0*label)>float(guard)
    bank-=2*E+4*K
    assert bank>=0
    totalE=float(bank+outgoing[0]+caught[0]+2*K)+sum(r['pilot']+r['en']+r['F']+r['B'] for r in results)
    totalP=float(outgoing[1]+caught[1])+sum(s*(r['p']-r['pilot']+r['F']-r['B']) for s,r in zip([1,-1],results))
    err=max(abs(totalE-float(energy)),abs(totalP-float(momentum)),*[r['error'] for r in results])
    assert err<1e-9
    for rr,pr in zip(results,pred):
        for field,itv in pr.items():assert contains(itv,rr[field])
    bounds=[{k:v.endpoints() for k,v in pr.items()} for pr in pred]
    exposed=[(a,c) for a,c,*_ in records]
    out=dict(case=i,policy=policy,loss=int(i%3==0),queries=len(records),right=arms[0].n,
             sign=label,wide=wide,impulse=P,unprobed=P0,lo=float(p.l),hi=float(p.h),
             lo0=float(q.l),hi0=float(q.h),spent=float(Q('.69')-bank),error=err,
             lastQuery=float(t),finish=max(r['time'] for r in results))
    return out,dict(inputs=[[float(x) for x in z] for z in data],steps=records,pred=bounds,observed=results),exposed

def run():
    rng=random.Random(1182050)
    out=[];logs=[];inputs=[];channels=[]
    for i,data in enumerate(specimen()):
        noise=[Q(rng.randint(-200,200),1000) for j in range(12)]
        inputs.append([[[str(x) for x in z] for z in data],[str(x) for x in noise]])
        for policy in ('adaptive','alternating'):
            r,log,obs=trial(i,data,noise,policy)
            out.append(r);logs.append(log)
            if i<8:
                z,l,w=trial(i,data,noise,policy,True,True)
                assert obs==w and z['sign']==r['sign'] and r['impulse']==z['impulse']
                assert abs(z['finish']/r['finish']-1.75)<1e-10
            if policy=='adaptive':
                for side,(prediction,measured) in enumerate(zip(log['pred'],log['observed'])):
                    channels.append(dict(case=i,side=side,**measured,**{k+e:v[j] for k,v in prediction.items() for j,e in enumerate(('Lo','Hi'))}))
    table('trials',out);table('channels',channels)
    compressed('histories',logs);compressed('inputs',inputs)
    for pol in ('adaptive','alternating'):
        for subset in ('all','ordinary','close','lost'):
            a=[r for r in out if r['policy']==pol and dict(all=True,ordinary=r['case']<96,close=r['case']>=96,lost=r['loss'])[subset]]
            print(pol,subset,len(a),'signed',sum(bool(r['sign']) for r in a),'wide',sum(bool(r['wide']) for r in a),'mean',sum(r['queries'] for r in a)/len(a),'min/max',min(r['queries'] for r in a),max(r['queries'] for r in a),'flips',sum(r['impulse']*r['unprobed']<0 for r in a))
    print('worst numerical error',max(r['error'] for r in out))
if __name__=='__main__':run()
