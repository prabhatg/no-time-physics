import z3 as z
from flint import arb as R,ctx
def query(name,expected,*args):
 s=z.SolverFor("QF_NRA");s.add(*args)
 got=s.check()
 assert got==expected
 print(name,got)
 if got==z.sat:print('witness',s.model())
no=z.unsat;yes=z.sat
q,u,b,t,a,f,r,v,h,X,Y,x,y,c,d,k,p=z.Reals('q u b t a f r v h X Y x y c d k p')
query('screen',no,t>0,b>0,q+u*t==0,u==1+b*q,z.Or(u<=0,u>=1))
query('negative',yes,t<0,b>0,q+u*t==0,u==1+b*q,u>1)
query('unstable',yes,t<0,b>0,1+b*t<0)
query('bath',no,b>=0,f>=0,r>=0,f<=4*r,k<=.32,u*u*r<=.1,1+(b+4*u*u)*f-u*u*(4*r-f)*k<=0)
J=h+u*v
query('energy',no,a*(4*u*v*(r+b)-6*J*k*r-X+X-J*(4*b-f))+v*(-p-u*a*(r*(4-6*k)+f)-3*h*v)+p*v+3*h*(v*v+a*(2*r*k+(4*b-f)/3))!=0)
query('contraction',yes,h>0,u>0,v<0,J<0)
query('blocked',no,t>=170,10.79**2>(t/5)**2)
query('cone',no,a>=1.80,b>=.69,c>=1.35,d>=1.05,x>=r,y>=r,r>0,z.Or(a*x+b*y<2.4*r,c*x+d*y<2.4*r))
query('phase_blind',yes,x*x+y*y==1,X*X+Y*Y==1,(x+X)**2+(y+Y)**2==0)
query('late',no,q*q+v*v==1,h>=0,h<=.001,q*q+v*v+3*h*q*v<.9985)
query('entropy',no,t>0,X>=0,t*Y==X,Y<0)
query('signed_charge',no,b==0,X>=0,(1+X)*Y==b,Y!=0)
query('same_count',yes,q==1,t==1,x==q*t,y==q*t,u>0,v>0,u*x!=v*y)
query('amplification',no,r>=1,x>=r*(z.RealVal('2.4')**24),x<=10**9)
for bits in (128,192):
 ctx.prec=bits
 M=R('2.435e18');m=R('5e-12');G=R(1500);v=R('1180484.28888');mi=R('10.7819495619')
 C=(M*m)**2;H=G**2/(R(3).sqrt()*M);gamma=mi**3/(64*R.pi()*v*v)
 assert gamma/mi<R('5e-13') and 3*H/mi<R('4e-13')
 assert R('1.144')**6*gamma/mi+3*H/mi<R('2e-12')
 # local density 0.4 GeV/cm^3
 amp=(2*R('.4')*R('1.973269804e-14')**3/C/6).sqrt()
 freq=m/R('4.135667696e-24')/10**12
 length=R('1.973269804e-10')/m
 B=C/R('448078803.16','.02')
 assert B>330813 and B<330815
 assert B*R('.2')**4/C<R('4e-12')
 assert amp>R('8e-29') and amp<R('9e-29')
 print(bits,*(a.str(9) for a in [amp,freq,length,B,gamma/mi,3*H/mi,B*R('.2')**4/C]))
 for r,lo,hi in [(R('1.0025862','.000001'),1,1.01),(R('.0833266','.000001'),.08,.09)]:
  assert r>lo and r<hi
