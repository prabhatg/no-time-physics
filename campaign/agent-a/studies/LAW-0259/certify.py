from bath import *
from flint import arb as A,ctx
import z3 as z
def step(x,y,h,m,g):
 # Enclose the time ordered series over a full or partial interval.
 L=max(A(1),(abs(m)+abs(g)).upper())
 r=L*h.abs_upper()
 assert r<A('.15')
 X=x;Z=y
 for i in range(1,9):
  x,y=y*h/i,(m*x-g*y)*h/i
  X+=x;Z+=y
 rem=r**9*r.exp()/362880
 # use a bound on the INITIAL norm via outer function
 return X,Z,rem
def sweep(mode,s,sub):
 b=cooling(mode)
 x=A(1);y=A(0);J=A(0)
 v=A('1180484.28888');B=A('.0755')**4
 for l,r,C in zip(b.x,b.x[1:],b.c.transpose(1,2,0)):
  h=(A(float(r))-A(float(l)))/sub
  for j in range(sub):
   def poly(i,t):
    a,b1,c,e=map(lambda q:A(float(q)),C[i])
    return ((a*t+b1)*t+c)*t+e
   t=h*j;box=t+h*A(.5,.5)
   T,H,g,Y,a=[poly(i,box) for i in range(5)]
   assert H>0 and a>0 and Y>0
   m=A('.2825')*a*Y/((B+a)**2+Y**2).sqrt()/(v*H)**2
   u,w,_,_=map(lambda q:A(float(q)),C[0])
   assert (3*u*box+2*w)*box+A(float(C[0,2]))<0
   assert poly(0,t)>4
   last=poly(0,t+h)<4
   if not last:assert poly(0,t+h)>4
   dt=h*A(.5,.5) if last else h
   norm=max(abs(x).upper(),abs(y).upper())
   x,y,e=step(x,y,dt,s*m,g)
   err=A(0,(norm*e).upper());x+=err;y+=err
   J+=dt*m.sqrt()
   if last:
    print(ctx.prec,mode,s,sub,'N I gain u mOverH4',*(q.str(10) for q in [A(float(l))+t+dt,J,x,y,m.sqrt()]))
    assert J>2 and J<4 and (x>2.9 and x<3.2 if s>0 else x>-.08 and x<.12)
    return
 raise ValueError('did not cross')
for ctx.prec,sub in [(128,1),(192,4)]:
 for mode in ([0] if sub==1 else [-1,0,1]):
  for s in [1,-1]:sweep(mode,s,sub)
# Stable threshold at fixed thermal state. Positive b is the magnitude of the odd term.
a,b,c,k,h,p,q,r,t=z.Reals('a b c k h p q r t')
def check(name,want,*args):
 Q=z.Solver();Q.add(*args);assert Q.check()==want;print(name,want)
for u in [-1,1]:
 for v1 in [-1,1]:
  check('massSigns_%d_%d'%(u,v1),z.unsat if (u,v1)==(1,-1) else z.sat,b>0,(a-b)*u>0,(a+b)*v1>0)
check('split_iff',z.unsat,b>0,z.Xor(z.And(a-b<0,a+b>0),z.And(a<b,a> -b)))
check('finite_kill',z.unsat,b>0,k>=b,a>=0,a-b+k<0)
check('cold_coeff',z.sat,p-a==q+a,a==1,p==1,q== -1,h>0,h<a,(p-h)*(q+h)<0)
check('midpoint_flip',z.unsat,b>a,a>0,h>0,(b-a)*h<=0)
check('positive_tilt',z.sat,k>0,c>0,k-c<0,k+c>0)
check('amplitude_scale',z.sat,a>0,t>0,t!=1,p==a*t,q*t==a,p!=q)
check('same_rate_different_hot',z.sat,a>0,b>0,a!=b,p==a+b,q==b+a,r==a-b,r!= -r)
check('common_ratio',z.unsat,a>0,b>0,p>0,q>0,p*a==q*b,p*p*a*a!=q*q*b*b)
