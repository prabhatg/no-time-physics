from cuts import *
def calc(us,fn):
 val=A(0)
 for i,(a,s,d) in enumerate(rows):
  v=beta(i,us[i])
  if v==0:continue
  def f(y,ana):
   u=1-y*y
   if not u.real>0:return C('nan')
   t=a/u
   T=((s-2*d)*y**5+5*d*y**3)/30
   J=((s-2*d)*y**3+6*d*y)/3
   return fn(t,T,J)*2*a*y/(u*u)
  z=C.integral(f,0,v,rel_tol=1e-50,abs_tol=1e-50)
  assert z.imag.contains(0)
  val+=z.real
 return val
