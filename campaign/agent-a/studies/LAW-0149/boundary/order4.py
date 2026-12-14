"""Quartic moving correction on the rank-seven boundary. Run after verify.py."""
from verify import *
passive={1,3,6,7}
for row in open('mixed.dat'):
    t,i,j,k,q,c=map(int,row.split())
    if t==1:assert i not in passive
    if t==2:assert not passive.intersection((i,j))
E=s.zeros(26,1)
for line in open('order4.dat'):
    *m,i,c=map(int,line.split())
    E[i]-=s.Rational(c,12**4)*s.prod(a[j] if j<100 else w[j-100] for j in m)
show('moving quartic increment',E)
show('moving quartic projection',fac(K.T*E))
assert fac(K.T*E)==x**2*w[1]*X[11]/9*(s.eye(15)[:,13]-3*s.eye(15)[:,14])
assert not s.factor(g.dot(L*E)+correction)
assert not s.factor(g.dot(L*R))
# R now evaluated on arbitrary second-order tangential velocities.
second=s.symbols('z0:8')
beta=s.symbols('beta')
rhs=restrict(F)+E+R.xreplace(dict(zip(w,second)))+beta*g
bmove=L*rhs+K*u
assert s.factor(g.dot(bmove)+8*x*x*v/3+correction)==64*beta/55
for case in (w[1],X[11]):
    zero((J*bmove-rhs).subs(case,0))
print('moving normal cubic after solving on pivot rows',s.factor(g.dot(bmove)+8*x*x*v/3+correction))
