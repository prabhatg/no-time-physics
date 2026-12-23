from math import sqrt,comb,asin,cos,sin,pi
from scipy.stats import binom,beta
import numpy as np
from scipy.linalg import expm,norm
n=7
g=[sqrt(j*(8-j))/2 for j in range(1,8)]
H=np.diag(g,1)+np.diag(g,-1)
def rates(x):
    return 7*x*(1-x)**5*(1+2*x),35*x**3*(1-x)**3
for t in np.linspace(0,pi,201):
    p=abs(expm(-1j*H*t)[:,0])**2
    x=sin(t/2)**2
    assert np.allclose([p[1]+p[2],p[3]+p[4]],rates(x),atol=1e-13,rtol=0)
for q in [[1,2],[3,4]]:
    rest=sorted(set(range(8))-set(q))
    assert abs(norm(H[np.ix_(q,rest)],2)-sqrt(15)/2)<1e-13
    assert abs(expm(-1j*pi*H[np.ix_(rest,rest)])[-1,0])<1e-13
print('chain rates',*(round(i,8) for i in g))
print('peak %.10f %.10f'%(rates((sqrt(15)-1)/14)[0],rates(.5)[1]))
print('one stop %.10f rates %.10f %.10f'%(2*asin(sqrt(.125)),*rates(.125)))
def high(p):return .03+.93*p+.005
def low(p):return .01+.89*p-.005
def design(null,true,alpha,power,maxn):
    print('hit probabilities %.10f %.10f'%(null,true))
    nn=np.arange(1,maxn+1)
    cutoff=binom.isf(alpha,nn,null).astype(int)+1
    size=binom.sf(cutoff-1,nn,null)
    pw=binom.sf(cutoff-1,nn,true)
    j=np.where((size<=alpha)&(pw>=power))[0][0]
    n,k=int(nn[j]),int(cutoff[j])
    print('n %d k %d size %.10f power %.10f'%(n,k,size[j],pw[j]))
    return n,k
u,v=rates(1/8)
design(high(v),low(u),.01,.99,300)
N,k=design(high(.375),low(7/16),.04,.90,40000)
print('CP lower at cutoff %.10f'%((beta.ppf(.04,k,N-k+1)-.035)/.93))
p=7/16
q=.02+.91*p
print('nominal target rate %.10f Fisher %.10f'%(q,.91**2/(q*(1-q))))
design(.02+.91*.375,q,.04,.90,5000)
for y in [200,9300]:
    print('calibration design only %d %.10f %.10f'%(y,beta.ppf(.0025,y,10001-y),beta.ppf(.9975,y+1,10000-y)))
# Cross-check via ensemble wrong-probability flux. Integrate cap envelope by quadrature.
from scipy.integrate import quad
r=.01
s=2
v=quad(lambda t:sqrt(r),0,s)[0]
def bound(x):return 1-max(0,sqrt(.5)-x)**2
print('flat flux %.10f'%bound(v))
for ret in [False,True]:
    u=asin(sqrt(r))
    z=quad(lambda t:sin(min(t,u,s-t if ret else u)),0,s,points=[u,s-u])[0]
    m=1+int(ret)
    assert abs(z-(m*(1-cos(u))+(s-m*u)*sqrt(r)))<1e-12
    print('return %d envelope %.10f success ceiling %.10f'%(ret,z,bound(z)))
