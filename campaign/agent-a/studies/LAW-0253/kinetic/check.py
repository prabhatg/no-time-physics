import z3 as z
from flint import arb as A,ctx
x,a,b,w,v,d=z.Reals('x a b w v d')
for i,c in enumerate([
[a!=b,x-a==0,x-b==0],
[d>0,b-a>2*d,x-a<=d,x-b>=-d],
[w>0,v>0,a!=b,w*(x-a)**2+v*(x-b)**2<=0],
[d>0,a>=d,b>=d,d*(a+b)>2*a*b],
[a==b,x==a,x==b],
[a!=b,x-a+b*0+x-b==0,(x-a)**2+(x-b)**2>0]]):
 s=z.Solver();s.add(*c);r=s.check();assert r==(z.unsat if i<4 else z.sat);print(i,r)
for ctx.prec in [128,192]:
 m=A('5e-12');n=A(2).sqrt()*m*1500**2/A('.3');A4=1500**4
 a=A('.09');K=A(100000);M=A(200);N=A('.0002')
 t=480/m;z0=A4/(a*M*n)
 I=2*K*n*n/(a*a*A4)*(z0+(z0*z0+1).sqrt()).log()
 for key,h,bound in [('I',I,'1e-11'),('tau',A('1.04')*I*t/(64*A.pi()*M),'.03'),('heat',N*I*t/(64*A.pi()*A4),'1e-15'),('coarse',N*N*t/(64*A.pi()*A4*M),'1e-10')]:
  print(ctx.prec,key,h.str(10)); assert h<A(bound)
