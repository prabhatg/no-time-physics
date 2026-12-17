from pole import *
def run(tag,j):
 m=Model(tag,j)
 x,d,c=m.solve();R=1/d
 print('model',tag,j)
 join(d*R,C(1))
 out('missing norm abs, omitted V abs',abs(m.free*R-1),abs(m.components(x)[0][1]*R-1))
 for P in [0,5,6,8]:
  for Q in [0,A('.25'),1,4]:
   E=(x+P**2+Q/4).sqrt()
   # Breit with common boost parallel to z, transfer along x. Minkowski +---
   kp=x+Q/2
   H=-x*d
   t00=R*(d*(2*E*E-kp)-H)
   tzz=R*(d*(2*P*P+kp)+H)
   txx=R*(d*(-Q/2+kp)+H)
   join(t00,2*(x+P**2));join(tzz,C(2*P*P+Q/2));join(txx,C(0))
   if Q==0:join(t00,2*E*E)
   print('moving',P,Q,abs(txx).upper()<A('1e-22'))
 for q,r in [(A('.25'),A(1)),(A(1),A(4))]:
  # non-coincident legs away from the cut. Check finite metric insertion
  # by directly eliminating the canonical channel modes before any projection.
  s=-q;t=-r
  Ks=[];Kr=[];Cs=[];Hs=[]
  for z in m.channels:
   L=z.physical(C(s));K=z.physical(C(t))
   Ks.append(L);Kr.append(K)
   a=z.a;b=z.b
   def integrand(v,an,mode):
    u=1-v*v
    if not u.real>0:return C('nan')
    T=(a-b*v*v)/u
    M=T if z.fermion else (T-a)*(T-b)**2/T
    # H multiplies minus the metric.
    return z.W*2*(a-b)*v*v*M/(u*u*(T-s)*(T-t))*(T-s-t if mode else 1)
   Cs.append(quad(lambda v,an:integrand(v,an,0),z.y))
   Hs.append(quad(lambda v,an:integrand(v,an,1),z.y))
  h=sum(Hs)-c;D=sum(Cs);X=sum(Ks)-c;Y=sum(Kr)-c
  join(D,(X-Y)/(s-t));join(D*s+h,X);join(D*t+h,Y)
  out('q,r,F(-q),F(-r),divided,H,miss-no-contact,TT magnitude',q,r,X.real,Y.real,D.real,h.real,abs(c/X),2*q*r*D.real/(q+r))
if __name__=='__main__':
 for tag in [150,199]:
  for j in [2,4]:run(tag,j)
