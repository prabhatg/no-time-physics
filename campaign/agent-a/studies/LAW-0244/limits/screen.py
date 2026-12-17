from math import pi, exp, log, sqrt, erf
from csv import reader
from scipy.integrate import quad
with open('lee.csv') as f:
    rows=list(reader(f))[1:]
L,b,s,pos,ab=zip(*[list(map(float,r)) for r in rows])
def interp(x,xx,yy,lg=True):
    for a,c,b,d in zip(xx,xx[1:],yy,yy[1:]):
        if min(a,c)<=x<=max(a,c):
            if lg:return b*exp(log(d/b)*log(x/a)/log(c/a))
            return b+(d-b)*(x-a)/(c-a)
    raise ValueError(x)
def coverage(k,u,v):
    return (erf((k-u)/(sqrt(2)*v))-erf((-k-u)/(sqrt(2)*v)))/2
err=max(abs(coverage(k,u,v)-.95) for k,u,v in zip(ab,b,s))
print('max absolute discrepancy in 95%% probability %.6g'%err)
assert err<.05*.95
for name,curve in [('absolute',ab),('positive',pos)]:
    for a in (1,1/3):
        y=interp(a,curve,L)
        print(name,'strength %.6g log um %.6g mass meV %.6g linear um %.6g'%(a,y,197.3269804/y,interp(a,curve,L,False)))
assert abs(interp(1,ab,L)-38.6)<1 and 50<interp(1/3,ab,L)<56
assert interp(20,L,ab)>1/3 and interp(100,L,ab)<1/3
print('um abs95 pos95 abs95/target sigma fixed_5sigma_factor')
for x in [9.86635,20,35.63,36.3296,36.80,197.3269804/4.3663323,197.3269804/3.8280426,56,63,100]:
    v=interp(x,L,s)
    print('%.6g %.6g %.6g %.6g %.6g %.6g'%(x,interp(x,L,ab),interp(x,L,pos),3*interp(x,L,ab),v,15*v))
print('gap um Yukawa Pa thermal Pa electrostatic_1mV Pa V_equiv_uV thermal_fraction_10pct electrostatic_fraction_10pct')
for gap in [20,52,100]:
    d=gap*1e-6
    lam=36.3296e-6
    q=2*pi*6.67430e-11*19300**2/3
    y=q*lam**2*exp(-d/lam)
    alt=q*lam**2*quad(lambda z:z*exp(-z-d/lam),0,40)[0]
    assert abs(alt/y-1)<1e-6
    t=1.20205690316*1.380649e-23*300/(4*pi*d**3)
    e=8.8541878128e-12*.001**2/(2*d**2)
    print('%d %.6g %.6g %.6g %.6g %.6g %.6g'%(gap,y,t,e,1000*sqrt(y/e),.1*y/t,.1*y/e))
