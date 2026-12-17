from heat import val,A,gate,tick
print('t,16Q,steps,AexactRatio,BexactRatio,ZelectricRatio,passAB')
for t in [1,2,4,8,16]:
 for k in [1,4,16,64]:
  d=A(1)/t**2; q=A(k)/16
  a,b,z,s,u=val(t,k)
  for n in [4,16,64]:
   v=[d*(1+q*i*(n-i)/(n*n)) for i in range(n)]
   x=sum(p.expint(2) for p in v)/(n*8*A.pi()**2*d)
   y=sum(p.expint(1) for p in v)/(n*8*A.pi()**2)
   m=val(t,0)[0]-2*x-q*y/2
   assert x>a and m<b and y>z
   print(t,k,n,tick(x/a),tick(m/b),tick(y/z),gate(-m/x),sep=',')
