from flint import arb as A,ctx
ctx.prec=160
def stencil(W,L,i,b):
 a=2*A.pi()/W;t=2*A.pi()*i/L
 s,c=(t/2).sin_cos()
 if b==0:return 4*s*s/(a*a),2*t.sin()/a,2*t.cos()
 d=2+t.cos();z=3*(a.cosh()+2)/d
 h=(z-2).acosh()
 v=z*t.sin()/d/h.sinh()
 m=(z*(t.cos()/d+2*(t.sin()/d)**2)-(z-2)*v*v)/h.sinh()
 r=A(3019)/1000 if b==2 else A(0)
 return (h*h+r*s**8)/a**2-1,(2*h*v+4*r*c*s**7)/a,2*(v*v+h*m)+2*r*(7*c*c*s**6-s**8)
def emit(x):
 t=x*10**12
 k=round(float(t))
 assert abs(k)<2**53 and abs(t-k)<1
 print(k)
if __name__=='__main__':
 for row in open('trials.txt'):
  W,L,b,q,z,Z,M,T,C,h,l=map(int,row.split())
  print(row.strip())
  a=2*A.pi()/W
  emit(100000000*(a*L)**-3)
  emit(a*a)
  emit((2*(A.pi()*q/L).sin()/a)**2)
  for i in range(1+L//2):
   for x in stencil(W,L,i,b):emit(x)
