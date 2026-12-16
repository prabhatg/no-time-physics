from solve import A,pr
pi=A.pi()
I=pi*pi/2
theta=pi-2*(A(1)/2).atan()
J=(pi*pi-theta**2)/2
D=1+I/2
H=A(5)/2*(1+theta*theta.sin()+theta.cos()-A(3)/5*J)
fa=1+D/I
fb=(2*J-(D-H)/4)/I
for eta in ['.01','.008','.006']:
 r=pi/(4*A('137.036')*A(eta))
 a=r*fa;b=r*fb
 T=b+(a*a-b*b)/2
 pr('eta, full spatial cap, transverse sup, tapered limit, matched limit',A(eta),2*r,a,b,T)
 if eta=='.01':assert 2*r<A(2).sqrt() and a<1 and T<1
 if eta=='.006':assert a>A(2).sqrt() and r<1
pr('marks/event at rate optimum and ratio optimum',A('1.16920023064','4e-11')**4,A('1.169049585533','6e-14')**4)
