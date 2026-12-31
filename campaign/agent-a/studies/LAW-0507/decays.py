"""Frozen projection test. Units MeV, seconds, probabilities per decay."""
from math import sqrt,pi,hypot,log,atanh,expm1
from statistics import NormalDist
from scipy.integrate import quad
from scipy.stats import chi2
N=NormalDist()
t0,s0=877.8,.3
tp,sp=888.1,2.
te,se=877.2,hypot(1.7,4.)
pion,sexp,theory,sth=.011559,hypot(.000047,.000106),.011978,.000006
alpha=1/137.035999206
me=.510999
eps=.78233
hydrogen=13.6e-6
crit=N.inv_cdf(1-.025/24)
print('critical %.8g size %.10g power90_z %.8g'%(crit,.025/12,crit+N.inv_cdf(.9)))
def ratio(t,s):return 1-t0/t,hypot(s0/t,t0*s/t**2)
def out(tag,x,err,pred):
    z=(x-pred)/err
    p=chi2.sf(z*z,1)
    print(tag,'data %.10g prediction %.10g error %.8g z %.7g logL_vs_sat %.8g p12 %.8g'%(x,pred,err,z,-.5*z*z,min(1,12*p)))
f,sf=ratio(tp,sp)
out('proton_gap',tp,hypot(s0,sp),t0)
out('electron_gap',te,hypot(s0,se),t0)
print('missing proton fraction %.9g sigma %.8g'%(f,sf))
# Compare the lifetime readings with their shared bottle error retained, not independent ratios.
def joint(label,hp,he):
    a=1/(1-hp);b=1/(1-he)
    x=tp-t0*a;y=te-t0*b
    u=sp*sp+(a*s0)**2;v=se*se+(b*s0)**2;w=a*b*s0**2
    d=(x*x*v+y*y*u-2*x*y*w)/(u*v-w*w)
    print(label,'proton %.9g electron %.9g chi2 %.9g loglike %.9g'%(t0*a,t0*b,d,-.5*(d+log(u*v-w*w))))
joint('common',0,0)
joint('calibrate_trap',f,0)
joint('calibrate_common_loss',f,f)
def soft(x,coul):
    T=eps*x*x
    p=sqrt(T*(T+2*me))
    v=p/(T+me)
    r=2*pi*alpha/v
    weight=x*p*(T+me)*(eps-T)**2
    if coul:weight*=r/(-expm1(-r))
    return weight,2*alpha/pi*(atanh(v)/v-1)
def mean(coul):
    def integral(j):
        def y(x):
            w,b=soft(x,coul)
            return w*b**j
        return quad(y,0,1,epsabs=1e-15)[0]
    return integral(1)/integral(0)
hard=.00308
low=.00515
for c in [False,True]:
    coef=mean(c)
    softp=coef*log(.0004/hydrogen)
    print('coulomb',int(c),'soft coefficient %.10g soft share %.10g'%(coef,softp))
bound=.000004
res=low+hard+softp
eta=.5
missing=bound+eta*res
print('resolved %.10g missing %.10g fraction needed %.9g'%(res,missing,(f-bound)/res))
joint('equal_split',missing,missing)
for k in [.9,1,1.1]:
    a=1/(1-bound-eta*k*res)
    out('split_p',tp,hypot(sp,a*s0),t0*a)
    out('split_e',te,hypot(se,a*s0),t0*a)
for label,r,obs,s in [('hard',hard,.00335,hypot(.00005,.00015)),('soft',low,.00582,hypot(.00023,.00062))]:
    out(label+'_QED',obs,s,r)
    out(label+'_record',obs,s,r*(1-eta)/(1-missing))
    print('worst excess allowed in width 10pct z %.8g'%((obs-r*1.1*.5/(1-bound-.55*res))/s))
out('pion_SM',pion,hypot(sexp,sth),theory)
out('pion_record',pion,hypot(sexp,sth/2),theory/2)
print('pion inferred fraction %.9g sigma %.9g'%(1-pion/theory,hypot(sexp/theory,pion*sth/theory**2)))
print('pion best possible record z with 10pct scale up %.9g'%((pion-.55*theory)/sexp))
print('required pion absolute SE %.8g proton SE s %.8g'%(theory/2/(crit+N.inv_cdf(.9)),(t0/(1-missing)-t0)/(crit+N.inv_cdf(.9))))
print('crossover z Bonferroni six Cs Rb p_raw %.10g p_expanded %.10g'%(6*chi2.sf(5.367994**2,1),6*chi2.sf(2.147198**2,1)))
# Independent reviewer challenges to conversion and extrapolation.
for k in (1,1.1):
    r=.00308*k
    S=res*k
    lo=.00335-crit*hypot(.00005,.00015)
    maxeta=(r-lo*(1-bound))/(r-lo*S)
    print('k %.2g hard_floor %.9g maxeta %.9g missing %.9g acceptance_max_half %.9g'%(k,lo,maxeta,bound+maxeta*S,.5*r/lo))
    print('gap uncertainty %.9g'%(coef*log(14.1/14)))
mpi=134.9768
r=(me/mpi)**2
for slope in (0,.04):
    def rate(x):return 2*alpha/(3*pi)*(1-x)**3/x*sqrt(1-4*r/x)*(1+2*r/x)*(1+slope*x)**2
    width=quad(rate,(15/mpi)**2,1,epsabs=1e-14)[0]
    print('slope %.3g Kroll-Wada %.10g'%(slope,width))
    out('above15_stress',.003920,hypot(.000016,.000036),.55*width)
# Independent pressure sensitivity from J-PARC Table II; no covariance inferred.
for c in [0,1]:
    old=868.2-870.9
    new=884.8-868.3
    so=hypot(7.7,3.5,c*2.7,c*4.8,c*2.8,c*5.5)
    sn=hypot(2.4,4.,c*1.3,c*3.2,c*2.9,c*3.8)
    print('pressure include_sys',c,'old %.7g %.7g new %.7g %.7g interaction %.7g %.7g z %.7g'%(
        old,so,new,sn,new-old,hypot(so,sn),(new-old)/hypot(so,sn)))
