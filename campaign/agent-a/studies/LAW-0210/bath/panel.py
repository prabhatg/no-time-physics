from sites import *
ctx.prec=160
def load(src):
    with open(src) as f:
        return [{k:(v if k=='mode' else int(v)) for k,v in row.items()} for row in csv.DictReader(f)]
old=[q['key'] for q in load('old154.csv') if not q['truth'] and q['agree']]
assert len(old)==21
meta=load('original.csv')
assert len(meta)==528 and all(meta[j]['mode']=='poisson' for j in old)
g2={int(k):A(g,12)/10**22 for k,g,*v in map(str.split,open('moments.log'))}
def floor(x,p=9):return int((x*10**p).lower().floor().unique_fmpz())
def ceil(x,p=9):return -floor(-x,p)
def bounds(G,tag):
    m=A(tag)/100
    e=(m*m-A('.02')).sqrt();E=(m*m+A('.02')).sqrt()
    def one(r):
        t=2*r*(A(1)/4).atanh()
        a=m*t;b=E*t
        assert 0<a<b<A('1.31')
        y=1+2/((2*A.pi()*r*e).exp()-1)
        x=1+2/((2*A.pi()*r*E).exp()-1)
        return (t*t*a*(e*t)*(1-a*a/6)*(1-b*b/6),t*t*a*b,
                t*t*x*(1-(a*a+b*b)/4),t*t*y)
    # Arb decimal overflow safety. Bound probabilities per site separately.
    v=[]
    for g in G:
        l,h,x,y=map(sum,zip(*map(one,g)))
        upper=h/x
        if not v:assert upper<2
        else:upper=A(0)
        v.append((l/y,upper/(1-(upper/2)**2),B*y*g2[tag]))
    return v[1][0]/v[0][1],(v[1][2]*v[0][2])**2,v[1][2]
def compare(G):
    if not all(G):return [-1,-1,-1,-1]
    a,b,c=bounds(G,150);d,e,f=bounds(G,199)
    p=b*e
    return [floor(a),floor(d),ceil(p.log()/A(10).log(),0),ceil(f)]
def score(rate):
    x,y=rate
    return [int(max(abs(x/2-1),abs(y/2-1))<A('.1')),int(max(rate)<min(rate)*A('1.01'))]
def prob(x):return 1/(1+x.exp())
def logit(x):return ((1-x)/x).log()
def swap(G,i):
    if not all(G):return [-1]*20
    ys=[];R=[A('.5'),A(1)]
    for k in [4,6]:
        odds=[]
        for g in G:
            f=sum(prob(2*A.pi()*r*k/10) for r in g)/len(g)
            odds.append(logit(f))
        ys.append(odds[1]/odds[0])
    block=[*map(floor,ys),*score(ys)]
    for mult in [1,512]:
        z=[];events=[]
        for k in [4,6]:
            rng=np.random.default_rng([210,i,k,mult])
            odds=[]
            for g,r in zip(G,R):
                trials=2*B*len(g)*mult
                f=prob(2*A.pi()*r*k/10)
                e=int(rng.binomial(trials,float(f)))
                events.append(e)
                if e<=0 or e*2>=trials:odds.append(None)
                else:odds.append(logit(A(e)/trials))
            if None in odds:z.append(None)
            else:z.append(odds[1]/odds[0])
        block.extend(events)
        block.extend([-1]*4 if None in z else [*map(floor,z),*score(z)])
    return block
if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    hdr='key d n r mode old near far lo150 lo199 log10ceil far199ceil unc4 unc6 uncLapse uncAgree'.split()
    for flag in ('x1','x512'):
        hdr.extend(flag+c for c in 'n4 f4 n6 f6 ratio4 ratio6 lapse agree'.split())
    w.writerow(hdr)
    for i,s in enumerate(meta):
        G=radii(s)
        record=[i,s['d'],s['n'],s['r'],s['mode'],int(i in old),*map(len,G),*compare(G),*swap(G,i)]
        assert len(record)==len(hdr)
        w.writerow(record)
