from scan import *
import magnetic
from math import factorial
from flint import ctx
ctx.prec=640
# LAW-0213/species/bounds.py with identical input intervals
l=A('.12628076171');r=A('.12628076172')
a=A('1.90506925657');b=A('1.90506925659')
def rapid(x,y):return magnetic.balance(18,x,y)[1][-1][-1][3]
H=rapid(l,a).union(rapid(r,b))
def heavy(U,G):
 out=[]
 for count,x in [(52,G),(18,H)]:
  beta=x.lower().tanh().union(x.upper().tanh())
  out.append((U*(1-beta*beta),U,beta,x,A(count)/6,A(0)))
 return out
def total(U):
 return vis(U)[3]+heavy(U,a.union(b))
def shear(U):
 return sum(u*parts(v,x,j,d)[0] for _,u,v,x,j,d in total(U))-L
assert shear(l)<0<shear(r)
rows=total(l.union(r))
rho=P/2+sum(u*u*parts(y,x,j,d)[1] for _,u,y,x,j,d in rows)
def wave(z):
 # all t supports change monotonically with visible top
 extra=rows[-2:]
 x=J(z.lower(),vis(r)[3]+extra)
 y=J(z.upper(),vis(l)[3]+extra)
 return 1-z*x.union(y)/B
def orig_pair(z):return 3+wave(4*z)-4*wave(z)
def root(f,g):
 u=A('1e-7');w=A(1)
 for _ in range(44):
  x=(u+w)/2
  if f(x*x)>g:w=x
  elif f(x*x)<g:u=x
  else:break
 assert f(u*u)<g<f(w*w)
 return u.union(w)
coeff=[]
for i in range(1,203):
 y=A(i+1)/2
 coeff.append((y.gamma()/pi.sqrt()/4**i/factorial(i-1)/factorial(i),y.digamma()/2-A(4).log()-A(i).digamma()-A(i+1).digamma()))
err=2*sum(coeff[i-1][0]*100**i*(50*i**3) for i in (201,202))
assert err<A('1e-140')
def transfer(z,corr):
 assert z>0 and z<100 and abs(z.log())<40
 x=A(0)
 for j in range(200,0,-1):
  c,b=coeff[j-1]
  v=z.log()+b
  if corr:v=v*(j-1)**2+2*(j-1)
  x=x*z+c*v
 return 1+z*x+A(0,err)
def run():
 global one,two
 one=root(lambda z:1-wave(z),A(1)/101)
 two=root(orig_pair,A('.05'))
 pr('91-group rho, first & paired reference k/MP',rho,one/MP,two/MP)
 pr('series absolute tail',err)
 # white source Poisson norm per cone shell
 def moment(j):return (A(j)+A(1)/2).gamma()/pi.sqrt()/factorial(j)
 pr('signed-to-empty noise variance',16*moment(0)+144*moment(1)+64*moment(2))
 for ns in ['4.67328653325','.2720096302','100','10000','1000000','100000000']:
  n=A(ns);a=(n*pi/24).sqrt()
  pr('density, a, ordinary IR deficit slope, compensated',n,a,P/B-1/(4*a*pi.sqrt()),P/B)
  for corr in [False,True]:
   def line(Q):
    f=transfer(Q/a,corr)
    assert f>0
    return wave(Q/f)/f
   def paired(z):return 3+line(4*z)-4*line(z)
   print('compensated',corr)
   for v in ['.001','.01','.1','1','4','16']:
    z=A(v);x=line(z)
    pr('Q='+v+' F Xg Xn fractional error',transfer(z/a,corr),wave(z),x,x/wave(z)-1)
    if v=='4':assert x<A('.99')*A('.1255112985611')
   for label,p,fun in [('first',one,lambda z:1-line(z)-A(1)/101),('paired',two,lambda z:paired(z)-A('.05'))]:
    left=fun((A('.99')*p)**2);right=fun((A('1.01')*p)**2)
    assert not left.contains(0) and not right.contains(0)
    pr(label+(' bracket' if left<0<right else ' no bracket'),left,right)
if __name__=='__main__':run()
