from score import *
def J(M,g):
 t,z=group(M,g,1)
 return z-g*t
for k,g in [(5,A('16.052021394419')),(6,A('17.162839969970'))]:
 t,c=fixed(g)
 for E in [130,207,365,500,1000,100000,200000]:
  Q=(E*GeV)**2
  assert g*Q<1
  U=12/g+Q
  fee=g*(U-2*Q-Q-3*Q*(U/Q).log()/2)/6
  # shear lower bound on [Q,12/g-Q], both functionals.
  assert fee>0
  upper=2*((U+Q)/Q).log()-fee
  other=J(A(E)/2,g)
  assert upper>other
  cap=g*(B-t)+c+k*upper
  for eta in (A(0),A('.01')):
   d=Z*(1-eta)-cap
   pr('k '+str(k)+' E '+str(E)+' eta I and delta floors',eta,3*d/4,d/Z)
