import numpy as np
from scipy.io import loadmat
from scipy.linalg import eigvalsh
from scipy.special import softmax
def eig(v):
 n=len(v)+1; Z=np.arange(2**n);P=np.array([int(k).bit_count() for k in Z])
 for k in range(n+1):
  S=Z[P==k]
  H=np.zeros((len(S),len(S)))
  for i,b in enumerate(v):
   flip=((S>>i)^(S>>(i+1)))%2
   H[np.arange(len(S)),np.searchsorted(S,S^(flip*(3<<i)))]+=b*.5
  yield eigvalsh(H)
e=loadmat('EntropyDelta1p0.mat',simplify_cells=True)
for t in ['GS']:
 d=loadmat('BetaVsJDelta1p0%s.mat'%t,simplify_cells=True)['datasubsys']
 y=np.array([row[1] for g in e[t+'Expdata'] if g.size>0 for row in np.atleast_2d(g) if row[0]==12])
 u=[]
 for r in d.T:
  H=np.concatenate(list(eig(r[1:-1])))
  def f(b):
   p=softmax(-b*H);return -p@np.log(p)
  u.append([f(b) for b in [.25,1,4]])
 u=np.array(u)
 y=y[::-1]
 assert np.max(abs(y-u[:,1]))<.00006
 assert np.allclose(d.std(axis=1,ddof=1),loadmat('BetaVsJDelta1p0GS.mat',simplify_cells=True)['stddata'])
 x=np.arange(13)
 x=2*x*(12-x)/12/np.pi
 t=x@d/(x@x)
 print('17 windows slope range %.6f %.6f'%(min(t),max(t)))
 print('entropy means at multipliers .25,1,4',*(format(v,'.7f') for v in u.mean(0)))
 print('max absolute entropy error %.7f'%np.max(abs(y-u[:,1])))
# Projection minimizing D(released reconstructed state || geometric Gibbs).
from scipy.special import logsumexp
from scipy.optimize import brentq
from scipy.linalg import eigh
j=np.arange(1,12)
x=2*j*(12-j)/12/np.pi
beta=loadmat('GroundStateBetas.mat',simplify_cells=True)['databulk'][4][1:-1,1]
def ops(b):
 for k in range(13):
  S=np.array([z for z in range(4096) if z.bit_count()==k])
  M=np.zeros((len(S),len(S)))
  for i,h in enumerate(b):
   swapped=S^((((S>>i)^(S>>(i+1)))&1)*(3<<i))
   M[np.arange(len(S)),np.searchsorted(S,swapped)]+=h/2
  yield M
E=[]; obs=[]
for A,B in zip(ops(beta),ops(x)):
 vals,V=eigh(A)
 E.extend(vals)
 obs.extend(((B@V)*V).sum(axis=0))
E=np.array(E)
Y=np.concatenate(list(eig(x)))
p=softmax(-E)
S=logsumexp(-E)+p@E
b=p@obs
opt=brentq(lambda t:softmax(-t*Y)@Y-b,.01,40)
print('fit entropy %.8f'%S)
for t in (0,2*np.pi,10.22926914,opt):
 D=t*b+logsumexp(-t*Y)-S
 print('theta %.8f D_nats %.8f'%(t,D))
