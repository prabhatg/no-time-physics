from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
def test(n,*a,expect=unsat):
 s=Solver();s.add(*a);v=s.check()
 assert v==expect
 print(n,v)
a,b,c,d,x,y,z,r=Reals('a b c d x y z r')
test('audit',a>=.915,b<=.065,a-x<=.005,y-b<=.005,13*y>x)
test('cost',a>=.91,b<=.4,16*a*(1-b)<=8.7)
test('slope',x+y==a+b,x+3*y==a+3*b,b!=y)
test('offset',x+y==a+b,x+3*y==a+3*b+2*d,y!=b,expect=sat)
test('equal routes via storage',x==1,y==2,x+a==b+y,x*3+c==b+3*y,b>0,a>0,c>0,expect=sat)
test('timing average',x>0,x<1,8192*x<=16,expect=sat)
test('reciprocal',x>0,a==b*x,c==d*x,a*d!=b*c)
data=list(map(lambda s:list(map(int,s.split())),list(open('counts.log'))[1:]))
N=16000000
for bits in [128,192]:
 ctx.prec=bits
 def L(x):return A(x).log()/A(2).log()
 def cap(d):return 2+(1+d)*L(1+d)-d*L(d)
 def show(*args):print(*[x.str(9) if isinstance(x,A) else x for x in args])
 u=A(1)/13
 h=-u*L(u)-(1-u)*L(1-u)
 rho=16*A('.91')*(1-h)
 assert h<A('.4') and rho-cap(16)>1
 t=16
 while cap(t+1)<rho:t+=1
 assert cap(t)<rho and cap(t+1)>rho
 show('bits entropy floor cap margin maximum_excluded_delay',bits,h,rho,cap(16),rho-cap(16),t)
 risk=18*(-A(2)*N*A('.005')**2).exp()
 ci=288*(-A(2)*14000000*A('.001')**2).exp()
 assert risk<A('1e-340') and ci<A('1e-8')
 show('risks audit duration',risk,ci)
 D={}
 for s in [1,2,3]:
  for q in [0,7,15]:
   rows=[r for r in data if r[:2]==[s,q]]
   assert sum(r[4] for r in rows)==N
   P=sum(r[5] for r in rows);W=sum(r[6] for r in rows)
   assert 1000*P>=915*N and 1000*W<=65*N
   show('audit',s,q,P,W)
   for _,_,j,i,n,c,w,m,d,e in rows:
    assert n+m==N and c+d>=14000000 and i==(j+q)%16
    f=A(w+e)/(c+d)+A(0,'0.001')
    D[s,q,j]=-(1-2*f).log()
 contrast={}
 for s in [1,2,3]:
  for q in [7,15]:
   a=[D[s,q,j]-D[s,0,j] for j in range(16)]
   for j in range(16):contrast[s,q,j]=(15*a[j]-sum(a[:j]+a[j+1:]))/16
 slopes=[]
 for q in (7,15):
  for j in range(16):
   a,b,c=[contrast[s,q,j] for s in [1,2,3]]
   assert (a+c-2*b).contains(0)
   if j==0:slopes.append((c-a)/2)
 for v in slopes:show('slope',v.lower(),v.upper())
 r=slopes[0]/slopes[1]
 show('ratio',r.lower(),r.upper())
 assert r>A('.1') and r<A('.95') and r.contains(A(7)/15)
 show('ideal pJ',A('6.62607015e-34')*299792458/A('1550e-9')*16*9*N*10**12)
