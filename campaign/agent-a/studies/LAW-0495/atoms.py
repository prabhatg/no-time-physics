"""Review supplement. Published row reanalysis and exact finite controls."""
from score import c,e,hb
from math import *
from statistics import NormalDist,mean,stdev
from itertools import product
from fractions import Fraction as F
import csv
m=2.207e-25
h=6.62607015e-34
t=5.391247e-44
w=m*c**2*2*pi/h
theta=t*w
g=9.8;R=6.37e6
u=g*R/c**2
r=-expm1(-u)
one=-log1p(-4*r*(1-r)*sin(theta/2)**2)/t
two=-log1p(-4*r*r*(1-r*r)*sin(theta/(1+r))**2)/(2*t)
print('step %.9g, r %.9g, single D %.10g/s paired D %.10g/s 20s deficit %.9g'%(theta,r,one,two,-expm1(-two*20)))
print('1 percent loss time s %.9g'%(-log(.99)/two))
print('oriented weak height frequency Hz %.9g'%(m*g*3.9e-6/h))
for v in [2*h/(m*852e-9),.1]:
    print('rapidity upper v %.9g isolated excess rad %.10g'%(v,theta*2*sinh(atanh(v/c)/2)**2))
cap=20*theta*2*sinh(atanh(.1/c)/2)**2+4*w*(t*20/c)**2
print('conservative gyro excess phase rad %.10g'%cap)
N=NormalDist()
thr=N.inv_cdf(1-.0125/6)
def normalTail(x):return erfc(x/sqrt(2))/2
pts=[tuple(map(float,row)) for row in list(csv.reader(open('Xu2b.csv')))[1:] if float(row[1])==1050.7]
assert len(pts)==6
print('Xu 6 one-sided threshold %.9g'%thr)
for tag,D,C0 in [('raw',one,1),('two',two,1),('smooth',0,1),('two-half',two,.5)]:
    ll=0;mx=-inf
    for ms,hold,obs,err in pts:
        C=C0*exp(-D*hold*.001)
        Z=(obs-C)/err
        ll-=max(Z,0)**2/2
        mx=max(Z,mx)
        if tag=='raw':
            print('motion %.4g ms C %.7f z %+.6g upperP %.6g with drift z %.7g'%(ms,C,Z,normalTail(Z),(obs-C*exp(-.002*D*ms))/err))
    print(tag,'max z %+.9g log profile vs smooth %.9g min-max power .4 %.5g %.5g best-case 1 %.8g'%(mx,ll,*[func(normalTail(thr+(C-v)/p[-1]) for p in pts) for v,func in [(.4,min),(.4,max),(1,max)]]))
rows=list(csv.DictReader(open('rotation.csv')))
vals=[]
for row in rows:
    nominal={'X':221.5702,'Y':221.5574}[row['axis']]
    phi=nominal*(int(row['interval_ms'])/800)**3
    diff=(float(row['phase_rad'])/phi-1)*1e6
    vals.append(diff)
    print('ID',row['id'],'expected %.7f residual ppm %+.7g'%(phi,diff))
se=stdev(vals)/sqrt(len(vals))
print('unweighted relative mean %.9g ppm sem %.9g scatter %.9g z %+.7g'%(mean(vals),se,stdev(vals),mean(vals)/se))
paired=[mean([a,b]) for a,b in zip(vals[:6],vals[6:])]
print('clustered six-pair sem %.9g no 801 mean %.9g'%(stdev(paired)/sqrt(6),mean([v for v,row in zip(vals,rows) if int(row['interval_ms'])==800])))
sd=hypot(25,1.2)
z=mean(vals)/sd
z0=(mean(vals)+1e6)/sd
crit=N.inv_cdf(1-.0125/2)
dy=cap/221*1e6/sd
power=lambda shift:normalTail(crit-shift)+normalTail(crit+shift)
print('rotation convention z %+.9g p %.9g, log LR vs zero %.8g power %.8g'%(z,2*normalTail(abs(z)),.5*(z0*z0-z*z),power(1e6/sd)))
print('log LR absolute maximum vs kinematic %.9g power %.8g'%(abs(z)*dy+.5*dy**2,power(dy)))
# Check positive event histories pointwise, and first delivery on an open slot.
for veto in [F(0),F(1,5),F(1,2),F(1)]:
    gain=2/(1+veto)
    avg=F(0)
    for a,b in product((0,1),repeat=2):
        p=(1-veto if a else veto)*(1-veto if b else veto)
        out=a*gain+(1-a)*b*gain
        avg+=p*out
        assert out==gain*int(bool(a+b))
    assert avg==2*(1-veto)
    print('veto',veto,'mean in two',avg)
# Binary inputs, 2 distinct rails. Enumerate allowed distances, no finite route oracle.
for L in (1,2,3):
    for moves in product((-1,1),repeat=L):
        for rail in (0,1):
            pos=0;labels=set()
            for i,j in enumerate(moves):
                labels.add((rail,pos,i));pos+=j
            assert len(labels)==L
# Quantized modular carry even when delivery on closed events is allowed.
cases=0
for d in range(1,8):
    for seed in range(d):
        for seq in product(range(d+1),repeat=4):
            v=seed;total=0
            for j in seq:
                z,v=divmod(v+j,d)
                total+=z
                assert 0<=v<d
            assert d*total-sum(seq)==seed-v
            cases+=1
print('causal remainder cases',cases)
