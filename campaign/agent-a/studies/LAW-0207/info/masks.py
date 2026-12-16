import csv,sys
from therm import radii
from fractions import Fraction as F
def read(file):
    return [{k:v if k=='mode' else int(v) for k,v in line.items()} for line in csv.DictReader(open(file))]
def box(R,delta):
    return max(R)/(1+delta),min(R)/(1-delta)
def answer(x):return F(9,5)<=x<=F(11,5)
def generate():
    from flint import arb as A
    for i,(q,p) in enumerate(zip(read('original.csv'),read('data.csv'),strict=True)):
        assert all(q[k]==p[k] for k in ['mode','d','n','r','near','far'])
        if q['mode']!='poisson' or not q['r'] or q['lapse']!=0 or q['agree']!=1:continue
        x=F(p['localRatio'],10**10)*F(52,49)
        assert answer(x)==answer(x+F(52,49*10**10))
        a,b=radii(q)
        l,u=box(a,A(1)/2)
        j,k=box(b,A(1)/4)
        assert l<A(1)/2<u and j<1<k
        lo,hi=j/u,k/l
        assert 9*hi<11*lo or 9*hi>11*lo
        yield [i,q['d'],q['n'],q['r'],p['pooledLapse'],p['pooledAgree'],p['localLapse'],int(answer(x)),int(9*hi<11*lo),int((lo*10**8).lower().floor().unique_fmpz()),int((hi*10**8).upper().ceil().unique_fmpz())]
if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('key d n r truth agree local corrected certified lower upper'.split())
    w.writerows(generate())
