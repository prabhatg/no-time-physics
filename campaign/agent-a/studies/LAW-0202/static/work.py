from evaluate import *
P=A.pi()
L=14603
M=J(L,0,'total');S=J(L,0,'0')
q=8*P**2/(28*S)
C=2*P**2/(28*M)
b=4*C*(1+J(L,0,'high')/M)
assert 0<q<b<2 and A('1e-9')<C<A('2e-9')
g=((A(3).sqrt()-1)*((A(1)/24).gamma()*(A(11)/24).gamma())**2/(192*P**3))
assert A('.25')<g<A('.26')
def ticks(x,n=12):
 t=x*10**n
 return (int(t.lower().floor().unique_fmpz()),int(t.upper().ceil().unique_fmpz()))
def forcebounds(r):
 # ratio to 1/[4π r(r+1)] for a unit pole
 w=A(3).acosh() # y=4
 assert w>1
 t=A(r)
 assert 2*(A(1).cosh()-1)<A(6)/5
 # retain only omega <= 0.9, y<1
 assert 2*(A('.9').cosh()-1)<1
 tail=(-t*9/10).exp()
 lower=1-(t+1)*tail
 upper=1+A(2)/5*6*(t+1)/t**3+4*P*t*(t+1)*tail
 return lower,upper
if __name__=='__main__':
 print('G3',*ticks(g))
 for v in [A(1)/8,4*P/137]:
  old=-(1-3*(1-(-v/32).exp())/8).log()/4
  print('static, floor, ratio',*(i for x in [v*g/2,old,v*g/(2*old)] for i in ticks(x)))
 for key,x in [('q',q),('C',C),('b',b),('deep',J(L,0,'-2.25')/(16*P**2)),('shallow',J(L,0,'-3.9601')/(16*P**2))]:
  print(key,*ticks(x,18))
 for name,Q,T,B in [('Maxwell',A(1)/8,0,A(1)/8),('atom',q,C,q),('vertex',q,C,b)]:
  for Z in ['0.0625','0.25','1','4']:
   z=A(Z)
   work=4*P**2/(28*z*J(L,0,Z)) if name=='vertex' else (T+Q/z)/2
   print('work',name,Z,*ticks(work))
  for k in [4,8,12,16,20,24,32,40,64,80]:
   a=A(1)/2**k
   lo=(T/a**2+Q*g)/(2*a)
   hi=(T/a**2+B*g)/(2*a)
   r=16*2**k
   f,F=forcebounds(r)
   u,U=forcebounds(r//2)
   y=2*a.asinh()
   h=F+4*(B-Q)/Q*(-y*r/2).exp()*U
   assert f>A('.99') and h<A('1.01')
   print('static',name,k,*ticks(lo)[:1],*ticks(hi)[1:],*ticks(f)[:1],*ticks(h)[1:])
