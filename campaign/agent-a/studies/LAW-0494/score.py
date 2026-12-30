"""LAW-0494 measurement transfer. Use log1p/expm1 for tiny rates."""
import csv
from statistics import NormalDist
from math import *
from fringes import scans,fit
rows={x['key']:x for x in csv.DictReader(open('inputs.csv'))}
def val(k): return float(rows[k]['value'])
def sd(k): return hypot(float(rows[k]['spread1']),float(rows[k]['spread2']))
c,h,m,g,R,dt=[val(k) for k in ('c','h','m','g','R','planck')]
u=g*R/c**2
sun=val('GMe_solar')/val('AU')/c**2
w=m*c**2*(2*pi/h)
cut=.0125
z=NormalDist().inv_cdf(1-cut)
gamma=1+(val('cassini')-z*sd('cassini'))*1e-5
def D(load=u,y=1,tick=dt,omega=w):
    # y=1-f. Equal-load case
    miss=exp(-load)*(-expm1(-y*load))
    return -log1p(-4*miss*sin(omega*tick/2)**2)/tick
def grad(d,y=1):
    # Site 1 is higher, site 2 lower. Common veto intensity=(1-y)*min(u1,u2).
    du=u*d/(R+d)
    delta=exp(-u)*expm1(du)
    q=exp(-u)*(-expm1(-y*(u-du)))
    p=q+delta
    s=sin(w*dt)
    x=2*sin(w*dt/2)**2
    loss=-.5*log1p(-2*x*(p+q-delta**2-2*x*p*q))/dt
    phase=atan2(delta*s,1-(p+q)*x)/dt
    return phase,loss
def inverse(fun,level):
    lo=0.;hi=1.
    for _ in range(88):
        mid=(lo+hi)/2
        if fun(mid)<level: lo=mid
        else: hi=mid
    return hi
def tests(data,freq,weighted,cap):
    t,amp,ss,p,_=fit(data,freq,weighted,cap)
    n=len(data)
    # Project to and from fitted signal via least-squares difference.
    weights=[1/error**2 if weighted else 1 for _,a,error in data]
    base=sum(a*r for (_,a,_),r in zip(data,weights))/sum(weights)
    total=fsum((a-base)**2*r for (_,a,_),r in zip(data,weights))
    signal=sqrt(total-ss)
    crit=sqrt(cut**(-2/(n-3))-1)
    low=max(0,(signal-crit*sqrt(ss))/((1+crit)*sqrt(sum(weights))))
    if low>0: assert abs(fit(data,freq,weighted,low)[3]-cut)<1e-10
    return amp,ss,p,low
if __name__=='__main__':
    print('Earth u %.10g Sun u %.10g pitch m %.9g frequency rad/s %.10g phi %.9g'%(u,sun,c*dt,w,w*dt))
    for key in ('zheng','zheng_pair','bothwell','cassini'):
        obs=val(key)
        expected=0. if key=='cassini' else (val('zheng_ref') if key!='bothwell' else -g/c**2*1e17)
        residual=(obs-expected)/sd(key)
        silent=(obs-(-1e5 if key=='cassini' else 0))/sd(key)
        print('%s observed %.5g err %.6g predicted %.8g z %.6g p %.7g no-gradient or gamma=0 z %.7g'%(key,obs,sd(key),expected,residual,erfc(abs(residual)/sqrt(2)),silent))
    print('gamma lower %.10g overlap upper %.9g'%(gamma,1-gamma))
    for y in (1,gamma,gamma/2,0):
        print('1-f %.10g Cs Earth loss %.10g/s time %.9g Sun+Earth %.10g/s'%(y,D(y=y),1/D(y=y) if y else inf,D(u+sun,y)))
    print('Xu fitted crossing sensitivity %.9gs, Sr optical transition D %.9g/s'%((1+log(2))/D(),D(omega=2*pi*429228066418008.3)))
    for name,sets in scans().items():
        data=sets[-1]
        d,f=(3.9e-6,val('xu')) if name=='Xu' else (1.9e-6,val('panda')/(2*pi))
        t=min(a[0] for a in data)
        rate,loss=grad(d)
        assert abs(loss/D()-1)<1e-9
        print('%s d %.3g m measured template %.8g Hz sign-free predicted %.9g Hz mismatch %.6g Hz'%(name,d,f,rate/(2*pi),rate/(2*pi)-f))
        print('earliest %.8g cap %.8g at Cassini lower %.8g'%(t,exp(-loss*t),exp(-grad(d,gamma)[1]*t)))
        for wt in [False,True]:
            amp,ss,p,low=tests(data,f,wt,exp(-loss*t))
            print('W%d amp %.8g SSE %.9g pUpper %.9g ampLower %.9g'%(wt,amp,ss,p,low))
            if low>0:
                b=-log(low)/t
                y=inverse(lambda r:grad(d,r)[1],b)
                k=inverse(lambda r:D(y=gamma,tick=dt*r),b)
                print('Dmax %.10g fNeeded %.10g maxTick/tP %.9g seconds %.9g max survival for phase-filtering %.8g'%(b,1-y,k,k*dt,exp(-loss*t)/low))
                print('min equally massive independent parts %d, max visibility if mismatch/2 %.9g, min memory lags %d'%(ceil(D(y=gamma)/b),exp(-D(y=gamma/2)*t),ceil(((1-b/D())/(-expm1(-u))-1)/2)))
    print('count-independent full-contrast checks zero load',D(0),D(y=0))
    assert D(0)==0 and D(y=0)==0 and abs(grad(0)[0])<1e-20
