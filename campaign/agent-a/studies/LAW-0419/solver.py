"""Finite and scalar checks only. Inputs for the fitted endpoints are rounded."""
import z3 as z
from itertools import product
s=z.Solver()
def check(name,want,*args):
 s.reset()
 s.add(*args)
 r=s.check()
 print(name,r)
 assert r==want
a,b,c,g,h,q,i,d,w,T,n,m,l,r,x,y,v=z.Reals('a b c g h q i d w T n m l r x y v')
Q=z.RealVal
U=z.unsat;Y=z.sat
check('saturating triple',U,a>=-1,c<=1,c-a==2,a+b+c==0,a*a+b*b+c*c!=2)
check('unchanged entropy tiny nonzero gain',Y,g==Q('.0001'),a==-g,b==0,c==g,0<h,h==Q('2.096295')*(a*a+b*b+c*c)/3,h<Q('2.317e-7'))
check('Holometer endpoints',U,a>=0,(a-Q('.111803799'))**2==Q('1.644853627')**2*(Q('.115234324')**2+Q('.01')*a*a),z.Or(a<Q('.3080'),a>Q('.30801')))
check('O4a endpoints',U,a==Q('-7.62219653e-8')+Q('1.644853627')*Q('1.87239814e-7'),z.Or(a<Q('2.317e-7'),a>Q('2.318e-7')))
check('gain beyond endpoint',U,g>=Q('.000408'),a>=Q('1.39752'),a*g*g<=Q('2.318e-7'))
check('one K heat fraction endpoint',U,q== (Q('2.6157905e-23')+Q('1.644853627')*Q('2.92054279e-24'))/Q('1.34210435e20'),z.Or(q<Q('2.306e-43'),q>Q('2.308e-43')))
check('entropy identity',U,T>0,i>=0,d>=0,q==T*(h+i+d),q<T*h)
check('capacity',U,n>m,n<=m+l,l<=0)
check('perfect common local response impossible',U,v>0,w>0,h==1,r!=0,r*r<=8*w*v*(1-h))
check('two-band nuisance',Y,a==1,b==-1,c==1,d==1,a*c+b*d==0)
check('hidden band',U,a>=Q('.9')*Q('3/16'),a+b==0,2*b>=-c,c<Q('.3375'))
check('zero loss closed cycle',Y,a>0,b==-a,q==a+b,q==0)
check('same meter same cost',U,a==b,c==d,a+c!=b+d)
check('causal two-site PSD',U,x*x<=1,a*a+b*b+2*x*a*b<0)
# Explicit reversible running sum, modulo 17 prevents aliases on length <= 8.
# Pointer can be read in the middle. Neither the sum nor blank needs overwriting.
for seq in product((-1,0,1),repeat=8):
 total=0
 for j,u in enumerate(seq,1):
  pointer=u%3
  total=(total+u)%17
  assert total==sum(seq[:j])%17 and pointer in range(3)
  pointer=(pointer-u)%3
  assert pointer==0
 for u in reversed(seq): total=(total-u)%17
 assert total==0
print('reversible eight-contact histories',3**8)
