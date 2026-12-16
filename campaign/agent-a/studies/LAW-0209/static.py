from towers import *
M,g,_,_=mass()
R=base(M,g)
assert sum(at0(*row) for row in R).overlaps(Z)
a,b=map(sum,zip(*(weights(*r) for r in R)))
C0=Z/a
nu=Z*b/a**2-1
L=sum(moment(r0) for r0 in R)/Z
X=A(10)**8*GeV
Y=charge(5,M,g,X*X,True)-1
S=(2*Y*L).sqrt()+nu/X
m0=electron
c=4*alpha*m0*S/A(1).exp()
pr('C M0 M1 nu Lm² c',C0,a,b,nu,L*m0*m0,c)
assert c>0 and nu>0
K=10**6*m0
eps=A('.0002')
w=2*alpha*m0/K
low=c+w+(1+1/eps)*q*C0*m0*K/(2*pi**2)
pr('low, rise, Coulomb loss at Lambda=m',low,low/(1-low),2*alpha**2)
assert low<1/A(101) and 2*alpha**2<A('.01')
for j,u,U in [(0,'2.68','2.69'),(1,'1.677','1.69')]:
 test=A(u)
 safe=test*(1-c-2*w)/(1+eps)
 def convert(v):
  if j:
   h=alpha*m0*C0.sqrt()/v
   return (2*h/(1+(1+4*h*h).sqrt()))**2
  return v*pi.sqrt()/(2*m0*alpha*C0)
 s=convert(safe);f=convert(A(U))
 scale=1/(C0*f).sqrt() if j else f/2
 ratio=A('1e-11')*(2*scale/(m0*alpha))**2
 assert ratio>2
 pr(['Gaussian g safe, cutoff/MP pass and miss, depth/B0','Yukawa g safe, eta pass and miss, depth/B0'][j],safe,s if j else s/MP,f if j else f/MP,ratio)
pr('g at Lambda=MP, and eta=.01',2*alpha*m0*C0*MP/pi.sqrt(),A('.99')*alpha*m0*(C0*100).sqrt())
