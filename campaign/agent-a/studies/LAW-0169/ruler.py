"""4D dimensionful overlap ruler and nested count test. No fitted parameters."""
from flint import arb as A,ctx
from fractions import Fraction as F
import sympy as sp, numpy as np
from pathlib import Path
import hashlib,sys
ctx.prec=180
l=F(91,400);p=F(49,400);u=p/l
a=l*l
b=a*u*u*(3-u)/(1+u)
def q(x):return A(x.numerator)/x.denominator
print('l,p,u,a,b',l,p,u,a,b)
# Var of d log(s) via independent count C and symmetric difference D.
r=b/a
rp=2*u*(3-u*u)/(1+u)**2
h=(-1/(1-u)-1/(2*u))/rp
la=(F(1,4)-h*r)/a
lb=h/a
c2=2*b*((la+lb)/2)**2+4*(a-b)*(la/4)**2
assert c2==la**2*(a+b)/4+la*lb*b+lb**2*b/2
def up(x):
 i=int(x.upper().ceil().unique_fmpz())
 assert i>=x and x>i-1
 return i
budget=up(q(c2)*A('1.96')**2*10000)
print('log derivatives',la,lb,'N var',c2,'sd factor',q(c2).sqrt().str(10),'RMS',up(q(c2)*10000),'95',budget)
def ball(A1,B1):
 # u bracketed by monotone r. Inputs exact fractions.
 L,H=F(0),F(1)
 for _ in range(90):
  m=(L+H)/2
  if m*m*(3-m)*A1<=B1*(1+m):L=m
  else:H=m
 U=q(L).union(q(H))
 return q(A1).sqrt().sqrt()*(1-U)/U.sqrt()
# Independent Poisson Bernstein rectangle in C,D with fixed relative tolerance
def margins(e):
 # log s increases in D, dependence on C via a,b bounded separately
 return ball(a*(1-e),b*(1+e)),ball(a*(1+e),b*(1-e))
for e in (F(1,250),F(1,260)):
 print("trial",e,*(x.str(10) for x in margins(e)))
e=F(1,260)
low,high=margins(e)
print('rectangle',e,low.str(12),high.str(12))
assert low>A('.297') and high<A('.303')
mu=min(2*b,4*(a-b))
B=up(A(80).log()*q((2+2*e/3)/(mu*e**2)))
print('95 sufficient',B)
# Independent exact decision for 1% window using monotonicity and bracket endpoint signs in inferred s.
# For any d=s^2, p^2-(2l+d)p+l^2=0. Use squared distances in float64 and compare b/a.
def test(n,rng):
 C=rng.poisson(float(2*b*n),100000)
 D=rng.poisson(float(4*(a-b)*n),100000)
 aa=(2*C+D)/(4*n);bb=C/(2*n)
 ok=(C>0)&(D>0)
 U=np.zeros(len(C));V=U+1
 for _ in range(56):
  M=(U+V)/2
  I=aa*M*M*(3-M)<=bb*(1+M)
  U[I]=M[I];V[~I]=M[~I]
 S=aa**.25*(1-U)/np.sqrt(np.where(ok,U,1))
 hit=ok&(S>=.297)&(S<=.303)
 def exceed(s):
  t=2+s**2/np.sqrt(np.where(ok,aa,1))
  w=2/(t+np.sqrt(t*t-4))
  return bb*(1+w)<aa*w*w*(3-w)
 assert np.array_equal(hit,ok&exceed(.297)&~exceed(.303))
 assert np.min(np.abs(abs(S[ok]-.3)-.003))>1.e-13
 print('N hit failed empty RMSE(valid) mean(valid)',n,hit.sum(),len(hit)-hit.sum(),(~ok).sum(),
       '%.9f %.9f'%(np.sqrt(np.mean((S[ok]/.3-1)**2)),S[ok].mean()))
 return np.stack([C,D,hit.astype(int)],axis=1).astype('<u4').tobytes()
rng=np.random.Generator(np.random.PCG64(169001))
data=b''.join(test(n,rng) for n in (budget,2048))
print('raw digest',hashlib.sha256(data).hexdigest())
allrows=np.frombuffer(data,dtype='<u4').reshape(-1,3)
# Replay publishes seeds and block checksums. Optional local CSV export of all trials.
if '--export' in sys.argv:
 np.savetxt('ruler-records.csv',allrows,fmt='%d',delimiter=',',header='C,D,hit')
blocks=['first_row_0based,mean_elements,hit_count,sha256']
for i in range(0,len(allrows),1000):
 row=allrows[i:i+1000]
 blocks.append(f'{i},{budget if i<100000 else 2048},{row[:,2].sum()},{hashlib.sha256(row.tobytes()).hexdigest()}')
Path('blocks.csv').write_text(chr(10).join(blocks)+chr(10))
# Equal H0, duration and endpoint redshift. Cone volumes differ.
x=sp.Symbol('x')
a0=1/(1+x);a1=a0+x*x*(1-x)*(x-sp.Rational(3,5))/8
def real(expr):
 f,g=expr.as_coeff_Add()
 return q(F(str(f)))+q(F(str(g.coeff(sp.log(2)))))*A(2).log()
print("rejected area weighting",*[sp.integrate(x*x*y**4,(x,0,1)) for y in (a0,a1)])
I=[sp.integrate(x**3*y**4,(x,0,1)) for y in (a0,a1)]
print('integrals',*I)
R=real(I[1])/real(I[0])
print('ratio',R.str(12))
if R<1:R=1/R
d=R-1
print('small mean 3 sigma',up(9/d**2),'two independent 3 sigma',up(9*(1+R)/d**2))
# Chernoff threshold k = ceil(N*(R-1)/ln R); either error <= exp(-N*C).
m=d/R.log();c=m*m.log()-m+1
print('guarantee both tails .00135',up(-A('.00135').log()/c))
