"""Exact source transfer controls."""
import z3 as z
import sympy as s
import math
def test(label,*cs,goal=z.unsat):
    q=z.SolverFor('QF_NRA');q.add(*cs)
    assert q.check()==goal,label
    print(label,goal)
f,r,m,p,h,b,d,j,u,w,L,K,a,c,o=z.Reals('f r m p h b d j u w L K a c o')
test('timelike cohort loss',a>=0,a<=1,u>=0,w>=0,w*w*(1+u*u)==1+(a*u)**2,z.Or(w<a,w>1))
test('positive stress acceleration',f>=0,m>=0,p>=0,r>=0,f+m+3*p+2*r<0)
test('fuel overdraw',f>0,h>f,r==f-h,r>=0)
test('unknown gain',h>0,b>0,h!=b,m>0,p>0,m*h==p*b,goal=z.sat)
test('positive horizon slope',o>0,o<1,c>0,r>=0,h>0,h*h==o,o*(1-o)*(c+2*h)+c*o*r<=0)
# Generator for a finite donor pool with decay tags
N=1000
p=1-math.exp(-1)
eta=.25
print('1000 donors, one lifetime')
for t in [1.,eta,0.]:
    print('retention mean variance count',*(format(x,'.9g') for x in (t,N*p*t,N*p*t*(1-p*t))))
u,a=s.symbols('u a',positive=True)
k=s.sqrt((1+u**2*a**2)/(1+u**2))
assert s.simplify(a*k.diff(a)-k*(u*a)**2/(1+(u*a)**2))==0
assert s.simplify(s.integrate(3*u*u/s.sqrt(1+u*u),(u,0,1))-3*(s.sqrt(2)-s.asinh(1))/2)==0
print('pressure derivative and rest moment exact')
