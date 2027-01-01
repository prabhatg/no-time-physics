"""Prospective power. No new matched-event measurements enter."""
from math import sqrt,ceil,log,exp,pi,sin
from statistics import NormalDist
N=NormalDist()
c=N.inv_cdf(1-.025/128)
def pw(z):return N.cdf(z-c)+N.cdf(-c-z)
def design(signal,error,sys):
    se=abs(signal)/(c+N.inv_cdf(.90))
    if sys>=se:return 'unreachable'
    n=ceil(error**2/(se**2-sys**2))
    z=abs(signal)/sqrt(error**2/n+sys**2)
    assert pw(z)>.8999999
    return '%d %.7f %.6f'%(n,pw(z),.5*z*z)
print('critical %.9g'%c)
for k,delta,err in [('z06',.5*log(1.06),.14),('z35',.5*log(1.35),.14),
                     ('ratio',log(1.04),.14),('two-bin',.5*log(1.35/1.06),.14*sqrt(2)),
                     ('template-upper-two-bin',.21257824*.5*log(1.35/1.06),.14*sqrt(2))]:
    print(k,'signal %.9g factor %.9g'%(delta,exp(delta)))
    for floor in [0.,.01]:
        print('floor',floor,'count-power-expectedLogLR',design(delta,err,floor))
print('3-sigma-only count',ceil((3*.14/log(1.04))**2))
print('legacy z=.01 B and H factors',round(sqrt(1.01),8),1)
h=100*sqrt(.1430/.2975)
s=h/2*sqrt((.0011/.1430)**2+(.0086/.2975)**2)
for w in [.06,.005,.15]:
    ratio=sqrt((1+w)/1.005)
    print('scale %.5f %.5f z %.4f normalized %.5f %.5f'%(h,s,w,h*ratio,s*ratio))
print('maser propagated pull %.6g'%((73.9-h)/sqrt(3**2+s**2)))
# Independent signs. GW propagation exponent, with Xi normalized at z=0.
for z in [0.,.06,.35,.45,1.,2.]:
    E=min(1+z,820.8/440)
    x0=sqrt(820.8/440)
    n=.5/(x0-1)
    print('z %.3f exactB %.7f exactH 1 Xi-tangent %.7f q %.7g'%(z,sqrt(E),x0+(1-x0)/(1+z)**n,n))
# Calibrate the coin-operated count ruler. C and measurable inertia are inputs.
ratio=1+.1*(4*sin(4*pi/16)**2-4*sin(pi/16)**2)
print('field rival %.8f SE90 %.8f'%(ratio,(ratio-1)/(c+N.inv_cdf(.9))))
# Energy transfer for an enclosed homogeneous radiation population, test-field stress.
for f in [0,1e-6,.01]:
    print('density fraction %.7g naive H ratio %.10g compensated %.6g'%(f,sqrt(1+f*.35),1))
# Exact detector-thinning check, geometric distribution from one photon at z=.35.
G=1.35
for eff in [1,.8,.2]:
    miss=(1-eff)/(1+eff*(G-1))
    prob1=eff*G/(1+eff*(G-1))**2
    var=eff**2*G*(G-1)+eff*(1-eff)*G
    entropy=G*log(G)-(G-1)*log(G-1)
    print('det %.3f miss %.8f one %.8f many %.8f variance %.8f entropy %.8f'%(eff,miss,prob1,1-miss-prob1,var,entropy))
