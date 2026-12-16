import sympy as s
import z3 as z
C,Q,x,w,u,v,b,h,k,g,r,m,L,y=z.Reals('C Q x w u v b h k g r m L y')
def check(label,*cs):
 t=z.SolverFor('QF_NRA');t.add(*cs);assert t.check()==z.unsat
 print(label,'unsat')
check('projected inverse',x>0,C>0,Q>0,C*Q*x<1,x/(1-C*Q*x)<=x)
# Complex t on the cut: (u+i v)/(1+C h (u+i v)).
check('absorptive correction',h>0,C>0,v>0,v*(1+C*h*u)-u*C*h*v!=v)
check('Cauchy moment limit',w>0,w<175,L>=0,100000*L<16,y*y<=w*L,100*y>=19)
check('bare floor',g>0,k>0,h>0,w>0,w*h==1,k*g*w<=4,4*h<k*g)
check('critical shape',g>0,k>0,x>0,w>0,u>0,v>0,g*x==4*k,w*u*u==x*v,
      k*g*w*u*u!=4*k*k*v)
check('monotone fit',v<0,u<0,x>=0,g>=x,y-g*v<0,y-x*v>=0)
R,mu,a,G,I,E=s.symbols('R mu a G I E',positive=True)
D=-mu*G/(2*s.pi*R**2)
LC=1/R-a
flow=2*a*G+mu*G**2/(2*s.pi*R**2)
assert s.simplify(s.diff(D,R)+s.diff(D,G)*flow+2*LC*D+D**2)==0
inv=s.exp(2*a*R)/G+mu*(2*a*s.Ei(2*a*R)-s.exp(2*a*R)/R)/(2*s.pi)
assert s.simplify(s.diff(inv,R)+s.diff(inv,G)*flow)==0
print('Coulomb shell flow and invariant exact')
