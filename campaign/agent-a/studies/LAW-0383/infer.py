"""Synthetic likelihood and sensitivity audit. No external observations assumed."""
from math import pi,exp,log,sqrt,ceil
from scipy.stats import norm,binom,chi2
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
def out(*v): print(*[x if isinstance(x,str) else '%.9g'%x for x in v])
def evidence(k):
 if k==0:return norm.pdf(.72,0,.10)
 return (norm.cdf((1-.72)/.10)-norm.cdf((1-.72-k)/.10))/k
z0=log(evidence(0))
for label,z,n in [('sharp link',z0,0),('sharp BD',norm.logpdf(.72,-8,.10),0),('lift link',log(evidence(1)),1),('lift BD',log(evidence(9)),1),('free slope k 0..9',log(quad(evidence,0,9)[0]/9),2)]:
 out(label,'logZ logBF vs sharp link -2logZ+2n',z,z-z0,2*(n-z))
assert log(evidence(1))-z0>10
# A matched pair of independent fresh coarse void checks. Report only disagreement.
def fisher(x):
 p=exp(-x);b=2*p*(1-p)
 return (2*x*p*(1-2*p))**2/(b*(1-b))
for l,r in [(.00001,log(2)),(log(2),12)]:
 x=minimize_scalar(lambda u:-fisher(u),bounds=(l,r),method='bounded',options={'xatol':1e-11}).x
 out('x, disagreement I, log s sd bound 100, full void I per check',x,fisher(x),1/sqrt(100*fisher(x)),x*x/(exp(x)-1))
D=sqrt(24)/(100*pi)
se=sqrt(.005**2+2*(.010/4)**2)
q=5+norm.ppf(.90)
out('D se I log s, sd bound 100, N detect, N 1pct se D',D,se,(D/(2*se))**2,2*se/(10*D),ceil((q*se/D)**2),ceil((100*se/D)**2))
out('Laplace n, independent per M sigma .01, nominal vs conservative',ceil((q*.01*sqrt(2)/(.89344344-.74059863))**2),ceil((q*.01*sqrt(2)/.024)**2))
# Clock errors per independent year, testing the larger slope as null.
s=pi*137.036/3
k=(.06+s/2)/6.95
delta=(s-s*9/13)/2
for cor in [0,-1,.5]:
 sd=sqrt(9+(.3*k)**2-2*k*.3*3*cor)
 out('clock corr residual se annual limit years',cor,sd,delta/q,ceil((q*sd/delta)**2))
for m in [100,80]:
 for n in range(1,10000):
  # one-sided upper test on m+4 vs m
  threshold=int(binom.isf(norm.sf(5),n*(m-1),.5))+1
  if binom.sf(threshold-1,n*(m+3),.5)>=.90:break
 out('hops runs threshold size power',m,n,threshold,binom.sf(threshold-1,n*(m-1),.5),binom.sf(threshold-1,n*(m+3),.5))
for e in [.1,.25,.5,.75,.9]:
 v=2+e/(sqrt(2)*(1-e))
 # calibrated real Gaussian quadrature. Known zero, squared-sum upper test.
 for n in range(1,5000):
  c=chi2.isf(norm.sf(5),n)
  if chi2.sf(c/v,n)>=.90:break
 nu=sqrt(v*v-(v-2)**2)
 h=(nu-1)/2
 out('e var ratio purity S n power',e,v,1/nu,(1+h)*log(1+h)-h*log(h),n,chi2.sf(c/v,n))
out('photon joint vs product, known p q')
for n in range(100000):
 if n%10:continue
 l=binom.isf(norm.sf(5),n,20/39)+1
 if binom.sf(l-1,n,100/187)>=.90:
  out(n,l,binom.sf(l-1,n,20/39),binom.sf(l-1,n,100/187));break
v=1+2/(exp(1)-1)
out('one bath, second bath twice T residual for x=.6 y=.4',v,.6*.6*(1+2/(exp(.5)-1)-v))
