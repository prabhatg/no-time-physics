from z3 import Solver,Reals,Q,sat,unsat
from flint import arb,ctx
def test(label,*eq,yes=False):
 s=Solver()
 s.set(timeout=10000)
 s.add(*eq)
 v=s.check()
 print(label,v)
 assert v==(sat if yes else unsat)
 if yes:print(s.model())
a,b,c,d,k,w,s,t,v,j,n,r,h,x,y,z=Reals('a b c d k w s t v j n r h x y z')
test('canonical vacuum',a*d-b*c==-1,a*a+b*b+c*c+d*d<2)
test('helical window',k>0,k<d,k*(k-d)>=0)
test('unstable mode',k>0,d>0,k*(k-d)<0,yes=True)
test('gain',a*b==1+w*w,a+b==4*n+2,w*w>4*n*(1+n))
test('kick invariant',4*v*(-3*r*w)+12*v*r*w!=0)
test('anomaly work',v==w-a*n,a*v*j!=3*h*(a*w*n-a*a*n*n/2)+a*((-3*h*w-s-a*r)*n+w*(j-r-3*h*n))-a*a*n*(j-r-3*h*n)+a*((3*h*w+s)*n+w*r)-3*h*a*a*n*n/2)
test('pressure',r>=0,h>=0,t<=j-3*r*h,t>j)
test('hilltop force',z*z<=2,4*z*z*(z*z-1)**2>9)
test('massless first hit',z>0,z**4<=Q(24,10**8)*z**3,z>Q(24,10**8))
test('drain',x>=Q(57,10000),x<=Q(24,10**8)+Q(9,10**11)*r,r<63000000)
test('drain rival',x==Q(58,10000),x<=Q(9,10**11)*r,r<70000000,yes=True)
test('two vector null',x+y+2*z==0,x+y-2*z==0,x-y==2,yes=True)
test('driver outside span',x+y==1,x+y==-1)
test('rank restored',x+y+2*z==0,x+y-2*z==0,x==0,x-y!=0)
test('spectator endpoint',b-a>=Q(1,10)*10**18,x<=10**20,x>=0,t>=0,t<=Q(1,10**7),a>=-x*t,b<=x*t)
test('shared thermal fraction',x>=0,x**4*427==8,x>=Q(37,100))
for prec in (128,192):
 ctx.prec=prec
 P=arb.pi()
 M=arb('2.435e18')
 m=arb('5e-12')
 G=arb(1500)
 A=G**4
 H=G**2/(M*arb(3).sqrt())
 T=arb(170)
 g=arb('106.75')
 D=g*P**2*T**4/30
 print('bits',prec,'H0',H,'target/A',D/A)
 assert D/A>arb('.0057')
 B=1+(1+2*arb(2).sqrt())/P**2
 assert B<arb('1.4')
 for rr in ['.0025','.005','.01','.02','.04','.1']:
  f=M*arb(rr)
  lam=2*P**2*G/(arb('.3')**2*f)
  vmax=arb(2).sqrt()+lam*B
  bound=B*lam*(2*vmax+3*G**2*5200/(m*M))
  loss=(D/A-bound)/(vmax*lam)
  print(rr,'alpha,shift cap,z bound,E/A bound,loss floor',lam,vmax,bound,bound**4,loss)
  assert bound<arb('2.4e-7') and bound**4<arb('3.4e-27') and loss>63000000 and lam*vmax<arb('9e-11')
 # At N>=46 for original band. For arbitrary IR extend down to zero with envelope.
 for p in [m*100,m*150,arb(1),T]:
  modes=p**3/(3*P**2)
  # s<=D[4/3+ln(1+rho/(D*p))] via log tangent + ln(p/k)
  ratio=modes*(arb(4)/3+(1+D/(modes*p)).log())/(4*D/(3*T))
  print('upper momentum, entropy fraction upper',p,ratio)
  if p==m*100: assert ratio<arb('4e-36')
 print('two thermal polarizations', (2/g).sqrt().sqrt())
 for F in ['.02','.04','.1']:
  # field excursion <= M*2, comoving upper endpoint 100 m exp(46), N>=46
  rho=(100*m)**4*(1/arb(F)).sinh()**2/(4*P**2)
  print(F,'gain-limited vector/A for variation <=2M',rho/A)
 # For an amplitude-only modulation fit on the specified intermediate section
 scale=H/(2*P*arb('2.1e-9').sqrt())
 print('F_sigma for slope 2.08, minimum source ratio for separated endpoints',arb('2.08')*scale,arb('.05')*M/(arb('2.1')*scale))
# Constant d and p control. Enclose both the exact Bogoliubov map and finite Strang products.
for prec in (128,192):
 ctx.prec=prec
 for p in (arb('.5'),arb('1'),arb('2')):
  if p==1:
   n=arb(4)
  elif p<1:
   a=(p*(1-p)).sqrt()
   n=((4*a).sinh()/(2*a))**2
  else:
   a=(p*(p-1)).sqrt()
   n=((4*a).sin()/(2*a))**2
  for count in (128,256,512):
   t=arb(4)/count
   co=(t*p).cos();si=(t*p).sin()
   # power of the equal-step transfer matrix by repeated squaring
   aa=co+t*si/2; bb=si; cc=-si+t*co+t*t*si/4
   for j in range(count.bit_length()-1):
    aa,bb,cc=aa**2+bb*cc,2*aa*bb,2*aa*cc
   trial=((bb+cc)/2)**2
   assert abs(trial-n)<arb(61)/count**2
   print('scaled error',abs(trial-n)*count**2)
   print('fixed mode',prec,p,count,n,trial)
