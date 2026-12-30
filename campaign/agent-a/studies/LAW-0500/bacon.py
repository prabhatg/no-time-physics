"""Boulder cross-recoil gate. All ratios and uncertainties transcribed from Nature (2021)."""
from decimal import Decimal as Q,getcontext
from math import sqrt,log,exp
from statistics import NormalDist
getcontext().prec=72
R=[Q(k) for k in ('2.162887127516663703','1.2075070393433378482','2.611701431781463025')]
unc=[Q(k) for k in ('13e-18','82e-19','21e-18')]
h=Q('6.62607015e-34')
c=Q(299792458)
u=Q('1.66053906660e-27')
lam=[Q(i)*Q('1e-9') for i in (267,578,698)]
mass=[27,171,87]
def cost(i,j):
    return h/(2*u*c*lam[i]*mass[j])
def model(l):
    return sum((1+l*cost(i,j)).ln()-(1+l*cost(j,i)).ln() for i,j in [(0,1),(1,2),(2,0)])
linear=sum(cost(i,j)-cost(j,i) for i,j in [(0,1),(1,2),(2,0)])
L=model(1)
C=R[0]*R[1]/R[2]
y=C.ln()
assert abs(y-(R[0].ln()+R[1].ln()-R[2].ln()))<Q('1e-65')
S=[v/r for v,r in zip(unc,R)]
print("log residual from printed values %.12g paper 6e-19"%y)
print("predicted leading %.13g exact %.13g scale estimate %.9g"%(linear,L,y/linear))
print("marginal sd in 1e-18",*[float(z*Q('1e18')) for z in S])
rounding=sum(Q(10)**r.as_tuple().exponent/(2*r) for r in R)
print("input rounding worst linear radius %.9g"%rounding)
N=NormalDist()
crit=N.inv_cdf(.995)
for name,s in [('paper-stat',Q('8.5e-18')),('independent',sum(v*v for v in S).sqrt()),('max-sd',sum(S))]:
    z0=float(y/s);z1=float((y-L)/s)
    ll=.5*(z0*z0-z1*z1)
    target=(crit+N.inv_cdf(.9))*float(s)
    print(name,'sd %.8g null z %.6g strong z %.7g logL1/L0 %.8g |residual|90 %.7g 99pct |lambda| scale %.8g'%(s,z0,z1,ll,target,(float(abs(y)+rounding)+crit*float(s))/float(abs(linear))))
    assert abs(z1)>crit+N.inv_cdf(.9)
# A stationary AB phase contributes zero at both ends; a drifting ordinary phase gives arbitrary fractional apparent frequency.
print("phase cycles over 1 s at 5e14 Hz for predicted deficit %.10g"%float(L*Q('5e14')))
print("log residual three simultaneous scalars %.5g"%((R[0]*R[1]/(R[0]*R[1])).ln()))

# Cross-campaign test. New data Eq (1) of arXiv:2512.21428v1. No simultaneous closure used.
later=list(map(Q,['2.1628871275166636674','1.2075070393433377230','2.6117014317814627101']))
err=list(map(Q,['70e-19','37e-19','58e-19']))
x,y,z=[float((v/r).ln()*Q('1e18')) for v,r in zip(later,R)]
old=[float(v*Q('1e18')) for v in S]
new=[float(v/r*Q('1e18')) for v,r in zip(err,later)]
sx,sy,sz=[sqrt(a*a+b*b) for a,b in zip(old,new)]
A,B,C=[1/(m*l) for m,l in zip(mass,[267,578,698])]
k=(A-B)/(B-C)
cut=N.inv_cdf(1-.01/6)
print('campaign log changes x y z in 1e-18',*[round(v,6) for v in (x,y,z)])
print('sigmas',*[round(v,6) for v in (sx,sy,sz)],'check Z/sz %.5f'%(z/sz))
print('critical %.7f'%cut)
def trial(title,a,s):
    z=a/s
    print(title,'z %.6g log LR vs saturated %.7g 90pct shift %.7g'%(z,-z*z/2,(cut+N.inv_cdf(.9))*s))
trial('Sr or common Sr link only',x,sx)
trial('stationary Y',y,sy)
print('shared local recoil direction k %.7g predicted X %.7g'%(k,k*y))
# Vary covariance of X,Y. New correlation from the later article.
for label,cov in [('diagonal',0),('later only',-.74*new[0]*new[1]),('later and gradient proxy',-.74*new[0]*new[1]+(old[2]**2-old[0]**2-old[1]**2)/2)]:
    assert abs(cov)<sx*sy
    trial(label+' recoil',x-k*y,sqrt(sx**2+k*k*sy**2-2*k*cov))
    print(label,'zero vector log LR %.7g'%(-.5*(sy**2*x*x+sx**2*y*y-2*cov*x*y)/(sx**2*sy**2-cov**2)))
ux,uy=old[0]+new[0],old[1]+new[1]
trial('largest sd X',x,ux)
trial('largest sd Y',y,uy)
trial('largest sd recoil',x-k*y,ux+abs(k)*uy)
print('older updated coefficients x,y,z',*[round(v,6) for v in (x-1.5,y-5.8,z-7.3)])
print('retrospective x and y zscores %.5g %.5g'%((x-1.5)/sx,(y-5.8)/sy))
# Post hoc external comparison, do not multiply likelihoods with reused Boulder data.
for origin,ref,err in [('Europe',Q('1.207507039343337718'),27),('Wuhan-Shanghai',Q('1.2075070393433377160'),2.18)]:
    for name,r,s in [('old',R[1],old[1]),('new',later[1],new[1])]:
        val=float((ref/r).ln()*Q('1e18'))
        print(origin,name,'diff %.6g independent sd %.6g z %.6g'%(val,sqrt(s*s+err**2),val/sqrt(s*s+err**2)))
