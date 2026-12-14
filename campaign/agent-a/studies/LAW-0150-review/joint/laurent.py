"""Exact seventh projection with sparse Laurent polynomials over QQ."""
from motion import *
from sympy.polys.rings import ring
def fastres(d,*terms,rows=range(26)):
 V=[combo(t).col_join(sh[i]) for i,t in enumerate([a,*terms])]
 syms=sorted(set.union(*(z.free_symbols for z in V))|{normal},key=str)
 R,*_=ring(syms,s.QQ)
 def poly(f):
  out={}
  for t in s.Add.make_args(s.expand(f)):
   c,t=t.as_coeff_Mul()
   if not c:continue
   power=t.as_powers_dict()
   assert set(power).issubset({s.S.One,*syms})
   out[tuple(int(power[i]) for i in syms)]=s.QQ.convert(c)
  return R.from_dict(out)
 Z=[list(map(poly,vv)) for vv in V]
 @lru_cache(None)
 def val(m,o):
  if not m:return R.one if o==0 else R.zero
  return sum((Z[i][m[-1]]*val(m[:-1],o-i) for i in range(min(o+1,len(V))) if Z[i][m[-1]]),R.zero)
 q=[R.zero for j in range(26)]
 for n1 in range(3,d+1):
  for i,m,t in table(n1):
   if i in rows:
    z=val(m,d-n1)
    if z:q[i]+=s.QQ.convert(t)*z
 for l in open('mixed.dat'):
  t,i,k0,_,idx,c0=map(int,l.split())
  if idx in rows and t==0 and d>=5 and d-5<len(V):
   q[idx]+=poly(normal*s.Rational(c0,144)*[a,*terms][d-5][k0])
 return s.Matrix([z.as_expr() for z in q])
if __name__=='__main__':
 zero(fastres(5,b,s.zeros(26,1))-Q)
 print('VERIFIED second polynomial implementation on fifth')
