import mpmath as mp
from scipy.stats import norm
from scipy.integrate import quad
import math
from functools import lru_cache
mp.mp.dps=60
D=mp.mpf
p=D('.0086543123993')
s=D('13.1779289617')
t=s/(1-2*p)
A=t/(t-s)
B=s/(t-s)
times=[D('.08'),D('.16')]
def out(label,*xs):
    print(label,*(f'{float(x):.10g}' for x in xs))
@lru_cache(None)
def coeff(m):
    m2=[0,s,t]
    modes=[[D(0),D(0)] for _ in m2]
    for i in range(80):
        f=0 if i==0 or i%2 else (-1)**(i//2)*mp.pi**i/mp.factorial(i)*((2**i-4)/D(8) if m==4 else -D('.5'))
        for v,mass in zip(modes,m2):
            v.append((f-(mass+D('.25'))*v[i])/((i+1)*(i+2)))
    same=[a+A*b+B*c for a,b,c in zip(*modes)]
    cross=[a-A*b+B*c for a,b,c in zip(*modes)]
    # four stable low-pass stages with unit gain and unit time constant
    filt=same
    for _ in range(4):
        prev=filt
        filt=[D(0)]
        for i,z in enumerate(prev[:-1]):
            filt.append((z-filt[-1])/(i+1))
    return [same,cross,modes[0],filt]
def h(x,i,m=4,n=82):return mp.polyval(coeff(m)[i][:n][::-1],x)
def slope(pair):return mp.log(pair[1]/pair[0],2)
def ratio(m=4,i=1,shift=0):
    return [h(x+shift,i,m)/h(x,0,m) for x in times]
for x in [D('.02'),D('.04')]+times:
    out('time same cross ratio',x,h(x,0),h(x,1),h(x,1)/h(x,0))
    assert max(abs(h(x,i)/h(x,i,n=45)-1) for i in range(4))<D('1e-38')
for m,i in [(4,1),(2,1),(4,3)]:
    r=ratio(m,i)
    out('m index ratios slope',m,i,*r,slope(r))
assert abs(slope(ratio())-D('4.015'))<D('.001')
out('relative early filter gain needed',ratio()[0]/ratio(i=3)[0])
for lag in ['.00001594','.00011594','.01','-.01']:
    out('positive sample time shift, split slope, same slope',lag,slope(ratio(shift=D(lag))),slope(ratio(i=0,shift=D(lag))))
# detection designs
alpha=D('.001349899')
beta=D('.10')
mu=[D('.4')*x for x in ratio()]
delta=mu[1]-mu[0]
z3=norm.isf(float(alpha))
z90=norm.isf(.10)
def nnormal(d):return D((z3+z90)**2)*D('1.6')/d**2
n=nnormal(delta)
out('mean signs, normal per bin, nonpositive early prob',*mu,n,norm.cdf(-float(mu[0]*mp.sqrt(n/(D('.8')-mu[0]**2)))))
scale=h(times[1],0)
out('same late reference both bins, Gaussian N for rescaled difference',n*(1+(scale/h(times[0],0))**2)/2)
# Count bracket union all trials
U=D('1e21')
prob=D('.00001')
eps=mp.sqrt(3*mp.log(2*U/prob)/(D('1e12')*D('.039')**4))
b=((1+eps)/(1-eps))**D('.25')*D('1.00001')
assert D('.08')/b>D('.078')
for a in times:
    out('count bin, mean, low and high timing shifts',a,D(10)**12*(a/2)**4,a-a/b,a*b-a)
out('epsilon and b',eps,b)
for shifts in [[0,0],[D('.00001594')]*2,[D('.00011594')]*2,[x*(b-1)+D('.0001') for x in times]]:
    def normed(i,j,sign,ref):
        x=times[j]
        return h(x+sign*shifts[j],i)/h(x,ref)
    c=max(normed(i,1,1,i)/normed(i,0,-1,i) for i in [0,2])
    d=D('.4')*(normed(1,1,-1,0)-c*normed(1,0,1,0))
    lo=D('.4')*normed(1,0,-1,0)
    a=alpha-prob
    b0=beta-prob
    def N(v):return 2*(1+c*c)*(mp.sqrt(mp.log(1/a))+mp.sqrt(mp.log(1/v)))**2/d**2
    nlog=max(N(b0/2),2*mp.log(2/b0)/(lo*lo))
    assert nlog*10<U
    out('offsets c d N-diff N-log',*shifts,c,d,N(b0),nlog)
    out('split slope bounds',mp.log(normed(1,1,-1,0)/normed(1,0,1,0),2),mp.log(normed(1,1,1,0)/normed(1,0,-1,0),2))
# Expected-style illustrative synthetic evidence
for key,width,bridge in [('fixed',0,True),('gain',.5,True),('kick only',.5,False)]:
    logZ=[]
    for l,w,k in [(0,1,1),(0,1,8.83879882657),(4,.0074031,.821154421416)]:
        def integrand(u):
            return norm.pdf(u)*norm.pdf(.9,k*math.exp(width*u),.5)
        kick=quad(integrand,-16,16,epsabs=1e-13)[0] if width else norm.pdf(.9,k,.5)
        assert kick>0
        z=math.log10(kick)
        # Conservative level from common upper variance .8 per sign
        if bridge:z+=math.log10((.9 if l else float(alpha))*norm.pdf(.1,w,.25))
        logZ.append(z)
    out('log10 evidences '+key,*logZ)
    out('log10 split BF against shared, same '+key,logZ[2]-logZ[0],logZ[2]-logZ[1])
# post-score
def filtered(w):
    cur=coeff(4)[0]
    for i in range(4):
        prev=cur
        cur=[D(0)]
        for j,x in enumerate(prev[:-1]):
            cur.append(w*(x-cur[-1])/(j+1))
    return lambda x:mp.polyval(cur[::-1],x)
def residual(w):
    h0=filtered(w)
    return slope([h0(x)/h(x,0) for x in times])-slope(ratio())
out('residual at low, high rate',residual(D('.001')),residual(D(2)))
root=mp.findroot(residual,(D('.001'),D(2)))
f=filtered(root)
gain=h(times[0],1)/f(times[0])
for x in times:assert abs(gain*f(x)/h(x,1)-1)<D('1e-48')
out('rate gain extra bin model X/S counterfeit X/S',root,gain,h(D('.04'),1)/h(D('.04'),0),gain*f(D('.04'))/h(D('.04'),0))
# final loop above leaves c,d,lo for the count-based calibration
eta=D('.001')
c=c*(1+eta)/(1-eta)
d=D('.4')*(normed(1,1,-1,0)/(1+eta)-c*normed(1,0,1,0)/(1-eta))
lo=lo/(1+eta)
a=alpha-2*prob
b0=beta-2*prob
out('calibration N per ref sign, c d N-diff N-log',2*mp.log(4/prob)/(D('.4')*eta)**2,c,d,N(b0),max(N(b0/2),2*mp.log(2/b0)/lo**2))
