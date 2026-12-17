import csv,sys
import numpy as np
from sprinkle import draw
from rate import A,rate,spec
from flint import ctx
from functools import lru_cache
import shell,extended
ctx.prec=185
h=rate(spec,'T')*A.pi()*2/3
def source(path):
    return [{k:v if k=='mode' else int(v) for k,v in row.items()} for row in csv.DictReader(open(path))]
def clicks(tags,B,rng):
    # Codes 1 and 2 identify each counter, 3 both. Every accepted
    # event costs one quantum even if it carries two labels.
    n=len(tags)
    live=rng.random(n)<.5
    slots=np.floor(rng.random(n)*B).astype(int)
    u=rng.random(n)
    order=np.argsort(slots+u)
    order=order[live[order]]
    C=3*B//4
    wanted=slots[order]
    indices=np.unique(wanted,return_index=True)[1]
    ids=order[indices[:C]]
    a=np.array(tags,dtype=int)[ids]
    assert len(set(slots[ids]))==len(ids)==min(C,len(set(wanted)))
    return len(ids),int((a&1>0).sum()),int((a&2>0).sum()),len(order),len(indices)
@lru_cache(None)
def invert(K,B,cal):
    if K==0 or cal and K==B*3//4:return None
    return -(A(1)-A(K)/B).log()*(2*B) if cal else A(2*K)
def gate(x,y,hx,hy,t):
    if x is None or y is None:return -1
    e=abs((x*hy/(y*hx)).root(t)/A(2).sqrt()-1)
    assert e<A('.1') or e>A('.1')
    return int(e<A('.1'))
def thermal(x,y):
    if x is None or y is None:return [-1]*7
    pre=100*y/x+A(1)/2
    z=pre.floor().unique_fmpz()
    if z is None:
        # Exact tie only if the two vacancy fractions raised to
        # appropriate integer powers are identical. Caller verifies.
        return None
    return fmark(int(z))
@lru_cache(None)
def fmark(z):
    if z==0:return [0]+[-1]*6
    fn=extended.run if z<25 else shell.run
    return [z,*fn(z,10**7)]
def arm(x,i,j,k,H,t):
    if x is None or not i*j:return -1
    def tag(n):
        a=(x*n*2**t)/(2*k*H)
        if a>1:return None
        if a==1:return A(0)
        assert a<1
        return (1-a.root(t//2)).sqrt()
    w,z=tag(i),tag(j)
    if w is None or z is None:return -1
    v=abs((z-w)*25/6-1)
    assert v>A('.1') or v<A('.1')
    return int(v<A('.1'))
def original(q):
    p,_,marks=draw(q['d'],q['n'],q['r'],q['mode'])
    X=np.rint(p[marks==4]*10**7).astype('int64')
    u=(X[:,0]-10**7)**2-(X[:,2:]**2).sum(axis=1)
    ta=u>(X[:,1]-7400000)**2
    tb=u>(X[:,1]-9800000)**2
    assert ta.sum()==q['inner'] and tb.sum()==q['outer']
    return list(ta[ta|tb]+2*tb[ta|tb])
def evaluate(key,q,old):
    b=1 if old else q['b']
    tags=original(q) if old else [1]*q['Aonly']+[2]*q['Bonly']+[3]*q['AB']
    channels=['S','M','near','far','union','C','E']
    t=q['t'] if old else 4
    hs,hm,hc,he=[q[k] for k in ('hS','hM','hC','hE')] if old else [1,1,1,2*h*b]
    for B in sorted(set([128,128*b])):
        counts={}
        out=dict(row=key,mode=q.get('mode','ladder'),r=q['r'],b=b,B=B)
        paid=live=full=attempts=0
        for ch,k in enumerate(channels):
            data=tags if k=='union' else [1]*q.get(k,0)
            rng=np.random.default_rng([206,key,ch,0])
            w,i,j,n,g=clicks(data,B,rng)
            attempts+=len(data);paid+=w;live+=n;full+=g
            counts[k]=w
            out[k]=w
            if k=='union':
                out['inner']=i;out['outer']=j
        out.update(attempts=attempts,efficient=live,occupied=full,paid=paid)
        for cal in ([0,1] if B==128 else [1]):
            y={k:invert(w,B,cal) for k,w in counts.items()}
            time=gate(y['S'],y['M'],hs,hm,t)
            radar=gate(y['C'],y['E'],hc,he,t) if old else -2
            length=arm(y['union'],out['inner'],out['outer'],out['union'],he,t)
            th=thermal(y['near'],y['far'])
            if th is None:
                assert cal
                z=int(float(100*y['far']/y['near']+.5)+.5)
                assert (B-out['far'])**200*B**(2*z-1)==(B-out['near'])**(2*z-1)*B**200
                th=fmark(z)
            status=dict(cal=cal,time=time,radar=radar,length=length,step=th[0],T1=th[1],T2=th[2],T3=th[3],
                        wrongBose=th[4],lapse=th[5],agree=th[6],joint=min(time,length,th[5],th[6],q.get('dim',1)))
            yield out|status
if __name__=='__main__':
    before=source('original.csv')
    after=source('ladder.csv')
    writer=None
    for k,q in enumerate(before+after):
        for row in evaluate(k,q,k<len(before)):
            if writer is None:
                writer=csv.DictWriter(sys.stdout,fieldnames=row,lineterminator='\n')
                writer.writeheader()
            writer.writerow(row)
