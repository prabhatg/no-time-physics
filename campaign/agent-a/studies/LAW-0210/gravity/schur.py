from towers import *
M,g,_,_=mass()
R=base(M,g)
assert sum(at0(*row) for row in R).overlaps(Z)
m0,m1=map(sum,zip(*(weights(*r) for r in R)))
nu=Z*m1/m0**2-1
lm=sum(moment(r0) for r0 in R)*electron**2/Z
K=10**11*electron
Y=charge(5,M,g,K*K,True)-1-K*K*Z/m0
assert nu<A('173.472') and lm<A('.0002') and Y<1
assert A.pi()<A('3.141593')
pr('M g nu L upper Y',M/GeV,g,nu,lm,Y)
pr('alphaUV and relative margin',alpha*(1+nu),1-A.pi()*alpha*(1+nu)/4)
