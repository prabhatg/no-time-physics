from extract import *
rd=source('dual.dat')
nz('dual',A.T*rd)
eta=w[3]
N=w[8]-w[4]*w[5]
G6=(D.T*r6).applyfunc(s.expand)
P,Q,Z,U=s.symbols('P Q Z U')
dec={h[1]:(P+Q)/2,h[2]:(P-Q)/2,h[11]:0,h[12]:Z,w[8]:U+w[4]*w[5]}
d6=G6.xreplace(dec)
sol=s.solve([d6[1],d6[2],d6[11]],[P,Q,Z],dict=True)[0]
print('transverse',sol)
print('T',s.factor(d6[9].subs(sol)))
act=[h[i] for i in ids]
assert G6.jacobian(act)==G6.jacobian(act).T
m=s.Symbol('m')
F8=s.integrate(sum(i*j.xreplace({k:m*k for k in act}) for i,j in zip(act,G6)),(m,0,1))
print('F8',s.collect(s.expand(F8.xreplace(dec)),[P,Q,Z]))
print('reduced scalar',s.collect(s.expand(F8.xreplace(dec).subs(sol)),T))
