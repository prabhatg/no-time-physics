from flint import arb as R,ctx
for bits in [128,192]:
 ctx.prec=bits
 e=R('.5').union(R('.499999999'))
 k=R('.4')+R(0,'1e-9')
 y=(1+R(0,1)*e.sqrt()).sqrt().sqrt()
 # coarse ball exponentiation near lower edge can be lossy, use direct endpoints
 yl=(1-R('.5').sqrt()).sqrt().sqrt()
 yu=(1+R('.5').sqrt()).sqrt().sqrt()
 assert yl>R('.735') and yu<R('1.144')
 assert yl**3-R('2e-12')>R('.39') and 2*R.pi()/R('.39')<17
 assert R('2e-12')*24*17<R('1e-9')
 assert 1/(8*e.sqrt()*yl**3)<1
 assert 3*yu**2+R('.002')<5
 assert (42*yu**5+6*yu)/4<24
 # g_y p below 1e-11. |k²-k0²| below 1e-9.
 assert abs(k**2-R('.16'))<R('1e-9')
 assert 6*yu**5*R('5e-13')/4<R('1e-11')
 assert (7*yu**6+3*yu**2)/4+R('.16')<6
 delta=R('26e-9')/R('.39')+R('5e-9')*6/R('.39')**2+R('2e-12')/R('.39')
 n=2048
 w=2*R.pi()/n
 L=R(0)
 for j in range(n):
  t=(j+R('.5','.5'))*w
  a=(1-R('.5').sqrt()*t.cos()).sqrt().sqrt()
  L+=abs(R('.84')-(7*a**6-3*a**2)/4)/(2*a**3)*w
 E=2*R.pi()*delta
 loss=E*(L+E).exp()
 print(bits,L.str(10),delta.str(8),loss.str(10),R('2.4')**24)
 assert loss<R('.05') and R('2.4')**24>10**9
