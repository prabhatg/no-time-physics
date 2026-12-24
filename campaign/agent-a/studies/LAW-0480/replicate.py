"""Post-1019 checks. See second.md. Point-summary transfers only."""
from math import sqrt,log
from scipy.special import log_ndtr
from score import eta,z,norm,bf,power,decision
def free(y,s,b):
    # uniform eta [0,1], Gaussian mean -b*eta
    if b==0:return 0.
    lo,hi=sorted([y/s,(y+b)/s])
    if lo>0:lo,hi=-hi,-lo
    from math import log1p,exp
    la=log_ndtr(hi)
    logint=la+log1p(-exp(log_ndtr(lo)-la))
    return (log(abs(b)/s)-.5*(y/s)**2-.5*log(2*3.141592653589793)-logint)/log(10)
def evaluate(name,y,s,b):
    d=b*eta
    print(name,*['%.7g'%x for x in (b,-d,y,s,y/s,(y+d)/s,power(abs(d)/s),bf(y,s,d),free(y,s,b))],decision(y,s,d))
print('assumed transfer only. b, prediction, observed, SD, z0, z1, power, log10BF01, log10BF0free, numerical gate')
# Sinha et al. arXiv:1007.4193 Fig. 3, including caption uncertainty for HSPS.
for label,y,s in [('laser',.0073,.0018),('attenuated',.0034,.0038),('heralded',.0064,.0119)]:
    evaluate(label,y,s,1)
# arXiv:2104.11577 Eqs. 2,11,B5 & Table 1. Transmissions as in section 5.
for label,y,s,raw,corrected in [
    ('23C',-.00140,.00008,(-.765,.941,-.664),(-.806,.961,-.612)),
    ('30C',.0011,.0004,(-.405,.980,-.355),(-.449,.989,-.310))]:
    for suffix,row in [('-raw',raw),('-geometry',corrected)]:
        a,b,c=row
        terms=[sqrt(.52*.22)*a,sqrt(.22*.26)*b,sqrt(.26*.52)*c]
        evaluate(label+suffix,y,s,sum(terms)/sum(map(abs,terms)))
# Equivalent full preregistered compound decision under either point model.
# For Y~N(0,s²), decide H0 if |Y/s|<=z and (Y+d)/s>z and logBF>=log(100).
def full(d):
    if power(d)<.99:return 0.,0.
    lo=max(-z,z-d,log(100)/d-d/2)
    return norm.cdf(z)-norm.cdf(lo),norm.cdf(-lo-d)-norm.cdf(-z-d)
for k in (0,10,15):
    d=eta/(3.1e-5*sqrt(1+k*k))
    print('bias SD',k,'full rule correct, wrong under either point',*['%.9g'%x for x in full(d)])
