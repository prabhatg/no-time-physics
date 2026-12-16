import z3 as z
import sympy as S
D,F,T,E,R,t,L,d,s,c,x,y,p,q,v,w,h,k,a,b,g=z.Reals('D F T E R t L d s c x y p q v w h k a b g')
def check(tag,*args,sat=False):
 m=z.SolverFor('QF_NRA')
 m.add(*args)
 got=m.check()
 assert got==(z.sat if sat else z.unsat)
 print(tag,got)
check('common source phase',(p+d)*L-(q+d)*L!=(p-q)*L)
check('echo offset',E==t-D-F,R==t+D+d,E+R!=2*t+d-F)
# Non-negative, unknown second-event delays admit the same two arrival times.
check('relay ambiguity',t==10,T==11,E==t-4-1,E==T-3-3,R==t+4+2,R==T+3+2,sat=True)
check('common contrast and quadratures',v>0,w>0,c*c+s*s==1,x*x+y*y==1,
      v*c==w*x,v*s==w*y,z.Or(c!=x,s!=y,v!=w))
check('pure gain ambiguity',L>0,g>0,k>0,a==5*L/4,b==4*g/5,w==k,
      a>11*L/10,g*L==a*b,sat=True)
check('one quadrature loses contrast',s*s+c*c==1,x*x+y*y==1,c*5==3,s>0,x*5==4,y>0,v==1,4*w==3,v*c==w*x,v*s!=w*y,sat=True)
check('unknown phase after two settings',c*c+s*s==1,x*x+y*y==1,c*5==3,s>0,x*5==4,y>0,
      p*p+q*q==1,c==p*x-q*y,s==p*y+q*x,sat=True)
check('shifted 20% gain fails nominal',g>0,L>0,t==6*g*L/5,t*10<=11*g*L)
check('Chernoff union',v>=0,w>=0,v+w<1,1-(1-v)*(1-w)>v+w)
u,l=S.symbols('u l',real=True,positive=True)
# The positive detuning integral is doubled by evenness.
assert S.simplify(2*S.integrate(S.cos(u*l),(u,0,S.Rational(1,2)))-2*S.sin(l/2)/l)==0
a,b=S.symbols('a b',real=True)
H=S.Matrix([[1,1],[1,-1]])/S.sqrt(2)
assert H.T*H==S.eye(2)
ket=S.Matrix([S.exp(S.I*a),S.exp(S.I*b)])/S.sqrt(2)
swap=S.Matrix([[0,1],[1,0]])
sw=(ket.conjugate().T*swap*ket)[0]
assert S.simplify(sw.rewrite(S.cos).expand(complex=True)-S.cos(a-b))==0
print('uniform packet overlap and two-state swap exact')
