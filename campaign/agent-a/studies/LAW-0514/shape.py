"""Replays all scores on compressed full-covariance Pantheon+ scalar products."""
import numpy as np, json
from scipy.stats import norm
from math import sqrt,log10,exp,log
def read():
    with open('reduced.json') as f:return json.load(f)
data=read()
crit=norm.isf(.025/128)
design=crit+norm.ppf(.90)
def pw(z):return norm.cdf(abs(z)-crit)+norm.cdf(-abs(z)-crit)
def show(lab,n,df,A,B,C):
    mu=B/C
    se=1/sqrt(C)
    print(lab,n,df,*('%.8g'%v for v in [mu,se,mu/se,(mu-1)/se,A,A-2*B+C,B-C/2,pw(1/se),design*se]))
    return mu,se
def score():
    print('nRows nObjects',data['n'],data['objects'])
    print('label rows df g SE z0 z1 Q0 Q1 logLR1vs0 power g90')
    for label,values in data['contrasts'].items():
        mu,se=show(label,*values)
        if label=='primary':
            up=mu+crit*se
            print('two-sided upper g %.9f rate-uplift %.9g'%(up,(1.06/1.005)**(up/2)-1))
    b=data['bins']
    n=len(b['z'])
    W=np.linalg.inv(b['cov'])
    W-=np.outer(W.sum(1),W.sum(0))/W.sum()
    y,t=np.array([b['residual'],b['template']])
    show('bins',n,n-1,y@W@y,y@W@t,t@W@t)
    gate=5*log10(72.30/69.52)
    print('window nlow nhigh near-minus-far SE linear expected upper z-vs-needed logLR-edge-v-null power-if-zero')
    for l,(a,b,d,s,q) in data['windows'].items():
        print(l,a,b,*('%.8g'%v for v in [d,s,q,d+crit*s,(d-gate)/s,(2*d*gate-gate**2)/(2*s*s),pw(gate/s)]))
    print('required mag %.8g'%gate)
if __name__=='__main__':score()
