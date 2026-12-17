"""Arb in natural units. Z3 over exact reals. No nonlinear evolution certificate."""
import z3 as z
from flint import arb as R,ctx
def claim(name,target,*constraints):
 s=z.SolverFor('QF_NRA')
 s.add(*constraints)
 result=s.check()
 print(name,result)
 assert result==target
 if result==z.sat:print('witness',s.model())
t,y,r,e,u,g,a,b,h,w,p,k=z.Reals('t y r e u g a b h w p k')
S=t**3*(10-15*t+6*t*t)
claim('join_range',z.unsat,t>=0,t<=1,z.Or(S<0,S>1))
claim('positive',z.unsat,u>=0,u<=1,y>=.5,1-u+u*y**3<.125)
claim('harmonic',z.unsat,e>=0,e<=z.RealVal('.75759616'),y>=0,(1-y**4)**2<=e,y<.6)
claim('entered_join',z.sat,e==.8,y>.5,y<.6,(1-y**4)**2<=e)
claim('weight',z.unsat,u>=0,u<=1,y>0,y<.6,g>=0,3*(1-u)+y*(1-y**3)*g<0)
claim('shear',z.unsat,h>0,w>0,k>0,p<=k*h*w/2,2+k*h*w-p<=2)
claim('flat',z.sat,h==0,w==1,k>0,2+k*h*w==2)
claim('same_phase_distinct_pressure',z.sat,e==.5,a>=0,a<=1,b>=0,b<=1,a==.5,b<.5,2*a-1!=2*b-1)
def phase_band(n):
 # Positive period derivative on e≈.9. Arb rectangle sums.
 e=R('.9','.0001');s=e.sqrt()
 da=2*R.pi()/n
 P=R(0); Pe=R(0); J=R(0)
 for i in range(n):
  angle=(R(i)+R('.5','.5'))*da
  c=angle.cos()
  y=(1-s*c).sqrt().sqrt()
  if y>=R('.6'):
   W=R(1); We=R(0)
  else:
   u=(10*(y-R('.5'))).max(0).min(1)
   # r=1-S(u)
   r=(1-u)**3*(1+3*u+6*u*u)
   sy=300*u*u*(1-u)**2
   W=1+r*(1/y**3-1)
   We=(3*r+y*(1-y**3)*sy)*c/(8*s*y**7)
  P+=W*da
  Pe+=We*da
  J+=W*angle.sin()**2*da
 f=lambda a:a.str(7)
 slope=2*e*Pe*J
 print('period, derivative, sine integral, slope',n,*map(f,[P,Pe,J,slope]))
 assert P<11 and Pe<55 and Pe>45 and J>3
 assert (1-s).sqrt().sqrt()**3>R('.1')
 # bounded fundamental pair and conjugated first-order perturbation.
 D=2*e*Pe
 assert D<100 and 10+D<110
 # The following are worst cases on the whole rectangle
 x=R('.0002')**2*220*11
 remainder=2*x*x*x.exp()
 lower=2+R('.0001')**2*slope.lower()-remainder
 print('tail upper, trace lower, rate lower',*(f(a) for a in [remainder,lower,(lower/2).acosh()/11]))
 assert lower>R('2.000002') and (lower/2).acosh()/11>R('.00012')
def gauge(k,sign,n):
 # Uniform bound on each solution column in Euclidean norm.
 P=2*R.pi()
 h=P/n
 A=sign*k*R('.5').sqrt()/4
 assert k**2+abs(A)<1 and P.exp()<600
 def series(y0,y1,C,N):
  y=[y0,y1]
  for i in range(N-1):
   y.append(-(k*k*y[i]+A*sum(a*b for a,b in zip(y,reversed(C[:i+1]))))/((i+1)*(i+2)))
  return y
 N=24
 q=R(0,1);C=[q]
 for i in range(1,N+1):C.append(C[-1]/i)
 err=series(600*q,600*q,C,N+1)
 F=[(R(1),R(0)),(R(0),R(1))]
 for j in range(n):
  t=j*h
  C=[t.cos(),-t.sin()]
  for i in range(2,N+1):C.append(-C[i-2]/(i*(i-1)))
  for m in range(2):
   y=series(*F[m],C,N)
   a,b=err[N],(N+1)*err[N+1]
   for i in range(N-1,-1,-1):
    a=a*h+y[i]
    b=b*h+(i+1)*y[i+1]
   F[m]=a,b
 (a,b),(c,d)=F
 tr=a+d
 assert (a*d-b*c).contains(1)
 print('gauge',k.str(2),sign,n,tr.str(12))
 if k<R('.45'):assert abs(tr)<2
 else:
  mu=(abs(tr)/2).acosh()/P
  print('exponent',mu.str(12));assert mu>R('.044')
for n,bits in [(4096,128),(8192,192)]:
 ctx.prec=bits
 print('bits',bits)
 phase_band(n)
 for k in [R(2)/5,R(1)/2]:
  tr=2*((1+k*k).sqrt()*2*R.pi()).cos()
  print('scalar',k.str(2),tr.str(12));assert abs(tr)<2
  for sign in [-1,1]:gauge(k,sign,n//64)
def impulse(n,bits):
 ctx.prec=bits
 top=R(2).sqrt().sqrt();dt=R.pi()/(2*n)
 I=J=If=Jf=R(0)
 for i in range(n):
  t=(i+R('.5','.5'))*dt
  s=t.sin();c=t.cos()
  y=top*s
  w=top*s*s*c*c*(1+s*s).sqrt()*dt
  q=(10*(y-R('.5'))).max(0).min(1)
  r=(1-q)**3*(1+3*q+6*q*q)
  f=y**3+r*(1-y**3)
  assert f>R('.12')
  I+=w;J+=w*y**6;If+=w*f;Jf+=w*y**6/f
 mi=R('10.7819495619');M=R('2.435e18');v=R('1180484.28888')
 H=R(1500)**2/(R(3).sqrt()*M*mi);gam=mi**2/(64*R.pi()*v*v)
 L=32*(3*H*I+gam*J);Lf=32*(3*H*If+gam*Jf)
 ratio=(If/I)*(L/Lf)
 print('impulse',bits,n,*(x.str(8) for x in [I,J,If,Jf,L,Lf,ratio]))
 assert ratio>R('.1')
impulse(8192,128)
impulse(16384,192)
