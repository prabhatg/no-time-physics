import sys
sys.path.insert(0,'order')
from bounds import armprob,countprob,thermal
from cuts import *
ctx.prec=192
T=solve(lambda t:totals(common(t))[0]-B,4,6,149)
def moment(i):
 a,s,d=rows[i]; b=beta(i,T)
 if b==0:return A(0)
 P=b.atanh();R=(b/(1-b*b)+P)/2;U=b/(4*(1-b*b)**2)+3*R/4
 V=[U]
 for k in range(1,4):
  V.append(V[-1]-R);R-=P;P-=b**(2*k-1)/(2*k-1)
 return 2*a*a*((s-2*d)*V[3]+5*d*V[2])/30
n=sum(moment(i) for i in range(5))
assert n.overlaps(calc(common(T),lambda t,T,J:t*T))
h=2*A.pi()/3*n
d=A(9801)/50000000
# arm success requires at least one outer-tag event
def ceiling(m):return 1-(-2*m*d).exp()
def first(f):
 for i in range(1,1025):
  u=f(h*i)
  if u>A('.9'):return i
  assert u<A('.9')
 raise ValueError
low=first(ceiling)
def arm(m):
 if ceiling(m)<A('.9'):return ceiling(m)
 return armprob(m)
stat=[first(f) for f in (countprob,arm,lambda m:arm(m)*countprob(m))]
print('first possible outer, first time, spatial, both copies',low,*stat)
print('copies and lower 1e-10 ticks time spatial joint sufficient thermal sufficient all')
for i in sorted(set([low,stat[1]-1,*stat[1:],512,1024,4096])):
 m=i*h
 a=countprob(m);b=armprob(m);t=thermal(m)
 print(i,*[tick(x.lower()) for x in (a,b,a*b,t,a*b*t)])
print('one copy time and outer ceiling',tick(countprob(h)),tick(ceiling(h)))
