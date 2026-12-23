"""One prospective decision per campaign. No hardware data are loaded."""
from math import log,log2
from scipy.stats import binom
from scipy.special import betainc
import numpy as np
from fractions import Fraction as F
cases=[
("0424","9/50","41/50",6500,4), ("0427","1/20","73/100",9800,6),
("0429","1/100","1/10",29000,16), ("0430","1/2","4/5",2800,2),
("0432","1/2","4/5",14500,9), ("0433","1/2","11601/20000",18000,11),
("0434","4/25","21/25",12800,7), ("0435","1/2","51/98",32000,20)]
def hb(p):return -p*log2(p)-(1-p)*log2(1-p)
def find(p,q):
    # Every n tested. Smallest k with tail <= .01, then maximum power there.
    ns=np.arange(1,16001)
    ks=binom.isf(.01,ns,p).astype(int)+1
    assert np.all(binom.sf(ks-1,ns,p)<=.01+1e-13)
    assert np.all(binom.sf(ks-2,ns,p)>.01-1e-13)
    mask=binom.cdf(ks-1,ns,q)<=.01
    i=np.flatnonzero(mask)[0]
    n,k=int(ns[i]),int(ks[i])
    return n,k
def exact(n,k,p):
    a,b=p.numerator,p.denominator
    term=(b-a)**n
    lo=term
    for i in range(1,k):
        term=term*(n+1-i)*a//(i*(b-a))
        lo+=term
    return F(lo,b**n)
def run():
    R=[]
    print('law n k alpha power LR1 LR0 KL_nats F0 F1 decision_bits bits_per_kUSD bits_per_week')
    for lab,a,b,c,t in cases:
        p,q=map(float,(F(a),F(b)))
        n,k=find(p,q)
        alpha=1-exact(n,k,F(a));power=1-exact(n,k,F(b))
        assert alpha<=F(1,100) and power>=F(99,100)
        assert 1-exact(n,k-1,F(a))>F(1,100)
        alpha,power=map(float,(alpha,power))
        assert abs(alpha-betainc(k,n-k+1,p))<1e-10
        assert abs(power-betainc(k,n-k+1,q))<1e-10
        u,v=q/p,(1-q)/(1-p)
        K=q*log(u)+(1-q)*log(v)
        I=hb((alpha+power)/2)-(hb(alpha)+hb(power))/2
        print(lab,n,k,*['%.9g'%z for z in (alpha,power,u,v,K,1/(p*(1-p)),1/(q*(1-q)),I,1000*I/c,I/t)])
        R.append((lab,I,c,t))
    for j in (2,3):
        for lab in ['base']+[x[0] for x in R]:
            order=sorted(R,key=lambda x:-x[1]/(x[j]*(2 if x[0]==lab else 1)))
            print(['USD','week'][j-2],lab,' '.join(x[0] for x in order))
    for name,n,k,p,q in [('0427',14,5,.05,.73),('0429',200,7,.01,.10),('0430',40,28,.5,.9),('0432',40,28,.5,.8)]:
        print('old',name,'%.10f %.10f'%(binom.sf(k-1,n,p),binom.sf(k-1,n,q)))
if __name__=='__main__':run()
