from z3 import Reals, Solver, If, sat, unsat
import sympy as sp

def check(name,*args,expect=unsat):
    o=Solver()
    o.add(*args)
    result=o.check()
    print(name,result)
    assert result==expect

a,b,c,d,q,s,t,u=Reals('a b c d q s t u')
positive=[a>0,b>0,c>0,d>0,a+b==c+d]
soft=lambda x:If(x<q,1,0)
check('two new soft daughters',*positive,q>0,soft(c)+soft(d)-soft(a)-soft(b)>1)
check('no common positive timelike invariant',*positive,
      s==If(2*a*b<2*c*d,2*a*b,2*c*d),s<=1/2,
      (s<=0)|(s>=4*a*b)|(s>=4*c*d))
# Clearing denominators of sum x^2/(1-x) for x=s,t,u.
check('vanishing subpole amplitude',s>0,s<=1/2,t<=0,u<=0,
      s*s*(1-t)*(1-u)+t*t*(1-s)*(1-u)+u*u*(1-t)*(1-s)<=0)
check('one elastic soft gain',a==.4,b==.4,c==.19,d==.61,
      *positive,s==.20,s<4*a*b,s<4*c*d,expect=sat)
D,I,P,B,L,W,K,R,H,X,S,F=Reals('D I P B L W K R H X S F')
budget=[D>=0,B>=0,P>=0,I>=0,W==2*(P-B),D+2*P>=L,
        R>=0,F==D+2*P+K+R]
check('under shell minimum',*budget,(F<K+W)|(F<K+L))
check('missing soft surplus at q=.20',*budget,H>=0,S-X<=D+H+R/1.6,
      F<W+K+S-X-H)
check('both flows below unity with too little elastic gain',
      W>=.21962968,S>=.65050317,F>=W+1.45*(S-X),F+.03078476<=1,X<=.13354760)

r,h,z=sp.symbols('r h z')
V=(((1+r)**2+h**2)**2-1)**2/32
g=lambda i,j:sp.diff(V,r,i,h,j).subs({r:0,h:0})
x,y=sp.symbols('x y')
invariants=[x,y,-x-y]
elastic=-g(0,4)-g(1,2)**2*sum(1/(w-1) for w in invariants)
assert sp.cancel(elastic-sum(w**2/(1-w) for w in invariants))==0
assert elastic.subs({x:0,y:0})==0
pair=-g(2,2)-g(3,0)*g(1,2)/(z-1)-2*g(1,2)**2/(1-z/2)
print('collinear null, pair threshold',elastic.subs({x:0,y:0}),pair.subs(z,4))
assert pair.subs(z,4)==-8
