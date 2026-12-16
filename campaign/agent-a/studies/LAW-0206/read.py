from line import *
def vis(m,o,L):
 x=o*o
 def g(t):
  k=(x-t).sqrt()
  z=k*L
  return 3*((z.sin()-z*z.cos())/L**3)
 return sum(w*g(t) for t,w in m if x>t)/G(m,x)
def contrast(y):
 return 2*y/(4-y*y)
def sh(tag,*v):
 print(tag,*[x.str(13) for x in v])
def bound(tag,marg,fac,exp):
 # m independent attempts per setting
 assert marg>0
 bits=''
 for j in range(4,23):
  n=2**j;b=fac*(-exp*n*marg*marg).exp()
  assert b<A('.1') or b>A('.1')
  bits+=('1' if b<A('.1') else '0')
 print(tag,'passes from 16 to 2^22',bits)
 if '1' in bits:
  n=2**(4+bits.index('1'))
  show('n, marginal slack, failure bound',A(n),marg,fac*(-exp*n*marg*marg).exp())
m=spectrum()
def gamma(m,o):return e2*G(m,o*o)/(300*pi)
for o in map(A,['.25','.5','.75','1','1.25','1.5','2']):
 show('gap,rate,rate light',o,gamma(m,o),gamma(m[:1],o))
o=A('1.5');g=gamma(m,o)
s=A(1)/2;ratio=1/A(2).sqrt();p=(ratio*s.log()).exp()
show('rate, reference duration, S survival, M survival',g,-s.log()/g,s,p)
# common multiplicative precision on the two logs
eps=1/A(21)
def margin(x):return min(x-(x.log()*(1+eps)).exp(),(x.log()*(1-eps)).exp()-x)
bound('clock',min(margin(s),margin(p)),4,2)
for o in map(A,['1.5','1.25']):
 for L in map(A,[1,2]):
  f=lambda l:vis(m,o,l)
  v=f(L)
  assert 0<v<1 and A('1.1')*L*(o*o-A('.25')).sqrt()<pi
  pp=(1+v)/(2+v);pm=(1-v)/(2-v)
  assert (pp-pm).overlaps(contrast(v))
  show('gap,L,v,p+,p-,single-pole v',o,L,v,pp,pm,vis(m[:1],o,L))
  delta=min(contrast(f(L*A('.9')))-contrast(v),contrast(v)-contrast(f(L*A('1.1'))))
  bound('ruler',delta,2,1)
 v=f(A(4));show('wide L=4, visibilities at 4,4.5,6,8',v,f(A('4.5')),f(A(6)),f(A(8)))
# a visibility ambiguity at one gap
r=lambda o:vis(m,o,A(2))/vis(m,o,A(1))
u=r(A('1.5'));v=r(A('1.25'))
assert 0<u<v<1
show('visibility needed on shorter arm to mimic longer, residual at second gap',u,v,(v-u)*vis(m,A('1.25'),A(1)))
# Scale both Rabi coefficients as moments of dimension length. Rates scale inversely.
for h in [A(4)/3,A(443)/315]:
 scaled=[(t/h**2,w) for t,w in m]
 assert vis(scaled,o/h,2*h).overlaps(vis(m,o,A(2)))
 assert (h**3*gamma(scaled,o/h)).overlaps(gamma(m,o))
print('co-scaling rivals pass')
# additional search for a wide-arm inverse branch. No independent fitting.
for o in map(A,['1.25','1.5']):
 f=lambda l:vis(m,o,l)-vis(m,o,A(4))
 for i in range(1,150):
  l=A(i)/20+3
  if (l-A(4)).contains(0) or (l+A('.05')-4).contains(0):continue
  if f(l)*f(l+A('.05'))<0:
   show('gap, other arm bracket and differences',o,l,l+A('.05'),f(l),f(l+A('.05')))
   break
 else:print('unresolved wide alias')
