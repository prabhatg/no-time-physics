from sites import A,ctx,radii,np,csv
ctx.prec=160
pi=A.pi()
betaref=pi*A(2).sqrt()
tol=A(124)/100000
def floor(x):
    return int(x.floor().unique_fmpz())
def tick(x):
    return floor(x*10**9)
def read():
    return [{k:(v if k=='mode' else int(v)) for k,v in q.items()} for q in csv.DictReader(open('panel.csv'))]
def channel(r,side,k,ref):
    R=A(1+side)/2
    omega=A(k)/10*(A(23)/20 if side else A(1))
    y=(betaref*r/R if ref else 2*pi*r)*omega
    return y,omega*r/R
def shell(y,n):
    m=n+n//16
    K=floor((m-1)/(y.exp()-1)+A('.5'))
    U=K+m-1
    assert K>1 and U<10**9 and m<10**9
    return m,K,U
def estimate(pairs,n):
    if not pairs or any(min(q)==0 or max(q)==n for q in pairs):
        return None
    return sum((A(s)/n).log()/(A(t)/n).log() for s,t in pairs)/len(pairs)
def run(q,gaps,G,mult,det):
    n=32768*mult
    out=[]
    ratios=[]
    for gap in gaps:
        rng=np.random.default_rng([211,q['key'],gap,mult])
        vals=[]
        for side,sites in enumerate(G):
            counts=[]
            for i,r in enumerate(sites):
                pair=[]
                for ref in [0,1]:
                    y,ω=channel(r,side,gap,ref)
                    m,K,U=shell(y,n)
                    h=int(rng.hypergeometric(K,m-1,n))
                    pair.append(h)
                    if q['old']:
                        det.writerow([q['key'],mult,gap,side,i,ref,tick(r),tick(ω),tick(y),m,K,n,h])
                counts.append(pair)
            vals.append(estimate(counts,n))
            out.extend(map(sum,zip(*counts)) if counts else [0,0])
        ratios.append(None if None in vals else vals[1]/vals[0])
    out.extend([-1 if z is None else tick(z) for z in ratios])
    if None in ratios:return out+[0,0]
    e=max(abs(v/2-1) for v in ratios)
    d=max(ratios)/min(ratios)-1
    assert e<A('.1') or e>A('.1')
    assert d<A('.01') or d>A('.01')
    return out+[int(e<A('.1')),int(d<A('.01'))]
if __name__=='__main__':
    M=[1,512,4096]
    rows=read()
    assert len(rows)==528 and sum(q['old'] for q in rows)==21
    with open('scores.csv','w') as f,open('sites.csv','w') as h:
        w=csv.writer(f,lineterminator='\n')
        d=csv.writer(h,lineterminator='\n')
        d.writerow('key mult gap side site ref r9 centerFreq9 log9 M K n occupied'.split())
        w.writerow('key old mode near far mult l4n r4n l4f r4f l6n r6n l6f r6f farNear4e9 farNear6e9 truth agree'.split())
        for q in rows:
            G=radii(q)
            for t in M:
                w.writerow([q['key'],q['old'],q['mode'],*map(len,G),t,*run(q,[4,6],G,t,d)])
