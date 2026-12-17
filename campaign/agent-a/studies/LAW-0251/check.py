from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
from fractions import Fraction as F
import csv,math
x,y,z,w,u,v,j,n,k,s,g,d,o=Reals("x y z w u v j n k s g d o")
def test(label,cond,*terms):
 a=Solver();a.add(*terms);q=a.check();assert q==cond,(label,q);print(label,q)
test('lossless stop',unsat,x>0,o>=0,v<=2*o,k>=0,x*x+o*o==k*(v-k))
test('positive finite response',sat,x>0,o>=2,v==2,k==1,n==1,(x+n)*(x*x-k*(v-k))+o*o*x==0)
test('growth rate',unsat,x>0,n>0,(x+n)*(x*x-k*(v-k))+o*o*x==0,4*o*o*x>(x+n)*v*v)
test('two-field alignment',sat,x==1,y==0,z==0,w==1,x*z+y*w==0,x*w+y*z==1)
test('rank one undamped',sat,u+v==0,u*u+v*v>0)
test('positive definite',unsat,u*u+v*v>0,x>=1,y>=1,x*(u+v)**2+y*(u-v)**2==0)
test('capacity',unsat,k>=0,x>=0,u>=0,y<=12*x*u,2*k*u<=z,k*y>6*x*z)
test('Wick factor',unsat,x>=0,y>=0,x+y<=1,80*x*x*y*y>9)
test('anisotropic control',sat,x==1,y==1,w==0,w*w<x*y/3)
test('ohmic',unsat,s>0,4*s*(u*x*y-s*x*x)>u*u*y*y)
test('reciprocal work',unsat,k>0,v>0,j>0,d>0,k*d<=v+j,k*d>2*v,k*d>2*j)
test('phase alias',sat,x==3,y==-2,z==8,w==-7,(x+y)**2==(z+w)**2)
test('two positive parts',unsat,x>=0,y>=0,z*z<=4*x*y,x+y+z<0)
def show(*args):
 print(*[str(a.str(10)) if isinstance(a,A) else a for a in args])
for ctx.prec in [128,192]:
 print("bits",ctx.prec)
 pi=A.pi(); M=A('2.435e18');m=A('5e-12');G=A(1500);A0=G**4
 H=G**2/(A(3).sqrt()*M);D=pi**2*A('106.75')*170**4/30;d=D/A0
 L=(A('1.3')/A('.8'))**(A(3)/2)*A('1.3').sqrt()/3
 T=L/(H*d.sqrt());e=A('1.000001');C=A('1.4');k=A('.09')/(2*pi**2);keep=1-A('1e-10')
 assert 945<81*C**8 and 3>A(2)*e.sqrt()*(1+e.sqrt()).sqrt()
 show("d H/m L Tm",d,H/m,L,T*m)
 for rs in ['.02','.01','.005','.0025']:
  f=A(rs)*M;U=(2*e*A0).sqrt()/f;P=150*m
  alpha=1/(k*f)
  for label,t,I in [('H',1/H,U**2/H),('5200',5200/m,U**2*5200/m),('any',T,U**2*L/(H*e.sqrt()))]:
   rate=4*(4*m+2*P+U+30*m)+6*P
   need=k*D.sqrt().sqrt()*keep**2/(6*C*I)
   margin=need/(1+rate*t)
   gamma=(need-1)/t-rate
   show(rs,label,'U/m rate/m margin required_extra/m',U/m,rate/m,margin,gamma/m)
   if label=='any':
    assert margin>1
    for nu in [m,100*m,A(1)]:
     # heat integral and unweighted alternatives
     R=3*A0/(M*f)+D/f**2+(nu+P)*U
     slow=(7*U/3+t*R)/keep
     fast=(7*U/3+(8*t/(3*nu)).sqrt()*R)/keep
     show('nu slow fast GeV',nu,slow,fast)
     assert fast<17
    show('Ohmic field bound at sigma=1 GeV',I/2)
   if label=='5200':
    # single vector with |R| <= Gamma C rho^.75, from LAW-0250
    coeff=alpha*G;W=A(2).sqrt()+coeff*C
    for y in [A('2.94e-6'),A(1)]:
     for c in [A('.001'),A('.01')]:
      flip=y*y*c*170
      ceiling=(coeff*C*(2*W+3*G**2*t/M+W*flip*t))**4
      show('y gamma/T/y^2 flip/m ceiling',y,c,flip/m,ceiling)
      if y<1:assert ceiling<d
 show('Debye omega_thermal',A(51)/A(3).sqrt(),A(17))
 show('iso_rms',(A('.038')/A('.962')*A('2.1e-9')).sqrt())
 print('Arb endpoint phase reconciliation')
 for row in csv.DictReader(open('phase.log'),delimiter=' '):
  if F(row['tc'])==0:continue
  def val(k):
   a=A(row[k]);return a+A(0,abs(a)*A('6e-12')+A('1e-35'))
  b=val('prior');c=val('post');ph=val('phase')
  assert (b+c+2*(b*c).sqrt()*ph.cos()+val('correction')).overlaps(val('total'))
  ang=val('startArg')-3400+val('tc')+val('wkbError')-val('endArg')
  assert ang.sin().contains(0) and ang.cos()>0 and abs(val('wkbError'))<A('.0025')
  h=val('h');Y=val('Y');V=val('V')
  assert ((Y*Y+V*V+3*h*Y*V)*val('scale')+val('correction')).overlaps(val('total'))
print('m n hot brackets hotbrackets band% hotband% minHot maxHot peakWKBerr maxSecant stepError lowBrackets')
data=list(csv.DictReader(open('phase.log'),delimiter=' '))
for m in sorted(set(int(r['meV']) for r in data)):
 rows=[r for r in data if int(r['meV'])==m]
 z=[r for r in rows if r['step']=='0.2'];a=[r for r in z if F(r['tc'])>0]
 fine={r['u']:F(r['total']) for r in rows if r['step']=='0.1'}
 err=max(abs(fine[r['u']]-F(r['total']))/(1+F(r['total'])) for r in z if r['u'] in fine)
 assert err<F(1,10000)
 def stats(rr):
  L=F(0);starts=[];slopes=[]
  for r,s in zip(rr,rr[1:]):
   x,y=map(F,[r['total'],s['total']]);lo,hi=sorted([x,y])
   assert hi>lo and x!=1 and y!=1
   du=F(s['u'])-F(r['u'])
   L+=du*max(F(0),min(hi,F(101,100))-max(lo,F(99,100)))/(hi-lo)
   if lo<1<hi:
    assert (fine[r['u']]-1)*(fine[s['u']]-1)<0
    starts.append(r['u']);slopes.append(float(abs(x-y)/du*F(r['u'])))
  return len(starts),float(L*5000),max(slopes or [0]),','.join(starts)
 b,c,_,_=stats(z);j,k,s,t=stats(a)
 assert all((F(r['Tmax'])>170)==(F(r['tc'])>0) for r in z)
 v=[float(r['total']) for r in a] or [0]
 print(m,len(z),len(a),b,j,*['%.7g'%x for x in [c,k,min(v),max(v),max(abs(float(r['wkbError'])) for r in z),s,float(err)]],t or '-')
