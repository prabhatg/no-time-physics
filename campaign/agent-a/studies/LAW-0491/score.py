"""Author evaluator. All results based on quoted summaries. Separate sensitivities."""
import csv
from math import exp, sqrt, hypot, log, pi, atan, ceil, sin
from statistics import NormalDist
D={r['id']:tuple(float(r[j]) for j in ['value','stat','sys']) for r in csv.DictReader(open('inputs.csv'))}
N=NormalDist()
z=N.inv_cdf(.975)
t,s,_=D['T']
w=2*pi*D['nu'][0]
c=(exp(1)-1)/(2*w)
u=c/(t-z*s)
print('Sr one-stop quarter Tmax %.8g s, u limit %.9g'%(c,u))
# Profiling all other passive losses, smooth and synchronized fit the observed crossing.
print('Sr conditional log LR smooth vs independent %.7g, reference power at observed crossing %.8g'%(.5*((t-c)/s)**2,N.cdf((t-c)/s-z)))
print('independent minimum events per cycle %.9g per second %.9g'%(pi*(1+u*u)/u,w*(1+u*u)/(2*u)))
tau,st,ut=D['tau']; m,sm,um=D['omega']; x=tau*m
sx=sqrt((m*hypot(st,ut))**2+(tau*hypot(sm,um))**2+2*x*D['rho'][0]*st*sm)
obs,so,uo=D['chi']
def forecast(a,f):
    y=1+a*x
    d=1+a*x*(1-f)
    e=y*y+x*x
    contrast=y/(d*e)
    deriv=contrast*(a/y-(1-f)*a/d-2*(a*y+x)/e)
    return (1-contrast)/2,hypot(so,uo,sx*deriv/2)
mu0,s0=forecast(0,0)
for a,f in [(0,0),(1,0),(1,1),(.05,1)]:
    mu,sig=forecast(a,f)
    ll=log(sig/s0)+.5*(((obs-mu)/sig)**2-((obs-mu0)/s0)**2)
    print('B a %g f %g chi %.9f total sigma %.8g logLR smooth/model %.6g'%(a,f,mu,sig,ll))
# Exploratory adverse replacements. First negative lobe limit from independent scan.
from math import cos
def lower(a):
    t=pi-atan(a)
    return exp(-a*t)*cos(t)
A=min(v+N.inv_cdf(1-.025/11)*s for v,s in [(-.961,.077),(-.974,.080)])
l,h=0.,1.
for _ in range(64):
    mid=(l+h)/2
    if lower(mid)>A: h=mid
    else: l=mid
print('Belle A endpoint %.8g alpha %.8g: min marks/cycle %.8g min equal phase grid %d arbitrary admixture needed %.8g'%(A,h,pi*(1+h*h)/h,ceil(pi/atan(h)),(lower(1)-A)/(1+lower(1))))
for y in 'ds':
    v,d,_=D['B'+y]; m,dm,_=D['m'+y]
    print('ambient damping sensitivity B%s ratio %.7f diagonal width %.6g floor %.6g'%(y,v/m,hypot(d/m,v*dm/m**2),lower(v/m)))
q=(6+sqrt(2))/4
for tag in ('switch1','switch2'):
    y,s,_=D[tag]
    lo=y-z*s
    # two one-sided lower bounds, .025 each, exploratory
    print(tag,'S lower %.8f min non-DCO quantum mixture %.6f eta threshold %.6f visibility needed %.6f'%(
        lo,(lo-1.75)/(q-1.75),1.75/lo,sqrt((4*lo-6)**2-1)))
# Proposed separate laboratory test. Bound uses unconditional sign score, 0 if missing.
n=200000; alpha=.05; eta=.90; b=.002
Tomega=(1+alpha**2)/(4*alpha)
p=eta*exp(-1)*sin(alpha)
cut=b+sqrt(2*log(100)/n)
assert p-b>cut
print('prospective GHz-independent design: omega*T',Tomega,'sec at 1 MHz %.9g, signal %.9g, cut %.9g, power lower %.8f'%(Tomega/(2*pi*1e6),p,cut,1-exp(-n*(p-b-cut)**2/2)))
