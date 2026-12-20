"""Conditional force test. Table 11.4 in Lee, UW dissertation, via the cited transcription."""
from math import exp,log,sqrt,erf
# range micrometers, attractive, absolute, best fit, standard deviation.
rows=[(35,1.77,1.45,.663,.464),(40,1.06,.877,.394,.286),
      (50,.494,.419,.179,.142),(56,.350,.300,.124,.104),
      (63,.251,.218,.0862,.078)]
def interp(x,j,kind='logs',shift=0):
    l,h=next((l,h) for l,h in zip(rows,rows[1:]) if l[0]<=x<=h[0])
    a,b=l[j]+shift,h[j]+shift
    if kind=='logs':return exp(log(a)+log(x/l[0])*log(b/a)/log(h[0]/l[0]))
    return a+(b-a)*(x-l[0])/(h[0]-l[0])
def cross(j,y,x0,x1):
    return x0*(x1/x0)**(log(y/interp(x0,j))/log(interp(x1,j)/interp(x0,j)))
def fmt(*v):
    print(' '.join('%.9g'%x if isinstance(x,float) else str(x) for x in v))
def folded(a,u,s):
    return (erf((a-u)/(sqrt(2)*s))+erf((a+u)/(sqrt(2)*s)))/2
target=1/3
x=52.9204
assert abs(2*(1/sqrt(6))**2-target)<1e-15
fmt('mass meV, potential and force excess for point masses at 52 um',197.32698/x,
    target*exp(-52/x),target*(1+52/x)*exp(-52/x))
fmt('unit absolute, one third absolute, positive crossing um',cross(2,1,35.,40.),
    cross(2,target,50.,56.),cross(1,target,56.,63.))
for m in [52.211,x,53.645]:
    for mode in ['logs','linear']:
        up,ab,u,s=[interp(m,j,mode) for j in [1,2,3,4]]
        fmt('lambda mode positive absolute best sigma conditional z log[L/L0] foldedMass',
            m,mode,up,ab,u,s,(target-u)/s,(u*target-target*target/2)/s**2,folded(ab,u,s))
        assert min(up,ab)>.33642
        fmt("folded within .002 of .95",abs(folded(ab,u,s)-.95)<.002)
    fmt('log-log .0005 down stress positive absolute',*[interp(m,j,shift=-.0005) for j in (1,2)])
fmt('tightening at central range, positive and absolute',*[1-target/interp(x,j) for j in (1,2)])
# Conservative rounding stress treats printed .35 and .3 as rounded to their last SHOWN place.
q=log(x/50)/log(56/50)
fmt('monotone positive floor under nearest-.01 at 56',.35-.005)
fmt('absolute log-log stressed using last shown digit at 56',(.419-.0005)**(1-q)*(.30-.05)**q)
assert .35-.005>.33642
for m in [50.,52.211,x,53.645,56.]:
    u,s=interp(m,3),interp(m,4)
    a,b=0.,1.
    for _ in range(60):
        w=(a+b)/2
        if folded(w,u,s)<.95:a=w
        else:b=w
    fmt('absolute table vs reconstructed Gaussian95',m,interp(m,2),b,'worst excess over strength',b-.33642)
# Reconstruct the nominal LEGACY action with the small matching terms set to zero.
from math import pi
M=2.435e18
f=sqrt(M*.938272)
beta=1/sqrt(6)
q=.02020494*f*f/(4*M*M)
rad=sqrt(8)*(2-q)*1555848.307**2/f
for d,u,Q in [(45000,300000,45000),(100000,100000,30000)]:
    c=-8*beta*(3*(d**4+2*u**4+4*Q**4)+2*1100**4)/(16*pi**2*M*f)
    phase=.0755**2/f
    s=-c/(rad*phase)
    high=(rad**2+phase**2+sqrt((rad**2-phase**2)**2+4*c*c))/2
    low=(rad*phase)**2*(1-s*s)/high
    fmt('D U Q f R low',d,u,Q,f,s,low)
    if low>0:
        wc=197.3269804/(sqrt(low)*1e12)
        fmt('nominal lambda in micrometers',wc)
        assert abs(wc-x)<.0001
    else: assert u==300000
