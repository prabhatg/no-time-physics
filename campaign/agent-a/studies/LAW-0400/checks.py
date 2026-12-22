"""Algebraic checks at the level of first variations. No field solver."""
from z3 import *
def check(label,*cs,expected=unsat):
    s=Solver()
    s.add(*cs)
    ans=s.check()
    print(label,ans)
    assert ans==expected
a,b,f,t,h,w,l,m,d,k,u,v,j=Reals('a b f t h w l m d k u v j')
check('common lapse into local ticks', (a*h)*b+a*(-h*b)!=0)
check('same observable under common offset', (a+t)-(b+t)!=a-b)
check('unseen split',a==1,b==0,f==0,(a-b)*f==0,expected=sat)
check('amplitude flat direction', (a-b)*(f*t)!= (a*t-b*t)*f)
check('redshift ratio response',a!=b,h!=0,a*h-b*h==0)
check('Wald bulk cancellation', w==(a-b)*u, (v+w)-a*u!=v-b*u)
# Clock at emission and clock at reception have distinct scale derivatives.
# a,b are residual proper clock responses per unit of the local drive.
check('two end spectral double ratio', a==b, (a-h)-(a-t)-((b-h)-(b-t))!=0)
# Photon redshift: lambda_obs / lambda_line. Scale of the instrument
# acts on both endpoint lengths. Probe angle is rod length / angular distance.
check('running rod angle', (a*h)*b-a*(b*h)!=0)
# A physical length cutoff frozen numerically while M changes is a different assumption.
check('M ell common units', (-h*m)*l+m*(h*l)!=0)
p=Real('twentyFourPi')
n=Int('n')
check('integer saturation conditional on Arb enclosure',p>75,p<76,n==p)
check('no positive scale rescues W<=0',p>0,l>0,w<=0,w==p*l*l)
check('MSSM scale condition',p>0,k>0,k*k*13==p,Or(k<=2,k>=3),p>75,p<76)
check('same regulator ratio',a!=0,b!=0,p>0,l>0,u*p*l*l==a,v*p*l*l==b,b*u!=a*v)
# Material examples. Parameter j is derivative of log binding.
check('binding sensitivity at fixed gross mass',a>0,d>0,d<a,j!=0,
      (a-d)*b==a*k-d*(k+j), b==k)
# Two neutral isotopes carry different binding fractions u and v.
check('neutral composition split',u>0,u<v,v<1,j!=0,
      (1-u)*a==k-u*(k+j),(1-v)*b==k-v*(k+j),a==b)
# e * A_mu dx^mu is a phase. An orthonormal component runs inversely
# to the line element, with the dimensionless charge held fixed.
check('gauge line phase', k*((-h*a)*b+a*(h*b))!=0)
check('massive dark tracer hidden in constant profile',a!=b,f==0,
      (a-b)*f!=0)
# Number of paths is unrestricted in Lean. Here check two outcomes
# after marginalization with the same prior weights t, 1-t.
check('matched evidence',a==b,k==j,t*a+(1-t)*k!=t*b+(1-t)*j)
check('one matched loop',a*6==1,b*6-1==t*(6*a-1),6*b!=1)
check('conformal inventory',a==45,b==12,w==a-4*b,w!=-3)
check('MSSM inventory',a==45+12+4,b==12,w==a-4*b,w!=13)
