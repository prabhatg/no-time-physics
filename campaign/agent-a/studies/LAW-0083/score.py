from apparatus import issue
from issue import digest,convert
from infer import estimate
from itertools import product
import numpy as np,json
from collections import defaultdict
stats=defaultdict(list)
fail=[]
def test(name,value,lim=1e-10,low=-1):
    val=float(np.max(np.abs(value)))
    stats[name].append(val)
    if not low<val<lim:fail.append([z,k,l,name,val])
def unpack(d):
    return {k:complex(*x) if isinstance(x,list) else x for k,x in d.items()}
def read(y):
    a=np.array(y['ports'])
    return 2*np.mean(np.exp(-2j*np.pi*np.arange(len(a))/len(a))*(a[:,1]-a[:,0]))
rows=[]
store={}
groups=defaultdict(lambda:np.zeros(5,complex))
eps=np.array(list(product([1e-4,-1e-4,1e-4j,-1e-4j],repeat=4)))
for i,(item,locked) in enumerate(zip(json.load(open('forecast.json')),json.load(open('predictions.json')),strict=True)):
    z=item['case']
    k,l=item['writer']
    M,c,b,o,s,a,mode=z
    assert locked['z']==z and locked['bits']==[k,l]
    f=unpack(item['forecast'])
    p=unpack(locked['p'])
    data=issue(z,k,l)
    assert digest(data)==locked['hash']
    out=issue(z,k,l,target=True)
    F=read(out)
    h,g,v,w=[p[q] for q in ['H','HJ','C','CJ']]
    test('calibration',np.array([v,w])-np.array([complex(*u) for u in locked['cal']]))
    test('ledger',max(data['err'],out['err']))
    test('weight',f['prob']-data['prob'])
    test('signal',F-f['F'])
    test('forecast',F-p['full'])
    for key in ['H','HJ','C','CJ','success']:test('calculated',p[key]-f[key])
    test('secondSuccess',p['other']-.1)
    test('diskOverflow',max(0,abs(F-p['center'])-p['radius']))
    test('corners',(h+eps[:,0])*(v+eps[:,1])+(g+eps[:,2])*(w+eps[:,3])-F,.001)
    if c==1:test('dark',data['plain']['order'][0][1])
    if mode in ('sham','undo','swap','full'):test('rest',F-h*v)
    if mode=='full':test('exact',F)
    if mode in ('memory','open') and c<1:
        test('plainMiss',F-h*v,10,.05)
        test('tight',abs(F-h*v)-p['radius'])
    if mode=='swap':
        test('blankContrast',abs(F)-a*c/(16*data['prob']))
    if mode=='undo': test('restored',abs(F)-c/(16*data['prob']))
    test('bypassError',F-h,10)
    groups[tuple(z)]+=data['prob']*np.array([1,F,F*(2*k-1)*(2*l-1),p['full']*(2*k-1)*(2*l-1),8*(k+l)])
    if M==4 and o==s==1 and a==.6 and mode=='memory':
        for N,typ,tag,limit in [(8,np.complex128,'refinement',1e-10),(4,np.complex64,'reduced',1e-5)]:
            q=issue(z,k,l,N,typ)
            u=issue(z,k,l,N,typ,True)
            test(tag,max(q['err'],u['err'],abs(estimate(q)['full']-F),abs(read(u)-F)),limit)
    match=[data['prob'],*data['kinetic'],*data['loss'],data['spare'],
           *np.ravel(data['plain']['scan']),*np.ravel(data['plain']['order'])]
    key=M,o,a,mode,k,l
    if s==1:store[key]=(match,F)
    else:
        previous,ref=store[key]
        test('matched',np.array(match)-previous)
        if mode in ('memory','open') and c<1:test('split',F-ref,10,.1)
    rows.append(dict(id=i,ports=out['ports'],F=F,expected=p['full'],plain=p['center'],radius=p['radius'],
                     kinetic=data['kinetic'],loss=data['loss'],spare=data['spare'],ground=float(np.mean(np.array(out['ports'])[:,0]))))
    if k==l==1:
        n,avg,weighted,pred,heat=groups[tuple(z)]
        test('ensemble',max(abs(n-1),abs(avg),abs(weighted-f['weighted']),abs(weighted-pred),abs(heat-8)))
for angle in (0,np.pi/2,np.pi):
    for r in range(4):
        pos=np.array([0,0])
        for u in [r,r+round(2*angle/np.pi)]:pos+=[(1,0),(0,1),(-1,0),(0,-1)][u%4]
        test('spatial',pos@pos-2-2*np.cos(angle))
        if angle:test('unsignedMiss',pos@pos-4,10,.5)
json.dump(rows,open('records.json','w'),default=convert,separators=(',',':'))
print(json.dumps(dict(fail=fail,metrics={k:[len(v),min(v),max(v)] for k,v in stats.items()}),indent=1))
