from math import sqrt, log, exp
from scipy.stats import norm, binom
import csv
with open("observations.csv") as f:
    data=list(csv.reader(f))[1:]

for name,*vals in data[:3]:
    x,a,b,c,theory=map(float,vals)
    s=sqrt(a*a+b*b+c*c)
    w=a+b+c
    print(name,"quad %.7f null errors %.5f sum errors %.5f profiled %.5f old theory nominal %.5f"%(
        s,abs(x)/s,abs(x)/w,(abs(x)-b-c)/a,(x-theory)/s))
    if name.startswith("Rb_f1"):
        for sd in [s,w]:
            print("nominal 95%% interval for d %.6f %.6f"%(-x-1.959964*sd,-x+1.959964*sd))
            for prior in [.3,1,3]:
                bf=norm.logpdf(x,0,sqrt(sd*sd+prior*prior))-norm.logpdf(x,0,sd)
                print("sd %.6f prior %.2f log10 BF %.5f"%(sd,prior,bf/log(10)))
            for shift in [.1,.2,1.07]:
                z=norm.ppf(.975)
                print("shift %.2f power %.8f"%(shift,norm.sf(z-shift/sd)+norm.cdf(-z-shift/sd)))
        print("profiled interval %.6f %.6f"%(-x-b-c-1.96*a,-x+b+c+1.96*a))

def length(S,v):
    return sqrt(S)/(-8*log(v))**.25

for name,x,se,_,_,S in data[3:5]:
    S=float(S)
    v=float(x)
    print(name,"area",S,"hard >%.7f gaussian >=%.7f"%(sqrt(S),length(S,v)))
    if se:
        sd=float(se)
        vmin=v-norm.ppf(.95)*sd
        print("net v lower %.8f nominal ell lower %.7f"%(vmin,length(S,vmin)))
        for ell in (5,10,12,13,14,15,20,100):
            cap=exp(-S*S/(8*ell**4))
            print("ell %d V %.8f relative profile logL %.7f"%(ell,cap,-.5*(max(0,v-cap)/sd)**2))
        print("atom maximum loss at optical lower %.6g"%((.0011/length(S,vmin)**2)**2/8))
        print("contact at ell lower for optical area %.8f"%(vmin**2))
_,x,se,_,_,pred=data[-1]
print("neutron corrected z %.6f"%((float(x)-float(pred))/float(se)))
for w in [4,12.75]:
    projected=abs(float(pred))*1e-3*w*w*1.054571817e-34/(2*1.6749275e-27*7.292115e-5)
    print("neutron wavelength %.2f projected %.8g sqrt %.8f"%(w,projected,sqrt(projected)))

def high(n,p,q):
    c=int(binom.ppf(.99,n,p))+1
    print("N",n,"critical",c,"size %.8f power %.8f"%(binom.sf(c-1,n,p),binom.sf(c-1,n,q)))
high(64,11/21,.80)
high(128,.5,.85)
# A lossless gauge phase predicts a higher count of hits than separated packets.
# Rejection in the lower tail, including left-out events in total launches.
p0=.80
p1=.80*.80**2
c=int(binom.ppf(.01,64,p0))-1
print("phase test n=64 at most",c,"size %.7f power %.7f"%(binom.cdf(c,64,p0),binom.cdf(c,64,p1)))
for p in (.80,.90,.95):
    print("power visibility vs 1 under unit baseline assumed se 0.04 %.7f"%norm.cdf(norm.ppf(.05)+(1-p)/.04),"if V",p)
# Conservative bound for 0.85 agreement after extraction, 128 independent fair-class trials.
print("probability of correct equal/not-equal with h=.85 f=.15",(.85+1-.15)/2)
