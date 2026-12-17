from flint import arb as A,ctx
from itertools import combinations
ctx.prec=176
base=A(9)/40960000
raw={}
for r in open('fourier.log'):
    m,d,p,q=map(int,r.split())
    raw[m,d]=[(A(2*x+1)+A(0,1))/(2*10**24) for x in (p,q)]
def tick(x):return int(x.lower().floor().unique_fmpz())
for step in [1,2]:
    laws={(0,0):[A(1),A(0),A(0)]}
    for (m,d),(p,q) in raw.items():
        if d%step==0 and d//step<=60:laws[m,d//step]=[p.sqrt(),q.sqrt(),(1-p-q).sqrt()]
    assert len(laws)==181
    for mode in ['all','D1','fixed-mass']:
        pairs=[]
        for i,j in combinations(laws,2):
            if mode=='D1' and max(i[1],j[1])>1:continue
            if mode=='fixed-mass' and i[0]!=j[0]:continue
            delta=base*(1-sum(x*y for x,y in zip(laws[i],laws[j])))
            assert delta>0
            pairs.append((delta,i,j))
        delta,i,j=min(pairs)
        assert all(d>delta for d,x,y in pairs if (x,y)!=(i,j))
        N=tick((A('0.19').log()/(2*(1-delta).log())))
        K=tick(((A('.045')/(37249*180)).log()/(1-delta).log()).upper())+1
        assert (1-delta)**(2*N)>A('.19')
        assert 37249*180*(1-delta)**K<A('.045')
        print(step,mode,i,j,'gap 1e-24',tick(delta*10**24),'impossible',N,'sufficient',K)
