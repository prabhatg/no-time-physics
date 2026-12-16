from flint import arb as A,acb as C,ctx
ctx.prec=228
alpha=1/A('137.036')
pi=A.pi()
eta=alpha/pi
def asp(t,a):return (t+(1+t*t).sqrt(a)).log(a)
def K(k,a):
 r=k*k
 return -k*(r*r-4)/2*(1-k/(r+4).sqrt(a))+2*k**3*(r-2)/(r+2+(r*r+4).sqrt(a))+2*(r+2)/k*(2*asp(k/2,a)-asp(r/2,a))
def vp(k,a):
 x=k/(k*k+4).sqrt(a)
 return ((3*x*x-1)*asp(k/2,a)/x**3+1/x**2-A(8)/3)/3
def integ(f,e):
 s=0
 for j in range(-46,25):
  l=A(2)**j
  w=C.integral(f,l,2*l,abs_tol=1e-17,rel_tol=1e-16)
  assert w.imag.contains(0) and w.is_finite(),(l,w)
  s+=w.real
 print('integral',s.str(18),flush=True)
 return s+A(0,e)
lo=A(2)**(-46);hi=A(2)**25
def pr(tag,*v):print(tag,*[x.str(14) for x in v],flush=True)
if __name__=='__main__':
 Ap=integ(lambda k,a:(K(k,a)-4)/(k*k),1000*lo+7/hi**4)-4/hi
 pr('para coefficient, difference', Ap,Ap-(pi**2/4-5))
 assert (Ap-pi**2/4+5).contains(0) and Ap.rad()<A('1e-9')
 J=integ(lambda k,a:K(k,a),5*lo+13/hi**2)
 pr('local integrated K',J)
 I=integ(lambda k,a:K(k,a)*vp(k,a)/k**2,lo+1/hi**2)
 pr('electron VP',I)
 assert abs(I-A('.4468'))<A('.004468')
 print('VP difference in quoted .6 ppm-coefficient units',((I-A('.4473430'))/A('.0000006')).str(8))
