from loop import *
# variable k in electron units. eta=alpha/pi, not bare fraction.
me=A('.00051099895069')
electron=me*(8*A(2).log()/3/(2*pi)).sqrt()/A('1.22089e19')
C0=A('43.59818447443','4e-12')
light=[(A(1),A(1)),(A('206.7682830'),A(1)),(A('3477.23'),A(1))]
for v,n in [('.35',6),('1.5',4),('4.8',1),('173',4)]:
 light.append((A(v)/me,A(n)/3))
ctx.prec=300
def small(y,a,scalar=False):
 z=y*y/(4+y*y)
 if abs(z)<A('0.001'):
  v=C(A(0,2*abs(z)**10),A(0,2*abs(z)**10))
  for i in reversed(range(1,11)):
   v=z*(v+1/A(2*i+1)-(0 if scalar else 1/A(3*(2*i+3))))
  return v
 return asp(y/2,a)*(y*y+4).sqrt(a)/y-1 if scalar else vp(y,a)
def full(k,a,H):
 y=k/H
 v=y/(y*y+4).sqrt(a)
 return sum(r*small(k/m,a) for m,r in light)+5*small(y,a,True)
def limit(H):
 Y=eta*full(C(hi),False,H).real
 assert Y<A('.5')
 pr('truncated proxy Pi at top',Y)
 def timelike(b):
  def kernel(m,typ):
   if m==1 and b==1:return A(8)/9
   x=(b/(m*m-b)).sqrt()
   u=1-x.atan()/x
   return u if typ==1 else (1+1/(3*x*x))*u-A(1)/9
  w=sum(r*kernel(m,0) for m,r in light)+5*kernel(H,1)
  return w+A(0,'1e-39')
 for b in [A(1),(1-alpha**2/8)**2]:
  P=timelike(b)
  pr('timelike P, bubble coefficient, factor',P,A('.8140573','.00000031')*P,1/(1+eta*P))
 # Contact or heavy-row remainder in the polarization bounded by 1e-40 k² (units of α/π)
 # and use |K| area <1e7 to allow for sign changes.
 H=H.mid()
 I=integ(lambda k,a: K(k,a)*full(k,a,H)/k**2,lo+2/hi**2+A('1e-13'))
 def dressed(k,a):
  y=full(k,a,H)
  return K(k,a)*y/(k*k*(1-eta*y))
 J=integ(dressed,lo+2/hi**2+A('1e-13'))
 assert abs(J/I-1)<A('.01')
 pr('first, resummed, ratio-1, width fraction, dressed para A',I,J,J/I-1,J*eta**2,pi**2/4-5+eta*J)
for v in [A('53.936179716','1e-9'),A('127.590264664','1e-9')]:
 print('input extra M',v.str(13))
 limit(v/me)
pr('m_e² C0',C0*electron**2)
J=A('8.268135533878','2e-13')
pr('contact width fraction removed',eta*C0*electron**2*J)
pr('orthobox difference equal-mass scattering only',A(1152)/625*A('.8140573','.00000031')*eta)
