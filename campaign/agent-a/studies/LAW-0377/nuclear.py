"""Thorium response on the shared mass trajectory, synthetic wave + published screen."""
from pathlib import Path
from hashlib import sha256
from flint import arb as R,ctx
ctx.prec=256
def show(tag,*x):
    print(tag,*[v.str(13) if isinstance(v,R) else v for v in x])
print("plan",sha256(Path(__file__).with_name("nuclearplan.md").read_bytes()).hexdigest())
g=R(2)/9
m=R('1e-20')
d=R('1e-6')
M=R('2.435e27')
h=R('4.135667696e-15')
hcbar=R('1.973269804e-7')
au=R('149597870700')
sun=R('.28')
rho=R('.4')*10**9*(hcbar*100)**3
sigma=d*(2*rho).sqrt()/(M*m)
D=h/m
gate=R.pi()*7200/D
factor=gate.sin()/gate
line=R('2020407298701180')
env=R(400)
stoch=3
show("rho_eV4 sigma period_days illustrative_2h_sinc",rho,sigma,D/86400,factor)
show("max_total_sensitivity",env*stoch/(line*sigma))
ecc=R('.0167')
u=R('9.87e-9')
x=au*m/hcbar
F=(1+x)*(-x).exp()
def field(t,q=sun):
    return -2*d**2*q*u*(-x*t).exp()/t
season=2*d*d*sun*u*ecc*F
half=(field(1+ecc)-field(1-ecc))/2
ratio=season/sigma
show("x_range F seasonal_sigma linear apsides fractional_difference ratio",x,F,season,half,half/season-1,ratio)
assert 0 < half/season-1 < R('.0004') and ratio<R('.001')
show("ratio .26 .30 and .01 halo",ratio*26/28,ratio*30/28,ratio*10)
assert abs((season/2)/(sigma/2)-ratio)<R('1e-60')
def slope(q,em=0,gluon=g,alpha=5900):
    # hadronic clock compared with an electronic Sr reference
    return (1-gluon)*(q-1)+(alpha-R('2.06'))*em
assert slope(10000,0,R(1)).contains(0)
for k in [10000,-10000,100000,-100000]:
    K=slope(k)
    assert K.overlaps(g+(1-g)*k-1)
    y=K*line*sigma
    upper=stoch*env/abs(y)
    annual=-K*line*season
    assert (annual/y).overlaps(-ratio)
    assert abs(y)*factor>stoch*env
    assert (abs(y)/10<stoch*env)==(abs(k)==10000)
    show("q K peak_Hz d_ceiling f_ceiling annual_Hz",k,K,y,d*upper,upper**2,annual)
    e=-K/(5900-R('2.06'))
    assert slope(k,e).contains(0)
    yb=-R('6.95')*e*sigma
    show("cancel_alpha_slope Yb_ratio_peak",e,yb)
    # Free atom illustration with rough common mass defect and atomic vertex
    gap=R('8.36')
    atom=R(229)*R('931.5e6')
    qg=R('.29')
    dq=gap*(K+1-qg)/(atom+gap)
    assert ((atom+gap)*(qg+dq)-atom*qg).overlaps(gap*(K+1))
    eta=2*d*d*sun*F*dq/(1+d*d*sun*F*(2*qg+dq))
    show("illustrative_dq solar_eta",dq,eta)
for J in [3600,8200]:
    e=-slope(10000)/(J-R('2.06'))
    show("alpha_sensitivity cancellation slope and Yb",J,e,-R('6.95')*e*sigma)
# Exploratory after scoring. Vary EM slope continuously, demand both published screens.
a=R('6.95')
b=R('8202.06')  # allow both signs of k_alpha, |k_alpha| <= 8200
J=R('2e-17')
Q=R('7777')
n=R('.0031') # illustrative Yb finite-radius budget
left=Q-b*n/a
right=3*(env/line+b*J/a)
dmax=d*right/(sigma*left)
show("frequency Hz, EM slope max, effective K_min",m/h,(3*J/sigma+n)/a,left)
show("joint d_max, f_max, remaining Th sensitivity margin",dmax,(dmax/d)**2,left-right/sigma)
assert 0<dmax<d
# Explicit alternative with smaller quark sensitivity.
show("Kq=5000 alpha matched peak",slope(5000)*line*sigma)
assert slope(5000)*line*sigma<env*3
print('all gates passed')
