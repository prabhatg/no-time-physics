"""Extend LAW-0044 to a local mixed bath, explicit keyed reports and finite counts."""
from physics import np,seed,pb,route,present,reader,flag,check,emit
from fractions import Fraction
import itertools,csv
from collections import defaultdict

L='ISD'
ADMIT=5/16
def table(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def val(x):return float(Fraction(x))
def exchange(x,i=7,j=8):
    return x.reshape([2]*9+[-1]).swapaxes(i,j).reshape(x.shape)
def act(m,x):
    return (m@x.reshape(256,-1)).reshape(x.shape)
def norm(x):return float(np.sum(x*x))
def experiment():
    init=np.kron(seed,np.eye(2)/np.sqrt(2))
    check(exchange(exchange(init))-init)
    assay={}
    for ref in ['real','bath']:
        v=init if ref=='real' else exchange(init)
        assay[ref]=norm(act(flag,v))
    assert abs(assay['real']-1)<1e-10 and abs(assay['bath']-.25)<1e-10
    rows=[]
    for t,link,ref in itertools.product(L,present,assay):
        path=present[link]@route[t]
        x=act(path,init)
        if ref=='bath':x=exchange(x)
        total=0.
        for a,m in reader.items():
            post=act(m,x)
            sing=act(flag,post)
            for w,state in [(1,sing),(0,post-sing)]:
                mass=norm(state);total+=mass
                if ref=='bath':state=exchange(state)
                returned=norm(act(pb,act(path.T,state)))
                assert -1e-10<=returned<=mass+1e-10
                rows.append(dict(truth=t,link=link,reference=ref,label=a,w=w,mass=mass,recovery=returned))
        assert abs(total-1)<1e-10
    emit('elementary.csv',rows)
    return rows,assay

def report(world,wiring,v,rows):
    # Only the apparatus uses hidden settings. The reported summary has no truth input.
    wire=[val(world[k]) for k in ('gI','gS','gD')]
    retained=defaultdict(float)
    recovered=0.
    keys=[0] if wiring=='direct' else [0,1,2]
    for e in rows:
        truth,source,w=e['truth'],e['label'],e['w']
        q=val(world['y' if truth=='D' else 'x'])
        weight=val(world[truth])*(q if e['link']=='spare' else 1-q)*(v if e['reference']=='real' else 1-v)
        recovered+=weight*e['recovery']
        p=weight*e['mass']
        if source=='?':
            retained['?',w,'silent']+=p
            continue
        a=L.index(source)
        for k in keys:
            line=(a+k)%3
            g=wire[line if world['gate']=='line' else a]
            label=L[(line-k)%3]
            assert label==source
            retained[label,w,'right' if label==truth else 'wrong']+=g*p/len(keys)
            retained['?',w,'loss']+=(1-g)*p/len(keys)
    assert abs(sum(retained.values())-1)<1e-10
    return retained,recovered

def main():
    rows,assay=experiment()
    worlds=table('worlds')
    rng=np.random.Generator(np.random.PCG64(451217))
    trials=[];controls=[];budget=[];draws=[]
    for g in ('1','1/2','1/4','0'):
        v=val(g)
        c=v*assay['real']+(1-v)*assay['bath']
        ncal=50000
        n=320000
        pos=int(rng.binomial(ncal,min(c,1.)))
        controls.append(dict(v=g,cal=c,issued=ncal,singlet=pos,other=ncal-pos,tokens=3*ncal))
        for world,wiring in itertools.product(worlds,['direct','keyed']):
            a=dict(world=world['world'],wiring=wiring,v=g)
            outcomes,r=report(world,wiring,v,rows)
            keys=sorted(outcomes)
            prob=[1-ADMIT]+[ADMIT*outcomes[k] for k in keys]
            assert min(prob)>=0 and abs(sum(prob)-1)<1e-10
            counts=rng.multinomial(n,prob)
            trials.append(dict(**a,issued=n,rejected=counts[0],admitted=n-counts[0]))
            for key,count in zip(keys,counts[1:]):
                name,w,status=key
                p=outcomes[key]
                draws.append(dict(**a,label=name,singlet=w,status=status,conditional=p,issued_probability=p*ADMIT,count=count))
            used=13+ADMIT*(19+3*(wiring=='keyed'))
            budget.append(dict(**a,supplied=35,waste=used,unspent=35-used,bit=ADMIT,code=ADMIT,
                               key_cell=ADMIT*(wiring=='keyed'),loss_bit=ADMIT,reject=1-ADMIT,
                               recovery=r,issued_return=r*ADMIT,issued_fail=(1-r)*ADMIT))
    emit('calibration.csv',controls);emit('trials.csv',trials)
    emit('ledger.csv',budget);emit('events.csv',draws)
    print(len(rows),'quantum branches,',len(trials),'channel settings,',len(draws),'record categories.')
    print('Total issued:',sum(a['issued'] for a in trials),'and',sum(a['issued'] for a in controls),'controls.')
if __name__=='__main__':main()
