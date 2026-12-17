import numpy as np
from scipy.special import j1
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from flint import arb as A,ctx
ctx.prec=160
import sys,csv
raw=[]
N=10**12
rng=np.random.Generator(np.random.PCG64(224))
z,w=leggauss(16)
z=(z+1)/2
w=w/2
def gap(t):
    h=lambda x:(1-t*x*x)**4
    W=lambda x:np.sum(6*w*z*(1-z)*h(x*z))
    return .1-np.sum(2*w*z**3*(1-z)*h(z)*np.array([W(x) for x in z]))/W(1)**2
def orderread(c):
    return brentq(lambda t:gap(t)-(.1-c),0,.25,xtol=1e-15)
def tail(D,d):
    return 2*np.sqrt(D)*j1(d*np.sqrt(D))/d
def emit(s,d,mode):
    x=d*z
    u=(4*s-.5)**.5*x
    v=np.sqrt(3)*s*x**2
    V=w@(u-w@u)**2+w@(v-w@v)**2
    M=w@(1-s*x*x)**2
    t=s*d*d
    mu=np.array([1.,tail(M,d),tail(M+V,d)])/(2*(1-t))
    data=[]
    for k,y in enumerate(mu):
        p=(1+y)/2
        bias=.01 if s==.75 and k==2 else 0.
        # conditional efficiencies designed to keep .7 total and shift sign
        a=.7*(p+bias)/p
        b=.7*(1-p-bias)/(1-p)
        assert 0<a<1 and 0<b<1
        if mode=='ordinary':a,b=.8,.6
        if mode=='pre-swap':plus,minus=p*a,(1-p)*b
        else:plus,minus=p*(a+b)/2,(1-p)*(a+b)/2
        draws=rng.multinomial(N,[plus,minus,1-plus-minus],size=1024)
        for i,(n1,n2,n0) in enumerate(draws):
            raw.append((mode,s,d,k,i,n1,n2,n0,format(a,".17g"),format(b,".17g")))
        # For a biased port pair balanced with swaps, the decoded per-click
        # sign is unbiased. Efficiency is independently known per channel.
        eta=.7 if mode=='pre-swap' else (a+b)/2
        data.append((draws[:,0]-draws[:,1])/(eta*N))
    return data
def decode(raw,d):
    direct,neutral,charged=raw
    t=np.clip(1-1/(2*np.clip(direct,.5,2/3)),0,.25)
    def invert(observed):
        target=2*(1-t)*np.clip(observed,0,1)
        lo=np.zeros_like(target)
        hi=lo+2
        for _ in range(55):
            mid=(lo+hi)/2
            below=tail(mid,d)<target
            lo,hi=np.where(below,mid,lo),np.where(below,hi,mid)
        return (hi+lo)/2
    return t,invert(charged)-invert(neutral)
def score(name,num,den):
    answer=np.divide(num,den,out=np.full_like(num,np.inf),where=den>0)
    err=abs(answer-1)
    if len(sys.argv)==1: print(name,'mean,RMSE,max abs,failures',*(f'{x:.7g}' for x in [answer.mean(),np.sqrt((err**2).mean()),err.max()]),np.sum(err>.01))
def P(t):return t/3+4*t**2/15
for mode in ['ordinary','pre-swap','swapped']:
    low,l=decode(emit(.25,.5,mode),.5)
    high,h=decode(emit(.75,.5,mode),.5)
    _,short=decode(emit(.75,.25,mode),.25)
    score(mode+' direct',P(high)-P(low),h-l)
    score(mode+' two-width',high**2/5,h-4*short)
if len(sys.argv)>1:
    f=csv.writer(sys.stdout,lineterminator='\n')
    f.writerow(['mode','s','width','channel','repetition','positive','negative','missing','portA','portB'])
    f.writerows(raw)
    sys.exit(0)
for d in [.5,.25,.125,.0625]:
    obs=[]
    for s in [.25,.75]:
        t=s*d*d
        c=round(.1-gap(t),13)
        obs.append(orderread(c))
        assert abs(obs[-1]-t)<1.e-11
    print('order roundtrip',d,*(f'{i:.11g}' for i in obs))

def fmt(x):return x.str(8)
def controls(floor):
    # Bounded rate, separate conservative intervals for all count errors.
    h=A(floor)
    lo=h*A('.9999')
    hi=A('1.0001')
    f=A((lo+hi)/2,(hi-lo)/2)
    clock=(f/f).sqrt().sqrt()
    vr=[A(t) for t in ['0','-.8','-.2','.8']]
    result=[]
    for v in vr:
        O=(A(0),A(0)); F=(A('1.2'),A(0))
        B=(A('.45'),A('.35')-v/10)
        C=(A('.65'),A('.35')+v/10)
        def chord(i,j):
            dt=j[0]-i[0]; dx=j[1]-i[1]; y=dt*dt-dx*dx
            assert y>0 and A.pi()/24*y**2*h*10**16>A(2)*10**11,(v,y,h,A.pi()/24*y**2*h*10**16)
            return y/A('1.44')*(f/f).sqrt()
        def loc(i):
            q=chord(O,i)
            t=(1+q-chord(i,F))/2
            return t,t**2-q
        b,p=loc(B); c,q=loc(C)
        r=2*p+2*q-(c-b)**2+chord(B,C)
        assert r>0 and c>b
        arm=r.sqrt()/(b+c)*11/7
        result.append(arm)
    def out(x):
        return f'{float(x.lower()):.7f}..{float(x.upper()):.7f}'
    def passed(x):return x>A('.99') and x<A('1.01')
    print('floor, clock relative, arms relative (0,-.8,-.2,.8), gates',floor,out(clock),*map(out,result),passed(clock),all(map(passed,result)))
for f in ['.95','.97','.99','.999','.9999','1']:controls(f)
