from evaluate import *
print('n,L,N,F4,e2,contact,invG,trace,deepRatio,weakRatio,work1,work2,run1_16,run1_4,run1,run4,pass')
for n in [7,8,10,0]:
 for L in ([8,16,64] if n else [8192,16384,65536]):
  def j(t):return J(L,n,t)
  pi=A.pi()
  m,b,s=j('total'),j('0'),j('stress')
  assert (m-b-s).contains(0) and s>0
  N=round(float(64*pi*pi/b));assert abs(N-64*pi*pi/b)<.5
  e=8*pi*pi/(N*b)
  d=2*pi*pi/(N*m)
  ig=N*s/(3*pi)
  assert (3*ig-2*pi/d+8*pi/e).contains(0)
  y=j('trace')/(2*s)
  assert y<1 or y>1
  vals=[norm(L,n),e,d,ig,y,j('-2.25')/b,j('-3.9601')/b]
  vals.extend(4*pi*pi/(N*A(z)*j(z)) for z in ['1','4'])
  assert j('high')>0
  checks=[gate(e*8)]
  for z in ['0.0625','0.25','1','4']:
   r=(A(z)/(4+A(z))).sqrt()
   c=(b-j(z))/(2*(r.atanh()/r-1))
   vals.append(c);checks.append(gate(c))
  print(n,L,N,*(tick(x) for x in vals),sum(checks),sep=',',flush=True)
