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
 x=A(1);y=A(0);J=A(0);spin=A(0);noise=A(0)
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
   def deriv(i):
    u,w,y,_=map(lambda q:A(float(q)),C[i])
    return (3*u*box+2*w)*box+y
   R=((B+a)**2+Y**2).sqrt()
   speed=(Y*deriv(4)-(B+a)*deriv(3))/R**2
   assert speed>0
   top=T*10*A('.0022')**2/4
   cap=top*H*speed*R/(a*Y)
   spin=max(spin,cap.upper())
   assert cap<A('.05')
   m=A('.2825')*a*Y/R/(v*H)**2*(1-A(.5,.5)*cap)
   # coefficient of dW_N for a volume H^-3
   assert m>0 and m<144 and g>0
   amp=A('.2825')*(2*T*top).sqrt()/v**2
   noise=max(noise,amp.upper())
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
    assert A(float(l))+t+dt<A(".72") and noise<A("8e-15")
    if sub==4: assert (x>3 and x<A("3.1") if s>0 else x>0 and x<A(".03"))
    print(ctx.prec,mode,s,sub,'gain slope dragFractionMax noiseMax',*(q.str(10) for q in [x,y,spin,noise]))
    assert J>2 and J<4 and (x>2.9 and x<3.2 if s>0 else x>-.08 and x<.12)
    return
 raise ValueError('did not cross')
for ctx.prec,sub in [(128,1),(192,4)]:
 for mode in ([0] if sub==1 else [-1,0,1]):
  for s in [1,-1]:sweep(mode,s,sub)
rate=(A('8e-15')/12)**2
rms=((24*A('.72')).exp()*(A('.72')*rate).expm1()).sqrt()
assert rms<A('4e-12')
print('upper_rms',rms.str(10))
