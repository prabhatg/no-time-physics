"""LAW-0501 family 1. Sources and extraction details in paths.md."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from statistics import NormalDist
from math import sqrt, erfc
from itertools import product

getcontext().prec = 60
U = D(10)**18
R0 = D("518295836590863.6") / D("429228004229873.0")
old = D("1.2075070393433378482")
new = D("1.2075070393433377230")
obs = float((new/old).ln()*U)
delta = 103.68
assert abs(delta+obs)<.005
offset = lambda ratio: float((ratio/R0-1)*U)
print("Units 1e-18, old and later vs Bodine axis, change log",*[round(s,6) for s in (offset(old),offset(new),obs)])

# Bodine et al. Fig.3 right axes, top and bottom labeled tick, marker and bar ends.
# Fig.5 center and bar rows. All are approximate zero-based pixel centers.
days = [
 ("Feb28",147.5,184.5,156.5,144.8,168.5,227,179,274),
 ("Mar01",213.5,250.5,238.5,233.5,243.5,220,204,235.5),
 ("Mar05",279,316.5,278,270.8,285.5,240,215,264.5),
 ("Mar06",344.5,382.5,373,370,376,196.5,186,206.8),
 ("Mar09",410.5,448,413.5,408,419,210,189.5,231.5),
 ("Apr03",476.5,514.5,492.5,488,497,216,203,228.5)]
print("date air air_bar air_minus_old air_minus_later paired paired_bar")
def combine(data):
    w = [1/s**2 for _,s in data]
    m = sum(x*r for (x,_),r in zip(data,w))/sum(w)
    return m, 1/sqrt(sum(w)), sum(((x-m)/s)**2 for x,s in data)
air, paired = [], []
low = []
for day,t,b,r,lo,hi,m,a,c in days:
    x = 85-(r-t)*20/(b-t)
    sx = (hi-lo)*10/(b-t)
    y = (205.3-m)*8/(247.3-163)
    sy = (c-a)*4/(247.3-163)
    # Stress all marker and scale rows within +/-2 px.
    low.append(min(85-(r+dr-t-dt)*20/(b+db-t-dt) for dt,db,dr in product((-2,2),repeat=3)))
    air.append((x,sx))
    paired.append((y,sy))
    print(day,*["%.3f"%v for v in (x,sx,x-offset(old),x-offset(new),y,sy)])
for title, data in [('air',air),('paired',paired)]:
    print(title,'approx inverse variance mean, se, Q5',*['%.5f'%v for v in combine(data)])
print("air minimum under pixel shifts minus later %.3f"%(min(low)-offset(new)))
assert abs(combine(paired)[0]+.45)<.15 and abs(combine(paired)[1]-.61)<.10
# Primary is published aggregate, not independent day scores.
N=NormalDist()
cut=N.inv_cdf(1-.05/6)
d,s=-.45,.61
power=lambda mu,se:N.cdf(abs(mu)/se-cut)+N.cdf(-abs(mu)/se-cut)
print("paired: z %.6f p %.6f cutoff %.6f CI %.6f %.6f"%(d/s,erfc(abs(d/s)/sqrt(2)),cut,d-cut*s,d+cut*s))
print("90%% threshold %.6f power at 2 %.6f and at 103.68 %.6f"%((cut+N.inv_cdf(.9))*s,power(2,s),power(delta,s)))
for mu in [-delta,delta]:
    print("log L(%+.2f)/L(0) %.6f"%(mu,(d*d-(d-mu)**2)/(2*s*s)))
print("target fractional upper envelope %.7f"%((abs(d)+cut*s)/delta))
print("uncertainty giving 90%% at target %.6f"%(delta/(cut+N.inv_cdf(.9))))
print("old and later loopback |z| %.6f %.6f"%(1.2/.9,.09/.16))
day_s=86400
tau=delta*1e-18*day_s
print("one way delay ps/day, vacuum-equivalent mm/day, 698nm cycles/day",*[round(v,7) for v in (tau*1e12,tau*299792458*1e3,tau*429228004229873)])
print("two way nonreciprocal ps/day %.7f"%(2*tau*1e12))

# Swapping packages leaves each bias riding the package unresolved.
def rank(rows):
    M=[list(map(F,row)) for row in rows]
    i=0
    for j in range(len(M[0])):
        k=next((k for k in range(i,len(M)) if M[k][j]),None)
        if k is None: continue
        M[i],M[k]=M[k],M[i]
        M[i]=[v/M[i][j] for v in M[i]]
        for k in range(i+1,len(M)):
            M[k]=[v-M[k][j]*w for v,w in zip(M[k],M[i])]
        i+=1
    return i
rows=[[1,p,r,p*r,p] for p,r in product((-1,1),repeat=2)]
ranks=[rank(rows),rank(rows+[[0,1,0,0,0]]),rank([r+[0] for r in rows]+[[0,1,0,0,0,1]])]
print("ranks plain/5, independent local/5, local with new free bias/6",ranks)
assert ranks==[4,5,5]
def responses(w):
    return [sum(x*y for x,y in zip(row,w)) for row in rows]
assert responses([0,5184,0,0,0])==responses([0,0,0,0,5184])
print('matched swap witness in 1e-20',responses([0,5184,0,0,0]))
