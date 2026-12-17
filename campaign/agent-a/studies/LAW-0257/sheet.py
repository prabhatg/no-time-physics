from flint import arb as A,ctx
import z3 as z
x,y,h,t,w=z.Reals('x y h t w')
def check(tag,want,*args):
 s=z.Solver();s.add(*args)
 assert s.check()==want; print(tag,want)
 if want==z.sat:print(s.model())
check('monotone',z.unsat,x>=0,y>=0,x+y==1,t*t+w*w==1,(x+y*t)**2+(y*w)**2>1)
check('reverse',z.sat,x+y==1,t*t+w*w==1,(x+y*t)**2+(y*w)**2>4)
check('rest',z.unsat,x>=0,h>=0,t>=1,x*t<=h,x>h)
check('phase',z.sat,x>0,y>0,t*t+w*w==1,(x+y*t)**2+(y*w)**2==0)
for bits in (128,192):
 ctx.prec=bits
 m=A('5e-12');M=A('2.435e18');sigma=A('6.010045e12', '1e6')
 f=3*sigma/(8*m*M*M);pi=A.pi()
 def show(k,*args):print(bits,k,*(u.str(11) for u in args))
 show('energy,rest,loading,qwall',f,2*f/pi,3*(A(330814)+A(2)/3)*sigma/(2*m*M*M),3*sigma/(2*A(6).sqrt()*m*M*M))
 for T in (3,10,30):
  H=(pi*pi*A('10.75')/90).sqrt()*T*T/10**6/M
  r=A('1.6')*sigma/(3*H*M*M)
  y=r*T*10**6*3/4;target=A('.4374643')
  R=y*2*f/pi/target
  show(str(T)+' MeV H/m,wall eV,rest eV,targets,gain,all-deposit needed cold fraction',H/m,y,y*2*f/pi,R,1/R,target/(y*A('1.5')))
  assert R<A('4e-8')
 for n in (1,10,100):
  # Exponential release, a diagnostic of spectral filtering only
  r=A(n)/A(1+n*n).sqrt()
  show(str(n)+' exponential energy factor',1-r)
