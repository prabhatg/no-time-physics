from math import sqrt,asinh,atan,pi,log,ceil,hypot,asin,exp
import numpy as np
import csv
from scipy.optimize import brentq

def KL(p,q):
    return p*log(p/q)+(1-p)*(np.log1p(-p)-np.log1p(-q))

def budget(p,q):
    if p==q:return np.inf
    u=(p+q)/2
    return ceil(log(100)/min(KL(u,p),KL(u,q)))

def line(x,u,a,b,cos):
    correction=(b-1)*x*x if matched else 0
    # gamma upper, D energy squared gap in units of A²
    e=sqrt(1+a*u*u)
    D=2*x+correction+(a-b)*u*u
    z=e-b*u*cos
    k=D/(z+sqrt(z*z-(1-b)*D))
    assert k>0 and abs(e-k-sqrt(1-2*x-correction+b*(u*u+k*k-2*u*k*cos)))<1e-12
    return k/x
def bits(ps):
    assert abs(sum(ps)-1)<1e-13
    return -sum(p*log(p) for p in ps if p>0)
def meter(eff,u,d):
    kf=sqrt(1+u*u)+u
    kr=1/kf
    angular=.75*kf*u*d
    def err(n):
        # Union cost for 4 port counts and 4 signed averages
        mu=n*eff
        if mu<8*log(800):return np.inf
        rad=2*sqrt(log(1600)/(.5*mu))/.8
        if rad>=1:return np.inf
        return sqrt(1+u*u)*asin(rad)+angular
    low=0;hi=10**16
    assert err(hi)<.05
    while hi-low>1:
        n=(hi+low)//2
        if err(n)<=.05:hi=n
        else:low=n
    return err(5*10**9),hi
def run(m,alpha,u,loss):
    M=2*asinh(m)
    A=M*(2-alpha*alpha/16)
    B=M*(2-alpha*alpha/4)
    x=(A-B)*(A+B)/(2*A*A)
    deep=(A-1.5*M)*(A+1.5*M)/(2*A*A)
    k0=x*A
    width=(.1*alpha**2 if loss else .1*alpha**3)
    spread=alpha**2/1000
    eff=.05*spread/(1000 if loss else 1)
    b=1+alpha**2/12
    g=sqrt(1+u*u)
    # exact conditional fraction for isotropic null emission in rest frame
    def prob(c):return (g*c-u)/(g-u*c)*.5
    assert min(prob(1)-prob(1-spread),prob(-1+spread)-prob(-1))>=eff
    def endpoints(speed,c):
        return line(x,u,speed,speed,c),line(x,u,speed,speed,-c)
    f0,r0=endpoints(1,1)
    assert abs(f0*r0-1)<1e-12 and abs(f0-g-u)<1e-12
    f,r=endpoints(b,1)
    f1,r1=endpoints(b,1-spread)
    assert f1>f0 and r1<r0
    # composite speed null defeated by a freely split upper level
    def defect(a):
        return line(x,u,a,b,1)*line(x,u,a,b,-1)-1
    mimic=brentq(defect,b-.1*x,b+.1*x,xtol=1e-15)
    fake=line(x,u,mimic,b,1)
    assert abs(defect(mimic))<1.e-9
    cut=(f0+f1)/2
    def hit(z):return .5+atan((z-cut)/(width*z))/pi
    p=hit(f0);q=hit(f1)
    assert q>p
    pf=eff*p;qf=eff*q
    n=budget(pf,qf)
    er,pr=meter(eff,u,spread)
    # Null centerline merged loss flag, forward binary spectral bin
    S=bits([1-eff,eff-pf,pf])
    # Null centerline exact directional energy and longitudinal impulse
    K=k0*f0
    recoil=A*g-K
    assert abs(recoil-hypot(B,A*u-K))<1e-12
    return dict(m=m,alpha=alpha,u=u,loss=loss,k0=k0,deep_ratio=deep/x,forward=f0,backward=r0,energy_floor=f1/f0-1,reverse_floor=1-r1/r0,product=f*r-1,mimic_da=mimic-b,mimic_df=fake/f0-1,eff=eff,p_null=pf,p_rival=qf,silence=(1-eff)**(10**10),n_freq=n,freq_pass=int(n<=10**10),entropy=S,kept_energy=eff*K,recoil=recoil,phase_err=er,n_phase_each=pr,phase_pass=int(pr<=5*10**9))

if __name__=='__main__':
    import sys
    matched=len(sys.argv)==1
    rows=[run(m,1/h,u,L) for m in (.1,.05,.025,.0125) for h in (32,16,8) for u in (.5,1) for L in (0,1)]
    with open('scan.csv' if matched else 'original.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        for d in rows:w.writerow({k:('%.12g'%v if isinstance(v,float) else v) for k,v in d.items()})
    for l in (0,1):
        for p in ('freq_pass','phase_pass'):
            print(l,p,sum(d[p] for d in rows if d['loss']==l),'of 24')
    print('alpha u loss forward_floor product mimic_da mimic_df n_freq err n_phase_each silence entropy')
    for d in rows[:12]:
        print(*('%.9g'%d[k] for k in 'alpha u loss energy_floor product mimic_da mimic_df n_freq phase_err n_phase_each silence entropy'.split()))
    print('deep ratio min/max, k0 min/max')
    for k in ('deep_ratio','k0'):
        print(k,'%.9g %.9g'%(min(d[k] for d in rows),max(d[k] for d in rows)))
