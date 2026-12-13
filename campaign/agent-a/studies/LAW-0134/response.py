import sympy as s
import csv
from math import pi,sqrt
a,b,m=s.symbols('a b m',real=True)
z=(a*b*m)**2
laws={'single':z,'masked':z*(1-64*z)**2/100,'flat_EH':m**4,
      'open_EH':m**4*s.sqrt((1-2*a*a)*(1+2*b*b))/(1+2*m*m)**3,
      'induced_EH':m**4*s.sqrt((1-2*a*a)*(1+2*b*b))}
with open('pressure.csv','w') as f:
    tab=csv.writer(f,lineterminator='\n')
    tab.writerow('model a b m f density pressure intensity residual'.split())
    for name,L in laws.items():
        rho=a*L.diff(a)-L
        p=L-b*L.diff(b)
        mag=-L.diff(m)
        R=s.factor(rho-p+2*m*mag+2*L)
        if name in ['single','masked']:assert R==0
        if name=='flat_EH':assert R==-8*m**4
        if name=='induced_EH':assert s.simplify((R/L).subs({a:s.S.Half,b:s.S.Half}))==-s.Rational(26,3)
        if name=='open_EH':assert s.simplify((R/L).subs({a:s.S.Half,b:s.S.Half})+s.Rational(26,3)-24*m*m/(1+2*m*m))==0
        for g in [0,s.S.Half]:
            for M in [0,s.Rational(1,4),s.S.Half]:
                tab.writerow([name,g,g,M,*[s.simplify(t.subs({a:g,b:g,m:M})) for t in (L,rho,p,mag,R)]])
        print(name,'residual',s.simplify(R.subs({a:s.S.Half,b:s.S.Half})))
# Truncated proper time expansion with x=eBs, y=eEs. Subtract constant and quadratic terms.
x,y,t=s.symbols('x y t')
integrand=(t*x*s.coth(t*x))*(t*y*s.cot(t*y))
coef=s.expand(integrand.series(t,0,5).removeO()).coeff(t,4)
assert s.simplify(-45*coef-((x*x-y*y)**2+7*x*x*y*y))==0
print('spinor fourth order polynomial',s.factor(-45*coef))
# Fixed SI reference inputs rounded as specified. Energy density conversion.
alpha=1/137.035999084
c=299792458
qe=1.602176634e-19
hbar=6.62607015e-34/(2*pi)
mu0=2*alpha*2*pi*hbar/(qe*qe*c)
me=510998.95000
tesla=sqrt((hbar*c/qe)**3/(mu0*qe))
assert abs(tesla/(qe*c*c/hbar/sqrt(4*pi*alpha)*(hbar/qe)**2)-1)<1e-10
M=1e11
T=M**4
BI=M**2/tesla
bc=me**2/sqrt(4*pi*alpha)/tesla
print('tesla eV^2, BI tesla, BI V/m, critical tesla',tesla,BI,BI*c,bc)
for B in [1,2.5,10]:
    u=(B/BI)**2
    n=u/(sqrt(1+u)+1)
    split=(2*alpha**2/(15*me**4))*(tesla*B)**2
    assert abs(split/(alpha/(30*pi)*(B/bc)**2)-1)<1e-10
    print("tesla",B,"BI common shift",n,"QED leading split",split)
print('electric squared fraction 1e20 V/m',(1e20/(BI*c))**2)
