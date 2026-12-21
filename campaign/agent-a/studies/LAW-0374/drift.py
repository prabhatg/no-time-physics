"""Reproducible projections of published clock-rate boxes."""
from fractions import Fraction as F
from flint import arb, ctx
ctx.prec=180
def b(x):
    return x if isinstance(x,arb) else arb(x.numerator)/x.denominator
def say(label,*V):
    print(label,*(b(x).str(11) for x in V))
def box(c,s):
    return (c-2*s,c+2*s)
O=box(F('-1.2'),F('1.8'))
S=box(-42,33)
Y=box(-31,34)
a,s,y=map(F,('6.95','2.77','8.78'))
def project(e):
    lo,hi=-(O[1]+e)/a,-(O[0]-e)/a
    def section(x):
        return max(S[0]+s*x,Y[0]+y*x)-e,min(S[1]+s*x,Y[1]+y*x)+e
    l,h=section(lo)[0],section(hi)[1]
    # The two strip edges are increasing. Endpoints are feasible.
    assert l<=section(lo)[1] and section(hi)[0]<=h
    print('extra budget',e,'exact A,C',lo,hi,l,h)
    say('A,C',lo,hi,l,h)
    return lo,hi,l,h
A,B,L,U=project(0)
assert (A,B)==(-F(48,139),F(96,139))
assert L==-99+y*A and U==24+s*B
project(1)
kp=(1-F(2,9))*(1-F('.048')+F('.0017'))
kg=F('.002')*F(7,9)
K=kp+kg
assert K==F(66899,90000)
sl,sh=-F(24)/K,F(99)/K
say('kp,kg,K,matched sigma interval',kp,kg,K,sl,sh)
assert sh-sl<300
# Radius-dependent optical drift in atomic units
fs=F('.0024')*(2-F('.34'))*F(7,9)
say('field shift slope, extrema on matched interval',fs,fs*sl,fs*sh)
assert O[0]<fs*sl<fs*sh<O[1]
say('A=0,free g,assumed field shift only: S',O[0]/fs,O[1]/fs)
# KRb published effective electron-to-mass ratio
km=F('.71331004410')
kr=box(3000,10000)
say('KRb only S then M',kr[0]/km,kr[1]/km,-kp*kr[1]/km,-kp*kr[0]/km)
# Zero clock readings despite a nonzero alpha and mass drift
x,m,G=F(5),F(200),F(0)
obs=(-a*x,m-G-s*x,m-G-y*x)
gains=(-obs[0],-obs[1],-obs[2])
assert all(u+v==0 for u,v in zip(obs,gains))
say('rival gain rates',*gains)
for t in [3,10**6,-10**12]:
    assert all(l<=r<=h for (l,h),r in zip((O,S,Y),(0,t-t,t-t)))
# Follow-up comparison after reading Yb/Cs arXiv:2212.05721 Fig 4
kb=(1-F('.046'))*F(7,9)
say('Yb/Cs literature sensitivity, |d| at 0.3,0.4 GeV/cm^3',kb,
    arb('1.6e-6')/(arb(2).sqrt()*b(kb)),
    arb('1.6e-6')*(arb(3)/4).sqrt()/(arb(2).sqrt()*b(kb)))
# Assumed rounded constants. Natural units for density.
m=arb('1e-18')
rho=arb('4e8')*arb('1.973269804e-5')**3
w=m/arb('6.582119569e-16')
period=2*arb.pi()/w
amp=arb('1e-6')*(2*rho).sqrt()/m/arb('2.435e27')
say('period s, density eV^4, sigma amplitude, E3/E2, Sr/Cs amplitudes',
    period,rho,amp,b(fs)*amp,b(K)*amp)
for dt in (100,86400,period):
    z=w*dt/2
    tr=z.sin()/z
    say('gate s, transfer, signed Sr/Cs amplitude',dt,tr,-tr*b(K)*amp)
assert tr.contains(0) and abs(tr)<arb('1e-45')
delay=2*(w*arb('.01')/2).sin()
say('delay factor, amplitude at unit response',delay,delay*amp)
