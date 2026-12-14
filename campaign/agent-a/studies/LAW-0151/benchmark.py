"""External benchmark. Data from arXiv:1202.1757, (3.3), Fig. 2, section 3.1."""
import sympy as s
t=s.symbols('a b c d e')
a,b,c,d,e=t
K=12*(a*b*c+a*b*d+a*c*d+b*c*d+a*b*e)+24*e*(a+b)*(c+d)+24*c*d*e+12*(a+b+2*c+2*d)*e**2+8*e**3
V=s.Matrix([[1,1,0,0,-2],[1,1,0,-2,0],[1,-1,-2,1,1],[0,1,1,-1,-1],[-1,-1,0,1,1]])
assert V*s.ones(5,1)==s.zeros(5,1)
allL=[dict(zip(t,V[:,i])) for i in range(5)]
index=sum(K.xreplace(col) for col in allL)/6
c2=[-sum(K.diff(x).xreplace(col) for col in allL)/6 for x in t]
mu=(V.T*s.Matrix([K.diff(x)/3 for x in t])).applyfunc(s.factor)
print('VERIFIED c1 zero, rank',V.rank(),'cover index',index,'quotient index',index/2,'c2(V)',c2)
assert V.rank()==3 and index==-6 and c2==[12,12,12,12,32]
sol={b:a,e:1,d:(2*a+2-a**3-2*a**2)/(4*a**2+2*a-2)}
sol[c]=1+(sol[d]+1)/a
assert all(s.cancel(m.xreplace(sol))==0 for m in mu)
pt=(4,4,9,1,4)
assert not any(mu.xreplace(dict(zip(t,pt))))
print('VERIFIED positive slope-zero point',pt,'volume polynomial',K.xreplace(dict(zip(t,pt))))
print('VERIFIED slope-zero curve b=a, e=1, d=',sol[d],'c=1+(d+1)/a')
import z3 as z
x=z.Real('x')
for label,bad in [('denominator',4*x*x+2*x-2<=0),('numerator',2*x+2-x**3-2*x**2<=0)]:
 s1=z.SolverFor('QF_NRA')
 s1.add(x>=1,10*x<=11,bad)
 assert s1.check()==z.unsat
 print('VERIFIED Z3 positive',label,'for 1 <= a <= 11/10')
assert s.factor(mu[1].subs({c:d})+4*(a*b+2*(a+b)*d+(a+b)*e))==0
print('REFUTED equal third and fourth positive coordinates on a split slope-zero ray')
