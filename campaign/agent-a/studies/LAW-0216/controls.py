import csv
from statistics import mean
from math import sqrt
from flint import arb as A,ctx
import z3 as z
ctx.prec=200
with open('poisson.csv') as f:r=list(csv.DictReader(f))
def chord(g):
    x=[int(i['N']) for i in r if i['class']==g]
    assert len(x)==128
    return mean(x)**.25
ref,c,a,b,u,v=map(chord,('reference','clock','A','B','AB','BA'))
k=(a+b)/2
arm=sqrt(k*k+((u*u-v*v)/(4*k))**2-(u*u+v*v)/2)
print('old Poisson panel with and without reference','%.8f %.8f %.8f %.8f'%(c/ref,arm/ref,c/a,arm/k))
B=8*A(2).log()/3
m=A(2)/5
s=A(16).log()/15
assert (s-B/10).contains(0)
hi=s*(s+m*m)/2
lo=s*(s-m*m)/2
for label,t in [('bright',hi),('dark',lo),('per detected dark fraction',lo/(lo+hi)),('visibility',m*m/s),('lost or side ports',1-s*s),('shared arms bright',s*s)]:
 print(label,t.str(12))
assert lo>0
# Two-point attenuation analogue: w=1/4 or 1, with equal probabilities.
# A shared amplitude and random sign reproduces both output probabilities in the mean.
# Can the recorded arm transmissions plus the same mean distinguish?
q=z.Real('flip')
c=z.Q(5,8);d=z.Q(17,32)
S=z.Solver(); S.add(q>=0,q<=1,(1-2*q)*d==c*c)
assert S.check()==z.sat
print('shared attenuation with phase flips',S.model())
S.add(d*d==((z.Q(257,512))))
assert S.check()==z.unsat
print('joint intensity products exclude perfectly shared law',S.check())
# Continuum control E h^2=1/16
assert s**2< A(1)/16
print('E paired h products local versus shared',(s*s).str(12),A(1)/16)
# Conditional intensity mixing gives a lower bound on Fano for any fixed ordinary four-volume.
for name,alpha,g in [('primary',A(2),2),('repair',A(5)/2,1)]:
 def moment(j):
    return (alpha+1+j).gamma()*(9-alpha-j).gamma()/((alpha+1).gamma()*(9-alpha).gamma())
 Z=moment(4-g)+moment(4)
 # h >= r^g/(1+r)^g ; integrate exactly for g=1 or 2 via partial fractions?
 # primary E[h/r^4]=E[1/r^2-1/(1+r^2)] >= E[1/r^2]-1
 lower=moment(-2)-1 if g==2 else (alpha-2).gamma()*(13-alpha).gamma()/((alpha+1).gamma()*(9-alpha).gamma()*10)
 print(name,'ordinary intensity; Fano >= volume times', (1/Z).str(12),(lower-1/Z).str(12))
 assert lower>1/Z
