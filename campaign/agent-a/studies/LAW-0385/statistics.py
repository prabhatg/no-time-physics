"""Constants, exact void probabilities, selection, conditional errors, controls."""
from flint import arb as R,ctx
ctx.prec=192
from readers import *
from scipy.stats import binomtest
def oracle():
 for k in range(12):
  X=sprinkle(np.random.default_rng(k),4*(1+k%2),128,False)
  Y=np.vstack([np.array([[.55,-.35+i*.07,0.,0.] for i in range(11)]),X])
  def before(a,b):
   dt=b[:,None,0]-a[None,:,0]
   return (dt>0)&(dt**2>((b[:,None,1:]-a[None,:,1:])**2).sum(2))
  early=X[~before(X,X).any(1)]
  mask=before(early,Y)
  M=np.zeros(len(Y),np.int32);W=np.zeros(3,np.int32)
  n=lib.counts(len(X),X.ctypes.data,len(Y),Y.ctypes.data,M.ctypes.data,W.ctypes.data)
  assert n==len(early) and np.array_equal(mask.sum(1),M)
  assert np.array_equal(W,[np.sum(mask[i]&mask[i+1]) for i in (5,7,9)])
 print('explicit orders 12 passed')
oracle()
Y=np.genfromtxt('trials.tsv',names=True)
for p in [0,1,2]:
 b=4*p;D=b+4
 B=R(6)/(D*(D-1)*(D-2)*(D-3))
 def I(k):return (R(b+1+k)/D).gamma()/(D*B)
 mu=I(1)/I(0);v=I(2)/I(0)-mu**2
 print('p',p,'C,mu,var',*(x.str(12) for x in (I(0),mu,v)))
 if not p:continue
 g=2048
 x=np.arange(g+1)/g
 l=np.clip(x-.5/g,0,.93);r=np.clip(x+.5/g,0,.93)
 hist=g*3**b*(r**(b+1)-l**(b+1))/(b+1)
 sm=gaussian_filter1d(hist,.04*g,mode='constant',truncate=5)
 H=read(times,[.32,.4],lambda z:np.interp(z,x,sm)**.25)[6]
 print('blur H %.9f corrected %.9f'%(H,2**p/sqrt(impulse(p)(0))/H))
 for e in [12,16,20,24]:
  n=2**e
  # Extend moments only after bounding discarded exponential tail.
  t=R(n)**(-R(1)/D)
  pred=sum((-1)**k*comb(3,k)*I(k)*t**(k-3) for k in range(4))
  def empty(d):
   h=R('.5')-d/2
   return (-n*h**(D-1)*(h+D*d/4)).exp()
  y=Y[(Y['p']==p)&(Y['e']==e)]
  s=np.count_nonzero(abs(y['corrected']-1)<.03)
  ci=binomtest(s,32).proportion_ci()
  print(e,'E minima %.6f'%float(pred),'zero40,80',*[z.str(6) for z in [empty(R('.4')),empty(R('.8'))]],'pass',s,'%.5f %.5f'%ci)
for ticks in [350,370]:
 print('later ticks',ticks,'of',600 if ticks==350 else 560,'two-sided flat p %.6g'%binomtest(ticks,600 if ticks==350 else 560).pvalue)
for w in [1.,2.]:
 X=np.array([[1,1/w],[-w,1]])/sqrt(2)
 if w==1:U=X
for V in [X@U,U@X]:
 print('oscillator',fmt([*V[:,1],(np.sum(V**2)-2)/4]))
# One-link thinning, two independent thinnings, finite SJ sign and gauge conjugacy.
from curved import w
def thin(w,p,N):return np.array([sum(comb(n,j)*p**j*(1-p)**(n-j)*w[j] for j in range(min(n+1,len(w)))) for n in range(N)])
assert np.allclose(thin(thin(w,.6,40),.4,40),thin(w,.24,40))
A=np.zeros((8,8),complex)
for i in range(8):
 for j in range(i):A[i,j]=w[i-j-1] if i-j<=6 else 0
def state(A):
 G=np.linalg.inv(np.eye(8)-A)
 d,U=np.linalg.eigh(1j*(G-G.T.conj()))
 return (U*np.maximum(d,0))@U.T.conj()
g=np.exp(.7j*np.arange(8))
M=g[:,None]*g.conj()
assert np.max(abs(state(A*M)-state(A)*M))<1e-8
assert np.linalg.eigvalsh(state(A)).min()>-1e-8
print('thinning composition 40, SJ positive part and gauge covariance on 8-site order passed')
