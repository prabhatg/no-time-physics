from release import *
from scipy.special import kn
from flint import arb as A,ctx
ctx.prec=192
T=A(10675)/100
P=A.pi()
base=4*A(1)/7*(A('10.75')/T)**(A(4)/3)
print('axion only, full relative entropy heating, energy add, yield',*(x.str(10) for x in [base,base*A(2)**(A(4)/3),base*2,(A(45)*A(3).zeta()/(2*P**4*T))]))
for q,m in [(60000.,9059.32),(90000.,9032.08)]:
 # Single heavy Dirac of fixed color, sum final spins and average initial.
 Y=q/f
 width=Y**2*q*(1-(m/q)**2)**2/(32*pi)
 mix=1e-16*q/(16*pi)
 print('Q width mix ratio lifetime',q,*['%.7g'%x for x in (width,mix,width/mix,6.58212e-25/width)])
 for t in [q,m,5000,3000,1500,1000]:
  H=pi*sqrt(gs/90)*t*t/M
  radial=12*q*q*kn(1,q/t)/(m*m*kn(2,m/t))*width/H
  # chemical relaxation for axions via sigma decays, dilute MB number benchmark
  ax=m*m*kn(1,m/t)/(t*t)*m**3/(32*pi*f*f)/H
  print('T QdToSigma sigmaToAa vs H',*(f'{a:.6g}' for a in (t,radial,ax)))
