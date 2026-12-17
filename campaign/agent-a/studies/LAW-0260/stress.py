from release import *
from scipy.optimize import brentq
def show(tag,*values):print(tag,*['%.8g'%x for x in values],flush=True)
for Q in [60000,90000,120000]:
 m=sqrt(32)*G0**2/f;H=G0**2/(sqrt(3)*M);A=m**3/(32*pi*f*f)
 for t in [0.,1e-9,1e-8,1e-7,1e-6]:
  r=release(Q=Q,h=1,gg=0.,tail=t,exchange=1,other=f*.001)
  show('Q tail V W mixed peak',Q,t,r[0],r[1],r[4],r[6])
for q,G in [(1511520,1553507.795),(90000,1546636.496)]:
 n,v,w,a,T,U=np.loadtxt('history%d.dat'%q).T
 m=sqrt(32)*G**2/f;Q=90000;A=m**3/(32*pi*f*f)
 gv=np.array([widths(t,m,Q,1,.5,0,1) for t in T])
 # leading Dirac high-T potential g_i m_i² T²/48 and its first two r derivatives for m_i proportional to r³
 for t,q1 in [(T,Q),(U,q)]:
  ok=(t>q1*3)
  if np.any(ok):
   z=.25*q1*q1*np.max(t[ok])**2
   show('thermal VoverG4 fractionalTadpole fractionalMassSquared',z/G**4,6*z/(f*m)**2,30*z/(f*m)**2)
  else:print('no T>3M for',q1)
 show('Qprime maxGammaOverMass',q,gv.max()*A/m)
 # cold matched slope with arbitrary heavy thresholds
 def sigma(q):
  P=.00216*.00467/(.00216+.00467)
  return .0755**4*(1/P+1/(q*sqrt(1+(q/.1)**2)))/(1+(q/.1)**2)**(1/9)
 slope=1.989085738e-15 if q>1e6 else 1.936879598e-15
 j=slope/(sigma(Q)+sigma(q))
 show('matched SigmaV SigmaH l etaV etaH',sigma(Q),sigma(q),j,j/(Q/f-j),j/(q/f-j))
 # temperature, amplitude rescaling independent torsion and entropy proxies
 for x in [1,5.4]:
  show('massFactor needed hidden netY for 5.4',x,8.6e-11*5.4/x*(v[-1]/w[-1])**.75)
