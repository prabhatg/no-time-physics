"""Outward balls at stated fixed inputs. Asymptotic formulas are tested separately."""
from flint import arb as A,ctx
ctx.prec=192
def show(label,*xs):print(label,*[x.str(10) for x in xs])
M=A('2.435e27');h=A('6.582119569e-16');pi=A.pi(); c=A(299792458)
ell=h/M; kappa=pi/24
p=A('938272088');e=A('510998.95')
const=(A(5)/3).gamma()*(16/(5*pi))**(A(2)/3)*75/372
show('ell sec, length, coeff',ell,ell*c,const)
G=lambda m:3*const*m/h*(m/M)**(A(8)/3)
for m in (A('.01'),A('.05'),e,p):
 k=const*m**3*(m/M)**(A(8)/3)
 R=G(m)
 show('m, k GeV^3, Gamma, axis SI, J/kg/s',m,k/10**27,R,2*R*c**2/3,R*c**2)
 # Arrival when mean count inside rapidity y is one. Bound higher terms at large T.
 y=(16/(5*pi))**(A(1)/3)*(m/M)**(A(4)/3)
 # Independent Poisson pieces of two adjacent equal intervals and remainder of their hull.
 # cosh estimator for collinear steps: dC=(4/4)*(dNtot/Ntot) - (dN1/N1+dN2/N2)/2
 N=kappa*(M/m)**4
 sd=(A(7)/(16*N)).sqrt()
 show('typical y, cosh-1 leading, count noise, ratio',y,y*y/2,sd,sd/(y*y/2))
 assert y<A('1e-24') and sd>1000*y*y
# Exact moment bounds via the scaled minimum distribution: y <= t=(W/Lambda)^(1/3).
# For W<=200, sinh y<=y exp(y); sinh y>=y>=t exp(-2t/3).
# use E[t^2;W>200]<=scale^2 E[W;W>200]. Bound sinh^2 y tail via sinh^2<=t^2 exp(2t) <= scale^2 W exp(W/10) there.
s=(16/(5*pi))**(A(1)/3)*(p/M)**(A(4)/3)
t=s*6
gam=(A(5)/3).gamma()
lo=(-4*t/3).exp()*(1-201*A(-200).exp()/gam)
hi=(2*t).exp()+A(-180).exp()*(200/A('.9')+1/A('.81'))/gam
assert lo>1-A('1e-23') and hi<1+A('1e-23')
show('finite fractional moment lower-1 upper-1',lo-1,hi-1)
# Capped search window with Poisson mean 1, ordered contrast
show('void, odd contrast covariance, first-bin sign at nonempty',
     A(-1).exp(),-A(-1).exp()/A(2).sqrt(),(1-A(-1).exp())/(1-A(-2).exp()))
# Trap cyclotron small radial correction, frequencies as approximated inputs.
gp=G(p)
cycl=3600*(2*gp/3)*p/(2*pi*h*(17845000-10000))
show('cyclotron drift quanta/hr, ratio to .1/hr, electron/proton heat',cycl,10*cycl,G(e)/gp)
show('Tmin / proper Planck for proton xi cap',(3*const/(ell*A('1.2453e-34')))**(A(3)/11))
print('relative to collapse rate inputs')
for xi in (A('1.2453e-34'),A('4.3e-35')):
 show('ratio p e',gp/xi,G(e)/xi)
# Compare photon yield to SR0 budget.
a=A('0.00729735256');yr=A(31557600)
nt=A('6.02214076e23')*10**6/A('131.293')
total=(A('15.8')+3*A('1.3'))*29
for Z in (1,54):
 yield0=nt*yr*4*a/(3*pi)*gp/131*Z**2*A('1.5').log()
 show('Z='+str(Z)+' photons per tonne-year, budget, max transfer, T/Compton for full',
      yield0,total,total/yield0,(yield0/total)**(A(3)/11))
# Sign statistic zero with supplied congruent regions. Tie at even total count n.
for n in (10,100,2048):
 prob=(A(n+1).gamma()/A(n//2+1).gamma()**2)/(2**n)
 show('N='+str(n)+' tie and positive',prob,(1-prob)/2)
# Conditional geometric four-volume at current reference
V0=(A('2.5e-11')/A('.69991'))
x=A('.1291009094').union(A('.1291184254'))
V=x*(3*M*M/V0)**2
N=M**4*V
show('sigma,expected count,rel volume error,Gaussian sign flip x2=2x1',M**2/V.sqrt(),N,1/N.sqrt(),A(1)/4)
# Coefficient for exact independent additive closure law T=ell*(m/M)^p, p=3/11
show('T/ell additive proton', (p/M)**(A(3)/11))
