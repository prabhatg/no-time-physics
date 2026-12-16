from heat import C,A,tick,gate
def quad(d,q,j):
 def f(x,an):
  y=x*x
  s=d+y
  if not s.real>0:return C('nan')
  g=2*y*(-y).exp()/(d*s.sqrt())
  if j==0:return g
  if j==1:return g*d/(s+d*q/4)
  v=(d*q/(4*s)).sqrt()
  return g*v.atan()/v
 z=C.integral(f,0,12,abs_tol=1e-23,rel_tol=1e-23)
 assert z.imag.contains(0) and z.real.rad()<A('1e-15')
 return (z.real+A(0,((-A(144)).exp()/d).upper()))/(8*A.pi()**2)
print('t,16Q,N,e2,A0,A,B,Z,BoverA,passElectric,passA,passRatio')
for t in [1,4,16]:
 d=A(1)/(t*t)
 a0=2*quad(d,0,0)
 z0=quad(d,0,1)
 n=round(float(8/z0));assert abs(n-8/z0)<A('.5')
 e=1/(n*z0)
 for k in [1,4,16,64]:
  q=A(k)/16
  a=2*quad(d,q,2)
  z=quad(d,q,1)
  b=a0-2*a-q*z/2
  assert -b>a and a<a0 and q*z<2*a0
  print(t,k,n,*(tick(x) for x in [e,a0,a,b,z,b/a]),gate(8*e),gate(a/a0),gate(-b/a),sep=',')
