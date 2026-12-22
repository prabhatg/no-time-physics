"""Algebraic and finite controls, not a quantization proof."""
import z3 as z
a,b,c,d,g,h,m,n,w,x,y,t,q,v=z.Reals('a b c d g h m n w x y t q v')
s=z.Solver()
def check(label,want,*args):
 s.reset();s.add(*args)
 r=s.check();assert r==want
 print(label,r)
U=z.unsat;Y=z.sat;Q=z.RealVal
check('connected charges',U,q!=0,a*q-b*q==0,a!=b)
check('isolated sector',Y,q==0,a*q-b*q==0,a!=b)
check('decoupled pole',Y,q!=0,a*q-b*q==0,a==0,b==0)
check('healthy trace mode free',Y,m>0,t>0,a==b,g*g==t,t==1/Q(3))
check('fixed mechanical calibration',Y,g>0,h>0,g*(1+a)==h*(1+b),a==0,b==1/Q(3),g!=h)
check('two scales',U,h>=1,a>=0,b>=0,b<=h*h*a,h**3*d==a*h**3-b,z.Or(d>a,h*d<(h-1)*a))
check('conserved signed stress',U,z.Or(t*x*x+x*(-t*x)!=0,-t*t*x+x*t*t!=0))
check('dropping stress',Y,x!=0,t!=0,t*x*x+x*(-t*x)==0,-t*t*x!=0)
check('phase blind transfer',Y,a>0,b>0,a!=b,t==-1,(1+t)*a==(1+t)*b)
check('unknown source response',Y,a==b,a>0,g==1,h==2,a*g!=b*h)
check('Newton rescaling cancels',U,(a+t)-(b+t)!=a-b)
check('Cassini rounded upper',U,a>=0,2*a==(1+a)*(Q('1.644853627')*Q('2.3e-5')-Q('2.1e-5')),z.Or(a<Q('8.415e-6'),a>Q('8.417e-6')))
check('lag guard',U,w>=0,x>0,y>=0,g>=0,g*x<=2*w*y,2*w*y<=Q('.0001')*x,g>Q('.0001'))
check('signed weight can reverse',Y,a>b,b>0,q<0,q*(a-b)<0)
