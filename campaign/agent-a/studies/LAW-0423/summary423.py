"""Recasts of published statistics, not new experiments."""
from campaign import solve,dual,fmt,one
from audit import retain
from scipy.optimize import brentq
from scipy.stats import binom,truncnorm,norm
from math import log,exp,sqrt,asin,pi
y,s=-.95e-4,1.39e-4 # Omahen et al v2, page 2
post=truncnorm(-y/s,(1-y)/s,loc=y,scale=s)
print('reset inferred mean and central95',fmt(post.mean(),*post.interval(.95)))
for size in [.04,.05]:
    l=brentq(lambda x:dual(x)[1]-size,.02,100)
    u=dual(l)[2]
    print('size threshold Pr_under flat population prior',fmt(size,u,post.cdf(u)))
for e in [8.3e-5,2.52e-4,.0029,.0067]:
    print('e q iid17 adaptive17 adaptive18 adaptive19 .05switch_power_if_iid_bad=e',
      fmt(e,one(e),binom.sf(16,24,one(e)),*[solve(e,k)[-1] for k in [17,18,19]],retain(.05,e)*binom.sf(16,24,.8)))
# Hensen et al 245 event-ready CHSH trials, 196 wins. Counterfactual settings only.
n,k=245,196
def tail(p):return binom.sf(k-1,n,p)
qstar=brentq(lambda q:tail(q)-.05,.75,.80)
print('Bell ideal_size minimum_wins_at_05 power_q80 qstar',fmt(tail(.75),binom.isf(.05,n,.75)+1,tail(.8),qstar))
for m in [1,2]:
    bias=.5-(1-qstar)**(1/m)*.5**((m-2)/m)
    lim=(1-sqrt(1-4*bias*bias))/2
    print('number_bounded_settings bias_threshold e_threshold',m,fmt(bias,lim))
    for e in [8.3e-5,.0001,.000252]:
        p=1-(1-one(e))**m*.5**(2-m)
        print('counterfactual conditional e Bell local win tail',fmt(e,p,tail(p)))
print('iid tally LR q=.8 vs .75 and BF flat q vs .75',fmt(exp(k*log(.8/.75)+(n-k)*log(.2/.25)),1/((n+1)*binom.pmf(k,n,.75))))
# Finite records. 24 rounds of 5 inputs + 20 guesses = 600 bits.
h=6.62607015e-34;kb=1.380649e-23;F=5e9;T=.020;D=h*F
print('delta J, ground pinching J, blind unbiased kTln2 J, 79 gaps J',fmt(D,D/2,kb*T*log(2),79*D))
for cells in [1,600]:
    budget=.001;rate=1e9;t=1e-3
    barrier=log(cells*rate*t/(-log(1-budget)))
    print('latched bits B/kT B[J] endpoint_error_per_bit',cells,fmt(barrier,barrier*kb*T,(1-exp(-2*rate*t*exp(-barrier)))/2))
print('finite clock phase width for .001 write error per latch fraction of t_gate',fmt(2*asin(sqrt(.001))/pi))
