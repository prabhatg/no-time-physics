import numpy as np
from audit import Q,P,I,X,stats
from math import sqrt,log
t=Q(3,16);n=8
w,c,z,z2,dc,pair,joint,rate,cap,raw,*_=stats(t)
var=4*z/n+2*z2/(n*(n-1))
F=float(dc**2/var)
slope=float(dc/var)
q=6*X*(1-X);b=1-t*X**2
dw=I(-4*q*X**2*b**3)
score=-4*X**2-b*dw/w
proj=(2-4*X)*b-8*t*X**2*(1-X)
lam=I(q*b*b*score*proj)/I(q*b*b*proj**2)
assert I(q*b*b*(score-lam*proj)**2)==w*cap
# A conservative bound on the residual score using |x(1-x)|<=1/4
Rmax=n*float(4/(1-t)+abs(dw/w)+abs(lam)*(2+2*t/(1-t)))+abs(slope)
res=n*float(cap)-F
print('M,t,Ilinear,Icap,lambda,Rmax',n,float(t),F,float(cap)*n,float(lam),Rmax)
rng=np.random.Generator(np.random.PCG64(225484))
def sample(m):
    # Condition on exactly n inside events in each diamond.
    x=np.empty(m*n)
    cursor=0
    while cursor<x.size:
        v=rng.random(x.size)
        v=v[rng.random(x.size)<4*v*(1-v)*(1-float(t)*v*v)**4]
        k=min(len(v),x.size-cursor)
        x[cursor:cursor+k]=v[:k]
        cursor+=k
    x=x.reshape(m,n)
    b=1-float(t)*x*x
    score=(-4*x*x/b-float(dw/w)-float(lam)*(2-4*x-8*float(t)*x*x*(1-x)/b)).sum(1)
    Z=1-rng.random(x.shape)**.5
    y=Z+rng.random(x.shape)*(1-Z)*(1-x)
    r=(x*(y-Z))**.5
    theta=2*np.pi*rng.random(x.shape)
    u=r*np.cos(theta);v=r*np.sin(theta)
    diff=lambda a:a[:,:,None]-a[:,None,:]
    dx=diff(x)
    rel=(dx>0)&(dx*diff(y)>diff(u)**2+diff(v)**2)
    k=rel.sum(2)
    edges=k.sum(1)
    key=edges
    for j in range(4):key=key*(n+1)+(k==j).sum(1)
    pair_fraction=edges*2/(n*(n-1))
    residual=score-slope*(pair_fraction-float(c))
    assert np.all(abs(residual)<=Rmax)
    return edges,key,residual
def draw(log2):
    return [np.concatenate(z) for z in zip(*(sample(4096) for i in range(2**(log2-12))))]
a,b,e=draw(18)
test=draw(20)
print('held-out c,residual mean,expected residual second moment,observed')
print(*(f'{y:.8g}' for y in [np.mean(test[0])/28,np.mean(test[2]),res,np.mean(test[2]**2)]))
for name,train,predict in zip(('pair','pair+layers'),(a,b),test[:2]):
    size=max(np.max(train),np.max(predict))+1
    g=np.clip(np.bincount(train,e,minlength=size)/(20+np.bincount(train,minlength=size)),-1,1)[predict]
    y=2*g*test[2]-g*g
    # One-sided Bernstein, 2.5% per fitted score. All bounded inputs.
    delta=log(40)/len(y)
    q=(4*Rmax+1)*delta/3
    err=q+sqrt(q*q+2*delta*(2*sqrt(res)+1)**2)
    G=np.mean(y)
    se=np.std(y,ddof=1)/sqrt(len(y))
    print(name,'gain SE lower_gain guaranteed_1percent_gain I_lower',*(f'{x:.8g}' for x in [G,se,G-err]),G-err>=.01*F,f'{F+max(0,G-err):.8g}')
from math import comb
def bernstein(f):
    n=f.degree()
    return [sum(f[i]*comb(j,i)/comb(n,i) for i in range(j+1)) for j in range(n+1)]
bb=max(abs(x) for x in bernstein(score-lam*proj))/(1-t)
tight=n*float(bb)+abs(slope)
print('Tighter residual bound',tight)
rng=np.random.Generator(np.random.PCG64(225485))
fresh=draw(20)
for name,train,predict in zip(('pair','pair+layers'),(a,b),fresh[:2]):
    size=(n+1)**4*29
    table=np.clip(np.bincount(train,e,minlength=size)/(20+np.bincount(train,minlength=size)),-1,1)
    g=table[predict]
    y=2*g*fresh[2]-g*g
    C=max(abs(table))
    B=2*C*tight+C*C
    assert max(abs(y))<=B
    delta=log(80)/len(y)
    upper=sqrt(np.mean(y*y))+B*sqrt(2*delta)
    q=(2*B)*delta/3
    err=q+sqrt(q*q+2*delta*upper**2)
    G=np.mean(y)
    print(name,'B gain upper_rms lower_gain guaranteed_1percent_gain I_lower',*(f'{x:.8g}' for x in [B,G,upper,G-err]),G-err>=.01*F,f'{F+max(0,G-err):.8g}')
