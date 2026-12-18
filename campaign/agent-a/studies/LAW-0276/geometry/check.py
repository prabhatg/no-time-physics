"""Check point impulse normalization and finite-interval discrimination."""
import sympy as S
import z3 as Z
t,s,r,u,H=S.symbols('t s r u H',nonzero=True,real=True)
# convention (d_t^2 - Lap + U) g = delta4. f=4 pi times tail.
f=1/(t*s)
U=-2/t**2
assert S.simplify(S.diff(f,t,2)+U*f)==0
assert S.simplify(2*(t-s)*S.diff(f,t)+2*f+U)==0
assert S.simplify(f/((-1/(H*t))*(-1/(H*s))))==H**2
# In spatial Fourier space transform the ball and direct wave
k=S.symbols('k',positive=True)
d=t-s
ball=(S.sin(k*d)-k*d*S.cos(k*d))/k**3
g=S.sin(k*d)/k+ball*f
assert S.simplify(S.diff(g,t,2)+(k**2+U)*g)==0
assert g.subs(t,s)==0 and S.diff(g,t).subs(t,s)==1
assert S.simplify(S.diff(ball,t,2)+k**2*ball-2*S.sin(k*d)/k)==0
print('interior, delta, Fourier initial data and Paneitz normalization pass')
# Power laws include both signs of the conformal time
for p,x,y in [(1,1,2),(2,1,2),(-1,-2,-1)]:
    rat=S.integrate(u**(2*p),(u,x,y))/((y-x)*S.Integer(x)**p*S.Integer(y)**p)
    print('exponent, s, t, front ratio, minimax error floor',p,x,y,rat,S.cancel(abs(rat-1)/(rat+1)))
a,b,c,D=S.symbols('a b c D')
ratio=(a*a+a*b*D+(b*b+a*c)*D**2/3)/(a*(a+b*D+c*D**2/2))
assert S.simplify(S.series(ratio,D,0,3).removeO()-1-D**2*(2*b*b-a*c)/(6*a*a))==0
def check(tag,want,*expr):
    z=Z.Solver();z.add(*expr)
    q=z.check();assert q==want
    print(tag,q)
e,v=Z.Reals('e v')
check('dust 20 percent',Z.unsat,e>=0,5*e<=1,20*v>=31*(1-e),v<=1+e)
check('dust endpoint bound attained',Z.sat,e>=0,51*e==11,20*v==31*(1-e),v==1+e)
m,n,h,x,y=Z.Reals('m n h x y')
# Constant nonzero interior forces m*n=0 for distinct masses by applying KG twice.
check('two nonzero masses',Z.unsat,x-y==1,m*x==n*y,m*m*x==n*n*y,m!=n,m!=0,n!=0)
check('conformal mass relation',Z.unsat,h>0,m==0,x-y==1,m*x==n*y,
      n!=0,n*x==2*h,n*y==2*h-n,n!=2*h)
check('de Sitter control',Z.sat,h>0,m==0,n==2*h,x==1,y==0)
