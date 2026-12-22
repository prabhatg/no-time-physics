"""Exact rival and endpoint tests."""
import z3 as z
from fractions import Fraction as F
s=z.Solver()
def check(label,answer,*expr):
 s.reset();s.add(*expr);r=s.check()
 assert r==answer
 print(label,r)
a,b,c,d,v,p,q,x,y,t,m,n=z.Reals('a b c d v p q x y t m n')
Q=z.RealVal
check('metric differences',z.unsat,a==x+y,b==x,c==y,a-b-c!=0)
check('independent calibrated',z.unsat,v>0,p==0,a*b*p==v/9)
check('shared noise two outputs',z.sat,v==1,p==v/9,t==4*v/45,p+t==v/5)
# Even Gaussian independent scalar plus traceless tensor can match the entire covariance.
check('trace and isotropic tensor mimic',z.sat,p==1/Q(9),q==Q(2)/15,p+q*Q(2)/3==1/Q(5),p-q/3==1/Q(15))
check('wrong trigger',z.sat,a==x+y,b==x,c==y+n,n!=0,a-b-c!=0)
check('reset disabled',z.unsat,q==0,v>0,q*v>0)
check('no bandblind guarantee',z.sat,q==0,v>0,q*v==0)
check('axis sum',z.unsat,x+y+t==1,d==a/3,a*x+a*y+a*t!=3*d)
check('nonnegative monotone floor',z.unsat,x>=0,x*x==Q('.5'),2*(1-x)<Q('.58578'))
check('Holo upper bracket',z.unsat,a>=0,(a-Q('.111803799'))**2==Q('1.644853627')**2*(Q('.115234324')**2+Q('.01')*a*a),z.Or(a<Q('.3080'),a>Q('.30801')))
check('O4a upper bracket',z.unsat,a==Q('-7.62219653e-8')+Q('1.644853627')*Q('1.87239814e-7'),z.Or(a<Q('2.317e-7'),a>Q('2.318e-7')))
check('spatial decorrelation',z.sat,a==1,q>=0,q<=1,a*q<Q('2.3176e-7'))
# explicit finite implementation and a history-bearing state in fixed external time
def emit(seq,birth,end,j,rule):
 r=F(0);m=F(0)
 for k in range(birth,end):
  v=seq[k][j]
  if rule=='record':
   m+=v;r+=m/(k+1-birth)
  elif rule=='fixed':
   r+=v*sum((F(1,t) for t in range(k+1-birth,end+1-birth)),F(0))
  elif rule=='additive':r+=v
 return r
seq=[(F(1),F(0),F(0),F(1,3)),(0,-1,0,F(-1,3)),(0,0,1,F(1,3)),(-1,0,0,F(-1,3)),(0,1,0,F(1,3)),(0,0,-1,F(-1,3))]
for end in range(2,7):
 for cut in range(1,end):
  def residual(rule):
   return [emit(seq,0,end,j,rule)-emit(seq,0,cut,j,rule)-emit(seq,cut,end,j,rule) for j in range(4)]
  r=residual('record')
  assert r==residual('fixed') and sum(r[:3])==3*r[-1] and residual('additive')==[0]*4
  if (end,cut)==(6,3):print('six events xyz clock',*[str(v) for v in r])
