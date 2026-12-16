"""Ideal Poisson limits. CDF tails retained as right-side error."""
from rate import A,spec,rate
from flint import ctx
from functools import lru_cache
from shell import run
from collections import Counter
import csv
ctx.prec=175
class Poisson:
    def __init__(self,u):
        self.u=u
        z=int((u+14*u.sqrt()+80).upper().ceil().unique_fmpz())
        w=(-u).exp()
        self.p=[w]
        self.c=[w]
        for k in range(1,z+1):
            w=w*u/k
            self.p.append(w)
            self.c.append(self.c[-1]+w)
        # Tail starts at z+1, remaining ratios are at most u/(z+2)
        self.tail=w*u/(z+1)/(1-u/(z+2))
        assert u<z and self.tail<A('1e-30') and self.c[-1]<=1+A('1e-30')
    def index(self,k):
        return self.c[min(k,len(self.c)-1)] if k>=0 else A(0)
    def interval(self,lo,hi):return self.index(hi)-self.index(lo-1)
def countprob(h):
    # At fixed M sum over S passing the two integer inequalities
    s=Poisson(h*(A(12)/25)**4)
    m=Poisson(s.u/4)
    p=sum(w*s.interval((4*9**4*i+9999)//10000,4*11**4*i//10000) for i,w in enumerate(m.p) if i)
    return p+A(0,(s.tail+m.tail).upper())
def armprob(h):
    a=A(1279161)/50000000
    d=A(9801)/50000000
    u=A(234639)/1250000000
    # B count v, conditional common count Binomial(v,q). Add independent A-only.
    m=Poisson(2*h*d)
    s=Poisson(2*h*(a-u))
    q=u/d
    total=A(0)
    for v,p in enumerate(m.p):
        if not v:continue
        assert 4*v<h
        y=(1-2*(A(v)/h).sqrt()).sqrt()
        # low<=y-x<=high where x^2=1-2 sqrt(U/h).
        L=y-A(33)/125
        H=y-A(27)/125
        assert L>0
        lo=int((h*(1-H*H)**2/4).ceil().unique_fmpz())
        hi=int((h*(1-L*L)**2/4).floor().unique_fmpz())
        assert 0<lo<hi and hi<h/4
        w=(1-q)**v
        c=z=A(0)
        for i in range(v+1):
            c+=w
            z+=w*s.interval(lo-i,hi-i)
            w=w*(v-i)*q/((i+1)*(1-q))
        assert c.contains(1)
        total+=p*z
    return total+A(0,(s.tail+m.tail).upper())
def thermal(h):
    # Bound error using a prespecified sufficient region in the step variable
    assert all(run(k,10**7)[-2:]==[1,1] for k in range(185,216))
    near=Poisson(2*h*(A(1)/4).atanh()/8/(2*A.pi()/3))
    far=Poisson(2*near.u)
    return sum(w*far.interval((369*i+199)//200,(431*i-1)//200) for i,w in enumerate(near.p) if i)
def ticks(x):
    return int((x*10**12).lower().floor().unique_fmpz())
if __name__=='__main__':
    rows=[{k:int(v) for k,v in x.items()} for x in csv.DictReader(open('ladder.csv'))]
    assert len(rows)==128
    print('b count chain arm lapse agree all false armBlank | countProb armProb thermalLower allWithoutChainLower (lower ticks 1e-12)')
    h=rate(spec,'T')*A.pi()*2/3
    for b in [1,4,16,64]:
        r=[x for x in rows if x['b']==b]
        assert [x['r'] for x in r]==list(range(32))
        for x in r:
            for k,z in [('count',(A(x['S'])/x['M']).root(4)),('chain',A(x['HS'])/x['HM'])]:
                assert 10*abs(z/A(2).sqrt()-1)<1 if x[k] else 10*abs(z/A(2).sqrt()-1)>1
            u=x['Aonly']+x['AB'];v=x['Bonly']+x['AB']
            if u*v==0:assert x['arm']==-1
            else:
                def tag(c):return (1-2*(A(c)/(b*h)).sqrt()).sqrt()
                err=abs((tag(v)-tag(u))*25/6-1)
                assert err<A('.1') if x['arm']==1 else err>A('.1')
        a,d,f=countprob(b*h),armprob(b*h),thermal(b*h)
        print(b,*[sum(x[k]==1 for x in r) for k in 'count chain arm lapse agree all'.split()],
              sum(x['lapse']==0 and x['agree']==1 for x in r),sum(x['arm']<0 for x in r),'|',
              ticks(a),ticks(d),ticks(f),ticks(a*d*f))
