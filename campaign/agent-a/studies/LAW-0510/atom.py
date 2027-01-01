"""Static spectral response and measurement cross-calibration. MeV except reported meV."""
from math import sqrt,pi,hypot,log
from scipy.integrate import quad
from scipy.stats import norm
alpha=1/137.035999206
ae=.000548579909067
mrb=86.9091805291
recoil=4.59135925890e-9
h=6.62607015e-34/1.602176634e-19
c=299792458.
E=511003.1
ref=h*c*c/(recoil*mrb/ae)
Y=ref/E
err=Y*3.2/E
Ps=h*1233607216.4e6/E/(3*alpha*alpha/16)
print('inertial eV %.6f eta %.9f err %.9f Ps proxy %.9f'%(ref,Y,err,Ps))
crit=norm.isf(.025/24)
target=crit+norm.ppf(.9)
print('critical %.7f design %.7f'%(crit,target))
def score(obs,se,pred,null):
    llr=((obs-null)**2-(obs-pred)**2)/(2*se**2)
    delta=abs(pred-null)/se
    power=norm.sf(crit-delta)+norm.cdf(-crit-delta)
    print('pred %.10g vs %.10g SE %.8g logLratio %.8g designSE %.8g power %.9g'%(pred,null,se,llr,abs(pred-null)/target,power))
for se in [err,.01]:
    for pred in [.53,.000941,2.63e-8]:
        score(Y,se,pred,1.)
    score(1/sqrt(Y),se/(2*Y**1.5),1/sqrt(.53),1.)
m=ref*1e-6
mu=105.6583755
p=938.272088
k=alpha*mu*p/(mu+p)
print('Bohr MeV %.9g'%(k))
def integral(qmin,qmax,scalar=True,mass=m):
    # q=2m/sqrt(s)
    def fun(q):
        beta=sqrt(1-q*q)
        R=beta**3/4 if scalar else (1+q*q/2)*beta
        b=2*mass/k
        return alpha**2*k*1e9/(3*pi)*R*b**2*q/(q+b)**4
    v,e=quad(fun,qmin,qmax,epsabs=1e-11,epsrel=1e-11)
    assert e<1e-7
    return v
D=integral(0,1,False)
S=integral(0,1)
assert abs(D-205.0074)<.001
print('Dirac %.8f scalar %.8f'%(D,S))
for hi in [1.25,1.5,1.8,2,3,10]:
    print('threshold to z',hi,'scalar %.8f'%(integral(1/hi,1)))
R=.8406
obs=202.3706
qed=206.0336-5.2275*R**2+.0332
se=hypot(.0023,.0015,.001*R**2,.002,2*5.2275*R*.0015)
rest=qed-D
print('QED %.8f rest %.8f SE %.9g residual/SE %.7f'%(qed,rest,se,(obs-qed)/se))
for n in (1,128,256,512):
    part=integral(.5,1)
    print('n',n,'full %.7g partial %.7g retention cap %.7g'%(n*S,n*part,230/(n*part)))
    score(obs,se,rest+n*S,qed)
    score(obs,100,rest+n*part,qed)
    if n>1:
        score(obs,100,rest+n*part*.5,qed)
print('annihilation mass alternate %.7f'%(integral(.5,1,mass=E/1e6)))
for lo,hi in [(1.3,1.8),(1.2,2)]:
    x=hi*2*m/k
    print('window',lo,hi,'numeric %.8f monotone bound %.8f'%(integral(1/hi,1/lo),alpha**2*k*1e9/(3*pi)*log(hi/lo)*(1-lo**-2)**1.5/4*x*x/(1+x)**4))
