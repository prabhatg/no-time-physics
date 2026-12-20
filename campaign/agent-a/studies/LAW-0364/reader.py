"""Spectral gate with exposure recorded to first and second arrivals."""
import numpy as np
from scipy.stats import beta
rng=np.random.default_rng(364600)
U=128
s={2:(.166697,.1667055,.166714),4:(.057121,.0571235,.057126)}
def draw(k,b,N):
    score=0
    for i in range(0,N,2**15):
        n=min(2**15,N-i)
        t=np.sqrt(rng.exponential(size=(k,n))*24/np.pi)/(4*rng.gamma(2,size=(k,n)))
        dose=rng.uniform(0,U,n)*b*t.sum(0)
        score+=(rng.exponential(size=n)>dose).sum()
    return score
def bounds(v,N,b):
    # M(b_true) = M(b_fixed) * b_fixed/b_true
    l,m,h=s[b]
    left=U*beta.ppf(.0025,v,N-v+1)/1.005*m/h
    right=(U*beta.ppf(.9975,v+1,N-v)/.995+16*np.pi**2*(h/l)**2/(np.e*U))*m/l
    return left,right
def pair(x,y,N,b):
    a,c=bounds(x,N,2)
    d,e=bounds(y,N,b)
    return '%.7f %.7f'%(a-e,c-d)
print('model N hits_F hits_V joint99 delta_M_lo delta_M_hi')
for tag,k,b in [('split',4,4),('shared',2,2),('common',4,2)]:
    for n in (14,18,22):
        N=2**n
        x=draw(2,s[2][1],N)
        y=draw(k,s[b][1],N)
        print(tag,N,x,y,pair(x,y,N,b))
        if tag=='split' and n==22:
            v=rng.binomial(y,.8)
            print('unmodeled-loss',N,x,v,pair(x,v,N,b))
p,q=.2849695,.3462925
a=np.sqrt(p*q)
print('u=10 port midpoints real overlap phase0 phase90 dephased visibility')
print(*('%.7f'%v for v in [a,(p+q+2*a)/4,(p+q)/4,(p+q)/4,2*a/(p+q)]))
print('slope agreement r, upper Mdiff')
for r in (.9,.99,.999,.9999):
    print(r,'%.8f'%((4*np.pi*np.sqrt((1-r**2)/2)-9.513783*(1-r))/r))
