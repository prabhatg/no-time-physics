"""Steffen et al., arXiv:1404.3994, Fig 4b and Methods. See force.md."""
from math import sqrt, pi
from statistics import mean, NormalDist

h=6.62607015e-34
u=1.66053906892e-27
m=132.9054519610*u
d=433e-9
T=20e-6
gravity=9.80665
# 1224x1584 px, p. 4, from top left. Nonzero centers read from markers only.
X=[179.0,597.0]
Y=[1012.0,1249.0]        # 0 and -0.6 cycles
raw={
4:[(218.5,1016.5),(257.5,1026.5),(296.5,1050.5),(336,1056.5),(375,1059),
   (414.5,1066),(453.5,1065),(493,1089.5),(532,1102),(571,1107)],
12:[(218.5,1050.5),(257.5,1073.5),(296.5,1106),(336,1129.5),(375,1160),(414.5,1194.5)],
20:[(198,1033),(218.5,1064),(238,1088),(257.5,1106.5),(277,1129.5),
    (296.5,1169),(316.5,1171.5),(336,1213.5)]}
def center(z):
    return [w-mean(z) for w in z]
def slope(x,y):return sum(a*b for a,b in zip(x,y))/sum(a*a for a in x)
def rms(z):return sqrt(mean(v*v for v in z))
sx=X[1]-X[0]
sy=Y[1]-Y[0]
scale=.6*sx/(5*sy)
# Bound changes of centered sums from moving all centers and tick endpoints ±1 px.
def interval(points):
    x,y=(center(v) for v in zip(*points))
    xx=sum(a*a for a in x);xy=sum(a*b for a,b in zip(x,y))
    errxx=2*sum(map(abs,x))+len(x)
    errxy=sum(map(abs,x))+sum(map(abs,y))+len(x)
    assert xx>errxx and xy>errxy
    low=.6*(sx-2)/(5*(sy+2))*(xy-errxy)/(xx+errxx)
    high=.6*(sx+2)/(5*(sy-2))*(xy+errxy)/(xx-errxx)
    return (-high,-low)
q=m*gravity*T
per=-q*d/(2*h)
critical=NormalDist().inv_cdf(1-.05/18)
limit=critical+NormalDist().inv_cdf(.9)
print('mass kg %.9g q/g %.9g cycles/g/shift %.9g cutoff %.6f'%(m,q,per,critical))
out={}
for n,pts in raw.items():
    x=[5*(i-X[0])/sx for i,j in pts]
    y=[-.6*(j-Y[0])/sy for i,j in pts]
    a,b=center(x),center(y)
    s=slope(a,b)
    p=per*n
    zero=slope(x,y)
    physical=[j-p*i for i,j in zip(a,b)]
    fit=[j-s*i for i,j in zip(a,b)]
    print('n',n,'total nonzero',len(pts))
    print(' acceleration/phase cycles',' '.join('%.4f/%.4f'%(i,j) for i,j in zip(x,y)))
    print(' predict %.7f fit %.7f fixed-origin %.7f fit/predict %.6f'%(p,s,zero,s/p))
    print(' RMS cycles no response %.6f mechanical %.6f fitted %.6f'%(rms(b),rms(physical),rms(fit)))
    print(' ±1 pixel conservative slope [%.7f,%.7f]'%interval(pts))
    print(' nominal separation and implied separation um %.6f %.6f'%(d*n/2*1e6,-s*h/q*1e6))
    print(' prospective slope SE for 10 percent relative error %.7f cycles/g'%(abs(p)*.1/limit))
    assert abs(p*2*pi+q*(d*n/2)/(h/(2*pi)))<1e-12
    assert rms(physical)<rms(b)
    out[n]=s
print('calibrate at 4 shifts only')
for n in (12,20):
    print(n,'observed ratio %.5f predicts slope %.7f fit minus forecast %.7f'%(out[n]/out[4],out[4]*n/4,out[n]-out[4]*n/4))
print('one relative cell first return g %.6f, frequency E*/h %.6f Hz'%(h/(q*d),h/(2*m*d*d)))
# Same nominal accelerations across all n. Independent offsets for each data series.
for n in raw:
    indices=[1,3,5,7] if n==20 else [0,1,2,3]
    pts=[raw[n][j] for j in indices]
    print('shared grid slope',n,'%.7f'%(-scale*slope(center([i for i,j in pts]),center([j for i,j in pts]))))
# q* alias: a separation of n/2 cells also has return at q*/(n/2).
for n in (4,12,20):
    print('ideal first complete phase turn g',n,'%.5f'%(1/(abs(per)*n)))
