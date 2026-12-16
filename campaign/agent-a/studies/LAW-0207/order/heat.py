from trials import rows
from model import A,cases,tick
from sites import radii
import csv,sys
budget=32768
eta=2*(A(1)/4).atanh()
# Return one inverse temperature per species, plus log probability of silence
def statistics(group,m,G,exposure):
    vals=[]
    for r in group:
        v=(2*A.pi()*m*r).exp()
        width=G*(v+1)/(v-1)
        t=eta*r*exposure
        W=(1-(-width*t).exp()) if exposure>0 else A(1)
        up=W/(v+1)
        down=v*up
        assert (down-up*v).contains(0) and 0<up<down<1
        vals.append((up,down,(1-up).log(),(1-down).log()))
    u,d,a,b=[sum(seq) for seq in zip(*vals)]
    return (d/u).log()/m,a,b
def compare(near,far,e):
    if not near or not far:return [-1]*4+[0]
    probs=A(1)
    ratios=[]
    for tag,G in cases:
        a,b=[statistics(g,A(tag)/100,G,e) for g in [near,far]]
        ratios.append(b[0]/a[0])
        for s in a[1:]+b[1:]:
            probs*=1-(s*budget).exp()
    err=max(abs(r/2-1) for r in ratios)
    gap=max(ratios)/min(ratios)-1
    assert err>A('.1') or err<A('.1')
    assert gap>A('.01') or gap<A('.01')
    return [*map(tick,ratios),int(err<A('.1')),int(gap<A('.01')),int((probs*10**20).upper().ceil().unique_fmpz())]
if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('key mode r wrong exposure2 eligible ratio199 ratio150 both agree readable'.split())
    for i,q in enumerate(rows('original.csv')):
        a,b=radii(q)
        for j in (0,2,1):
            w.writerow([i,q['mode'],q['r'],int(q['agree']==1 and q['lapse']==0),j,len(a)+len(b),*compare(a,b,A(j)/2)])
