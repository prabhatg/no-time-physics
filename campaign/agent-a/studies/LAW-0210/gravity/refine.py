import z3 as z
q=z.RealVal
p=z.Real('p')
a=1/q('137.036');pi=q('3.141593')
v=a*a/4
y=p*p+v
mid=q('.0002')+2*a*q('.19')
# arctan(w) >= w/(1+w^2) by differentiation so when w=k/p,
# 2a atan(p/k)/p <= pi*a/p - a^2/(p²+v)
for delta in ['.001','.0002','.0001']:
 s=z.SolverFor("QF_NRA");s.set(timeout=10000)
 s.add(p>0,p<=q('.014'))
 c=(p*p-p**4/4+(1+q(delta))*v)*(1+2*y)-y-mid*y*y
 s.add(c<4*y*y,c*p<pi*a*y*y-a*a*p*y)
 r=s.check()
 print(delta,r)
 if delta==".0001":
  s.add(p==1/q(128));assert r==s.check()==z.sat;print("witness 1/128")
 else:assert r==z.unsat
