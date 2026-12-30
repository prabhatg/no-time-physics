"""Matter audit. SI, no fitted values. Python standard library."""
from math import exp,expm1,log1p,log,pi,sin,sqrt
c=299792458
D=5.391247e-44
h=6.62607015e-34
hb=h/(2*pi)
u=9.8*6.37e6/c**2
m=2.207e-25
da=1.66053906892e-27
def rate(M,f=0):
    theta=M*c*c*D/hb
    w=exp(-u)*(-expm1(-(1-f)*u))
    a=4*w*sin(theta/2)**2
    return -log1p(-a)/D
g=rate(m)
print('u %.10g theta %.10g Earth Cs rate %.10g /s lifetime %.10g s'%(u,m*c*c*D/hb,g,1/g))
assert abs(g/(m*c*c/hb)**2/D/(exp(-u)*(-expm1(-u)))-1)<1e-12
for t,lower in ((20.0207,.00496894205),(20.0207,.0168020248),(70.,None)):
    print('Cs t %.6g cap %.10g'%(t,exp(-g*t)))
    if lower:
        target=-log(lower)/t
        lo,hi=0.,1.
        for _ in range(60):
            mid=(lo+hi)/2
            if rate(m,mid)>target: lo=mid
            else: hi=mid
        print('lower %.8g Gamma %.8g fmin %.9g'%(lower,target,hi))
a=c*D
print('pitch %.9g m zone width %.9g kg m/s retained axial fraction %.9g'%(a,h/a,2*sqrt(7)*a/943e-9))
print('Panda ejection case rate over reported reciprocal lifetime %.8g required launch mass %.9g kg'%(14*g,980*m*exp(g*70)))
print('Cs incoherent constituents, ideal equal masses, rate %.9g /s'% (133*rate(m/133)))
print('kDa rate/s peak_chord_nm exponent_160 exponent_170 fractional_rate_for_V0.08_at160')
for kDa in (143,172,197,400,1000):
    M=1e3*kDa*da
    L=.983
    d=133e-9
    r=rate(M)
    xi=h*L/(M*160*d)
    num=2*L*r
    print('%d %.9g %.7g %.8g %.8g %.8g'%(kDa,r,xi*1e9,num/160,num/170,log(2/.08)/(num/160)))
n=172000/22.99
print('172 kDa at 160 m/s independently sampled Na atoms exponent %.9g'% (2*.983/160*n*rate(22.99*da)))
