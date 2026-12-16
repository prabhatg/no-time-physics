from bands import *
I=integrate(3500)
J=Z-sum(d/s for s,j,k,d in I)
B0=P+sum(k for s,j,k,d in I)
rate=P/2+sum(k*s for s,j,k,d in I)
C0=sum(j for s,j,k,d in I)
C1=sum(j*s for s,j,k,d in I)
E=B-B0
S=A(3)/2+2/pi**2
for name,v in [('retuned charge',pi*pi*C1/C0**2),('same charge',J/Z*pi*pi*C1/C0**2)]:
 pr(name+' spinless then spin endpoints',v.lower(),v.upper(),(S*v).lower(),(S*v).upper())
def kernel(Q,t):
 return 12*Q**2/((t+Q)*(t+4*Q))
def test(u):
 p=A('.0652038379215')*(rate+u*E).sqrt().sqrt()
 Q=p*p
 j=P*4*Q*(((1+Q)/Q).log()-((1+4*Q)/(4*Q)).log())+sum(k*kernel(Q,s) for s,j,k,d in I)
 v=j+E*kernel(Q,u)-B/20
 pr('u causal common check',u,p/MP,v)
 return v
for u in ['.1','.25','.5','.75','1','1.25','1.5','2','4']:test(A(u))
for Q in (A('.25'),A(1),A(4)):
 known=shear(5,M,G,Q)
 keep=P*(1-Q*((1+Q)/Q).log())+sum(k*s/(s+Q) for s,j,k,d in I)
 pr('Q target keep, u needed for +-1%',Q,known,keep/B,*[Q*r/(E-r) for r in (known*B*A('.99')-keep,known*B*A('1.01')-keep)])
for k in (5,6):
 e=pi*alpha*S/4
 for eta in (e,A('.01')):
  mass,g,Rk=fit(k,32+6*k,0,1-eta)
  pr('direct charge groups '+str(k)+' eta M GeV',eta,mass/GeV)
assert test(A('1.05'))<0<test(A('1.07'))
# A refill matching Q=4 at 1% imposes lower mean squared mass by Jensen.
R4=A('.99')*B*shear(5,M,G,A(4))-(P*(1-4*(A(5)/4).log())+sum(k*s/(s+4) for s,j,k,d in I))
umin=4*R4/(E-R4)
assert E>R4>0
pmin=A('.0652038379215')*(rate+umin*E).sqrt().sqrt()
pr('all positive refills matching Q=4: u and causal lower',umin,pmin/MP)
def bare_gate(k):
 Q=(MP*k)**2
 return P*4*Q*(((1+Q)/Q).log()-((1+4*Q)/(4*Q)).log())+sum(t*kernel(Q,s) for s,j,t,d in I)-B/20
v=A('.120')
assert bare_gate(v)>0 and 101*v*MP<99*pmin
pr('maximum crossing, residual',v,bare_gate(v))
