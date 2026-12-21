# Exploratory finite-flight correction. Arb series verified against an analytic integral.
from flint import arb as A,ctx
ctx.prec=360
def fmt(x): return x.str(11,radius=False)
G=A('6.67191e-11')
k=A('1.61e7')
M=A(100)
T=A(1)/10
for R in [A(1)/5,A(2)/5]:
 F=k*G*M*T*T/R**2
 for v in [A('0.012'),A('0.08')]:
  x=v*T/R
  # integral of the triangular acceleration sensitivity, R initial
  def bias(q):
   return ((1+q)**2/(1+2*q)).log()/q**2
  pair=(bias(x)+bias(-x))/2
  # independent power series by integrating sensitivity moments
  approx=sum((2**(2*j+2)-2)*x**(2*j)/(2*j+2) for j in range(12))
  bound=4*(2*x)**24/(1-(2*x)**2)
  assert abs(pair-approx)<bound
  assert pair>1
  print('R v F(rad) forward reverse mean residual ppm tail<1e-20',*[fmt(y) for y in [R,v,F,bias(x),bias(-x),(pair-1)*10**6]],bound<A('1e-20'))
  print('passes pair-only 1000 ppm',bool(pair-1<A('.001')))
  print('bounded full correction 1000 ppm',bool(abs(pair/approx-1)<A('.001')))
# Common force scale uncertainty (linearized), phase unwrapping not assumed away in hardware
print('source-G fractional reference',fmt(A('0.00099')/A('6.67191')))
# Unknown drift inferred only from signed runs. No launch-speed input to inversion.
def ratio(x):
 if x==0:return A(1)
 return bias(x)/bias(-x)
def invert(z):
 l,r=A(0),A(1)/4
 assert ratio(l)>z and ratio(r)<z
 for _ in range(96):
  u=l+(r-l)/3
  w=l+2*(r-l)/3
  if ratio(u)>z:l=u
  elif ratio(w)<z:r=w
  else:raise ValueError('precision')
 return l,r
for x in [A(3)/1000,A(6)/1000,A(2)/100,A(4)/100]:
 for d in [A(0),A(1)/10000]:
  z=ratio(x)
  l=invert(z*(1+d)/(1-d))[0]
  r=invert(z*(1-d)/(1+d))[1]
  # A is decreasing so divide observed forward amplitude by its largest then smallest values
  low=bias(x)/((1+d)*bias(l))
  high=bias(x)/((1-d)*bias(r))
  assert l<x and x<r and low<1 and high>1
  assert high-low<A('.001')
  print('x, per-shot fraction limit, drift bounds, amplitude range',*[fmt(i) for i in [x,d,l,r,low,high]])
# Matched two-speed cloud masquerading as one sharp velocity in both runs
def cloud(scale):
 return [sum(bias(a*scale*j) for a in [A(1)/100,A(7)/100])/2 for j in [1,-1]]
f,b=cloud(A(1))
l,r=invert(f/b)
amp=f/bias(l)
assert amp>A('1.001')
# point rival can fit both at R, misses at 2R because both speeds halve in x
f2,b2=cloud(A(1)/2)
print('two streams matched x, amplitude ratio, held-out true/point at double range',
      *[fmt(i) for i in [l,amp,f2/(amp*bias(l/2)),b2/(amp*bias(-l/2))]])
assert f2/(amp*bias(l/2))<A('.999')
