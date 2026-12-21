"""Constructive secant interpolation of narrow bins and guaranteed exclusion."""
import mpmath as m
m.mp.dps=50
a=m.mpf('.25')
A=m.mpf('.26'); B=m.mpf('.31'); b=m.mpf('2.25')
def rho(s):return 2*m.sqrt((s-a)*(b-s))/(3*m.pi*s)
def F(S):return m.quad(lambda s:(S-s)*rho(s),[a,S])
rmin=2*m.sqrt((A-a)*(b-B))/(3*m.pi*B)
def Xbin(l,h):
 def W(s):
    x=max(l,s)
    return 2*((h-x)-s*m.log(h/x))/(h-l) if x<h else m.mpf('0')
 return m.quad(lambda s:W(s)*rho(s),[a,l,h]),W
def example(n):
 width=(B-A)/(2*n)
 bins=[]
 for i in range(2*n):
    l=A+(i+m.mpf('.48'))*width
    h=A+(i+m.mpf('.52'))*width
    avg,W=Xbin(l,h)
    x=(h-l)/m.log(h/l)
    bins.append((x,x*avg/2,l,h,avg,W))
 slopes=[m.mpf(0)]
 constants=[m.mpf(0)]
 fit=[]
 for i in range(n):
    x1,y1=bins[2*i][:2]
    x2,y2=bins[2*i+1][:2]
    p=(y2-y1)/(x2-x1); c=y1-p*x1
    w=p-slopes[-1]
    s=(constants[-1]-c)/w
    assert w>0 and (bins[2*i-1][3] if i else a)<s<bins[2*i][2]
    slopes.append(p);constants.append(c);fit.append((s,w))
 for _,_,_,_,avg,W in bins:
    assert abs(avg-sum(w*W(s) for s,w in fit))<m.mpf('1e-40')
 print('interpolate',n,*(f'({float(s):.9f},{float(w):.9f})' for s,w in fit))
print('rmin F(A) X(B)',*(m.nstr(x,10) for x in [rmin,F(A),2*F(B)/B]))
for n in (1,2,5,10,20,100):
 h=(B-A)/(4*n+1)
 tau=min(2*F(A)/B,rmin*h*h/(2*B))
 print('N bins h floorPPM',n,2*n+1,m.nstr(h,9),m.nstr(1e6*tau,9))
 if n<=5:example(n)
from scipy.stats import norm
for N in [1,2,5,10,20,100]:
 K=2*N+1
 h=(B-A)/(2*K-1)
 tau=min(2*F(A)/B,rmin*h*h/(2*B))
 z=norm.ppf(1-.05/(2*K))
 print('N, max relative energy width, sigma ppm, unknown-gap tau ppm',N,
       '%.7g %.7g %.7g'%(m.sqrt(1+h/A)-1,1e6*tau/(2*z),1e6*tau/(1+2*F(B)/B+tau)))
