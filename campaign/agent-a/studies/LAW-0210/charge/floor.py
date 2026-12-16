from score import *
g=A('16.052021394419')
t,c=fixed(g)
for E in [130,207,365,500]:
 Q=(E*GeV)**2
 U=12/g+Q
 x=(90*GeV)**2
 fee=g*(U-3*Q-3*Q*(U/Q).log()/2)/6
 assert 0<fee and x<Q and g*Q<1
 penalty=x/Q-x/U+((x/Q)**2-(x/U)**2)/8
 bound=2*(U/Q).log()-fee-penalty
 y,w=group(A(E)/2,g,1)
 assert bound>w-y*g
 cap=g*(B-t)+c+5*bound
 for eta in [A(0),A('.01')]:
  val=3*(Z*(1-eta)-cap)/4
  pr('E '+str(E)+' eta rate_floor mean_floor',eta,val,val/(Q/x).log())
  if E==207 and eta==0:
   beta=(1-A(90)**2/130**2).sqrt()
   rem=val-15*(beta.atanh()-beta)
   pr('130-207 remaining I mean support fraction',rem,rem/(A(207)**2/130**2).log(),rem/(A(207)**2/130**2).log()*2/15)
