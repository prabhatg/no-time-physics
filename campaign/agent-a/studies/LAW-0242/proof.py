import z3 as z
from flint import arb,ctx
from math import sqrt,sin,cos,pi,exp,comb
import numpy as np
from scipy.stats import poisson,binom
def check(tag,*conds,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*conds)
    result=s.check()
    print(tag,result)
    assert result==expect
a,b,c,d,x,y,u,v,r,t=z.Reals('a b c d x y u v r t')
check('pole gain',a>=0,b>=0,4*a*b>(a+b)**2+4*d*d)
check('linear budget',a>=0,b>=0,a+b==1,x<=1,y<=1,a*x+b*y>1)
check('uniform force',a+b==0,x==y,a*x+b*y!=0)
check('band vs line',a>0,x>1,a*x>a,expect=z.sat)
check('finite response',a*a+b*b==1,a*x+b*y==1,(a*x*u+b*y*v-a*a*u-b*b*v)**2>
      (x*x+y*y-1)*(a*a*b*b*(u-v)**2))
check('two arm twins',x==z.Q(1,10),y==z.Q(3,10),x*x+(1-x)**2/4==y*y+(1-y)**2/4,
      x+(1-x)/4!=y+(1-y)/4,expect=z.sat)
check('known local oscillator',a>0,b>0,x*(a+b)==4*a*b,x>4*b)
check('gauge phase difference',x+y==a+b,x!=a,expect=z.sat)
check('one charge moves',a+b==c+d,b==d,c!=a)
check('token depletion',x>=0,x<=z.Q(401,100),a>=4*10**12,(x+x*x)*10**10>a)
check('cantelli error',x>=0,x<=z.Q(63,1000),y*(x+1)==x,y>=z.Q(7,100))
check('zero signal',u>0,v==0,u*v>0)
ctx.prec=256
L=arb('4.7647379955e12 +/- 1e3')
e=arb('2.0783568276e-29 +/- 1e-38')
# enclose ceil(16/delta^2), scaled by delta^2
t=arb('16 +/- 1e-54')
o=1-1/(2*L)
p=t*(e/2).sin()**2/e**2
rel=1/(t*(e.sin()/e)**2*o**2)+(1/o**2-1)
loss=(p+p*p)/L
assert p<4.01 and rel<.063 and rel/(1+rel)<.07 and loss<1e-10
print('nominal Poisson sample: mean shifts, relative variance upper, Cantelli upper, loss upper',*[str(i.mid().str(10,radius=False)) for i in [p,rel,rel/(1+rel),loss]])
# Check finite sequential sign laws vs direct branch sum. Truncated Poisson token.
for lam in [2,20,100]:
    r=np.sqrt(poisson.pmf(np.arange(260),lam))
    r/=np.linalg.norm(r)
    for n in [3,9]:
        C=np.correlate(r,r,'full')[len(r)-1:]
        c,s=cos(.4),sin(.4)
        means=[]; fidelity=0
        for k in range(n+1):
            f=r.copy()
            for j in range(n):
                f=np.convolve(f,[c,s if j<k else -s])/sqrt(2)
            prob=comb(n,k)*(f@f)
            means.append(prob)
            fidelity+=comb(n,k)*(r@f[:len(r)])**2
        m=sin(.8)*C[1]
        ts=2*np.arange(n+1)/n-1
        variance=(1-m*m)/n+(1-1/n)*sin(.8)**2*((1+C[2])/2-C[1]**2)
        assert abs(ts@means-m)<1e-12 and abs((ts-m)**2@means-variance)<1e-12
        assert abs(fidelity-binom.pmf(np.arange(n+1),n,s*s)@C[:n+1]**2)<1e-12
        print('finite lambda N majority_error return',lam,n,'%.10g %.10g'%(sum(means[:(n+1)//2]),fidelity))
