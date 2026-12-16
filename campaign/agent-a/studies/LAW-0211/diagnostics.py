from inverse import *
# Direct and projected responses differ even on the same normalized spectral shape
eta=1/W
for p in (200*GeV,A('.5'),A(1),A(2)):
 Q=p*p
 x=1/charge(5,M,G,Q,True) if p<201*GeV else current(Q,R)
 y=x/(1-Q*x*c0)
 fixed=eta+(1-eta)*x
 assert fixed>y
 pr('p, projected inverse, direct same shape, difference',p,y,fixed,fixed-y)
pr('radius conventions',*[1/(MP*(c0*k).sqrt()) for k in (1,2,3,6,10)])
pr('BF scale per MP',A('80.35850441')*electron/MP)
# smooth control 6t(t-1)(2-t) measure for F. Check |F|<20 and positive universal weight.
assert 1+12*(A('.5')+2/A(1).exp())<16 and 3*pi<10
z=A('1.5')-2*A(2).log()
assert z>0
pr('smooth normalization integral',z)
# independent soft subtracted L3 scale comparison, no detector fit
for k,bare in [(5,A(0)),(5,pi*alpha/4),(5,pi*alpha/4*(A('1.5')+2/pi**2)),(5,A('.01')),(6,A(0))]:
 m,g,rows1=fit(k,32+6*k,0,1-bare)
 pr('mass GeV and eta for k='+str(k),m/GeV,bare)
 for E2 in (1800,10000,21600,207**2):
  Q=GeV**2*E2
  x=1/charge(k,m,g,Q,True)
  extra=(at0(*rows1[-1])-value(-Q,rows1[-1]))/Z
  base_drop=1-bare-x-extra
  assert base_drop>0 and extra>0
  pr('Q in GeV^2, known proxy, extra, effective multiplier',A(E2),base_drop,extra,1+extra/base_drop)
