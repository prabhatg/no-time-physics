"""Tagged calorimeter audit. Foreign keys are launch identifiers, never time cuts."""
from math import sqrt, log, sin, asin, pi
from fractions import Fraction as F
import numpy as np

N, L = 2**26, 2**17
rng = np.random.default_rng(373)
ep = sqrt(log(2*22/.01)/(2*N))
cal = [int(rng.binomial(16*N,.5)) for i in range(2)]
def odds(x,r):
    return x*r/(1-x+x*r)
def shape(t,y):
    a,b=y*(1+t),1-t
    u=(1-a)*(1-b)/(a*b)
    return a,b,u
def tags(a,b,u):
    return tuple(int(rng.binomial(N,float(x)/2)) for x in (a,b)), round(2*asin(sqrt(float(u)))*L/pi)
def bounds(k,ref):
    lo = max(0.,(k/N-ep)/(ref/(16*N)+ep/4))
    hi = min(1.,(k/N+ep)/(ref/(16*N)-ep/4))
    assert lo<=hi
    return lo,hi
def angular(x,u):
    return x*u/(1-x+x*u)
def missing(a,b,u):
    return (1-a)*(1-b)-a*b*u
def decode(counts,index):
    if None in counts: return 'incomplete'
    if min(counts)<N//16: return 'below threshold'
    a,A=bounds(counts[0],cal[0])
    b,B=bounds(counts[1],cal[1])
    u,U=[sin(pi*max(0,min(L,index+d))/(2*L))**2 for d in (-.5,.5)]
    return [(1-B,1-b),(angular(a,u),angular(A,U)),(a/(2-b),A/(2-B)),
            (missing(A,B,U),missing(a,b,u))]
def width(pair):
    return (pair[1]-pair[0])/2
print('seed 373, N, bins, anchors, simultaneous epsilon',N,L,*cal,'%.10g'%ep)
print('den y count1 count2 pixel halfwidth/E_target halfwidth/angle_target y_halfwidth m2_lower m2_upper t_relative_shift y_absolute_shift')
e_count=angle_count=yy_count=0
for d in [256,4096,65536]:
    t=F(1,d)
    for y in (F(1,4),F(1,2),F(3,4)):
        a,b,u=shape(t,y)
        ns,tag=tags(a,b,u)
        e,ang,yy,m=decode(ns,tag)
        for val,(lo,hi) in zip([float(t),float(t),float(y),0],(e,ang,yy,m)):
            assert lo<=val<=hi
        z1,z2=odds(a,F(5,4)),odds(b,F(4,5))
        assert odds(z1,F(4,5))==a and odds(z2,F(5,4))==b
        assert missing(z1,z2,u)==0
        dt=abs((1-z2)/t-1);dy=abs(z1/(2-z2)-y)
        assert dt>F(1,5) and dy>F(3,100)
        print(d,y,*ns,tag,*['%.9g'%n for n in (width(e)/t,width(ang)/t,width(yy),*m,float(dt),float(dy))])
        e_count+=width(e)<.2*t
        angle_count+=width(ang)<.02*t
        yy_count+=width(yy)<.002
        if d==4096 and y==F(1,2):
            v=decode((ns[0],ns[1]-ns[1]//100),tag)[3]
            print('undisclosed lost counts, apparent m2 interval','%.9g %.9g'%v)
            assert v[0]>0
print('successes out of 9',e_count,angle_count,yy_count)
ns,tag=tags(*shape(F(1,4096),F(1,16)))
print('threshold',*ns,decode(ns,tag),'lost',decode((None,ns[1]),tag))
assert decode(ns,tag)=='below threshold' and decode((None,ns[1]),tag)=='incomplete'
for g in [F(5,4),F(4,5)]:
    assert odds(F(1),1/g)==1
    print('interior reference, nominal and rival hit probability',F(1,4),odds(F(1,2),1/g)/2)
    assert abs(F(1,4)-odds(F(1,2),1/g)/2)>2*ep
# Fresh local source pulses every label. Watchdog uses internal tick counts.
for length,speed,period in [(F(1),F(9,10),F(1,90)),(F(101,100),F(909,1000),F(1,90)),
                            (F(1),F(9,20),F(1,45))]:
    ticks=length/speed/period
    assert ticks==100
    print('length speed elapsed ticks',length,speed,length/speed,ticks)
