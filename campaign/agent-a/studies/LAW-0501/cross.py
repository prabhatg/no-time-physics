"""Two-campaign supplemental errors and a prospective crossed design, dimensionless per 1e-18."""
from fractions import Fraction
from itertools import product
from statistics import NormalDist
from math import sqrt,ceil,log,pi
from random import Random
def rank(A):
    v=[list(map(Fraction,row)) for row in A]
    i=0
    for j in range(len(v[0])):
        k=next((k for k in range(i,len(v)) if v[k][j]),None)
        if k is None: continue
        v[i],v[k]=v[k],v[i]
        v[i]=[a/v[i][j] for a in v[i]]
        for k in range(len(v)):
            if k!=i and v[k][j]:
                v[k]=[x-v[k][j]*y for x,y in zip(v[k],v[i])]
        i+=1
    return i
def dot(row,y):return sum(a*b for a,b in zip(row,y))
def walsh(a,b,r):return [1,a,b,a*b,r,a*r,b*r,a*b*r]
rng=Random(501)
pairs=list(product((-1,1),repeat=2))
rng.shuffle(pairs)
rows=[walsh(a,b,r) for a,b in pairs for r in [-1,1]]
diff=[[x-y for x,y in zip(v,u)] for u,v in zip(rows[::2],rows[1::2])]
print("example assignments",pairs)
print("cell and paired differences ranks",rank(rows),rank(diff))
I=[[int(i==j) for j in range(12)] for i in range(12)]
A=[r+[1,1,r[1],r[2]] for r in rows]
print("nullity (G,B,Y transport,S transport), remaining after each independent measurement")
for k in range(5):
    V=A+I[8:8+k]
    assert rank(V)==8+k
    print(k,len(V),rank(V),12-rank(V))
assert rank(A+[[0]*8+[1,0,0,0]]*30)==9
print('single uncalibrated extra tap rank and columns',rank([r+[0] for r in A]+[I[9]+[1]]),13)
# Hidden response, readout and recovery. Include local tag drift and both signs.
def observed(pair,r,t,true,drift):
    a,b=pair
    return dot(walsh(a,b,r),true[:8])+true[8]+true[9]+a*true[10]+b*true[11]+t*dot(walsh(a,b,r),drift)
def invert(record):
    return [sum(v*r[i] for v,r in zip(record,rows))/8 for i in range(8)]
def trial(true,drift):
    data=[]
    for i,pair in enumerate(pairs):
        for r in (-1,1):
            t=2*i-7
            data.append((observed(pair,r,t,true,drift)+observed(pair,r,-t,true,drift))/2)
    return invert(data)
for j in range(300):
    beta=[rng.randrange(-500,501) for i in range(12)]
    drift=[rng.randrange(-40,41) for i in range(8)]
    x=trial(beta,drift)
    for k,i in enumerate([0,0,1,2]):x[i]-=beta[k+8]
    assert x==beta[:8]
    alt=beta[:]
    for k,i in enumerate([0,0,1,2]):
        alt[i]+=19*(k+1);alt[k+8]-=19*(k+1)
    assert trial(beta,drift)==trial(alt,drift)
print("300 hidden linear-drift recovery and exact alias cases")
print('quadratic drift aliases in first four channels',invert([(2*i-7)**2 for i in range(4) for _ in (-1,1)])[:4])
# Additional route scores for B #1060. Old fiber-only loop from arXiv:2005.14694v1, as flagged by B.
N=NormalDist()
cut=N.inv_cdf(1-.05/18)
print('supplement critical',round(cut,7))
for name,y,s in [('old air-fiber',-.45,.61),('old fiber loop',-.20,.50),('new loop',.09,.16)]:
    print(name,'z %.5f p %.6g abs_endpoint %.5f design90 %.5f'%(y/s,2*N.cdf(-abs(y/s)),abs(y)+cut*s,(cut+N.inv_cdf(.9))*s))
    for model in [-103.68,103.68]:
        print('fixed net %.2f logLvs0 %.3f'%(model,(y*y-(y-model)**2)/(2*s*s)))
# Bias for a static rotation cancels in frequency, difference is proportional to area rate.
c=299792458
omega=7.292115e-5
area=103.68e-18*c*c/(2*omega)
print('Sagnac equivalent area rate m2/s (one-way half of loop)',round(area,3))
print('differential phase stored delay per day ps',round(103.68e-18*86400*1e12,6))
cut=N.inv_cdf(1-.01/4)
print('prospective cut %.6f'%(cut))
needed=10/(cut+N.inv_cdf(.9))
for floor in [0,1,2,2.5]:
    n=ceil(100/(needed**2-floor**2)) if needed>floor else None
    if n:
        z=10/sqrt(100/n+floor**2)
        print(floor,n,'blocks, power %.6f'%(N.cdf(z-cut)+N.cdf(-z-cut)))
    else:print(floor,'no finite blocks')
# Missing a full pair setting destroys one two-way contrast if no assumptions on interactions.
assert rank(rows[:-2])==6
print('loss of one configuration matrix rank',rank(rows[:-2]))
