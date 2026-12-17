from phase import *
print('seed n sign firstBoth maxMin zAtMax z1100minus plus linkFracMinusPlus finalMinLabelFrac finalWrapMinus finalWrapPlus')
from scipy.ndimage import label
def wrap(x):
 # Proxy only. Cut the torus
 # and test for a connected component joining opposite edges of a square.
 a,_=label(x)
 return int(any(set(b[0])&set(b[-1])-{0} for b in (a,a.T)))
for seed in (274,275):
 for mode in [0,1]:
  start,_=launch(signed(initial(seed),mode))
  for n in [144,216]:
   z=np.ascontiguousarray(resample(resample(start,n,axis=1),n,axis=2))
   out=np.zeros((1801,15));evolve(n,2*pi/(n*.01),4,len(out)-1,z,out)
   m=out[:,7:9].min(1);y=z[0];s=y<0
   emit(None,seed,n,mode,200+np.nonzero(m)[0][0]/2 if m.max() else -1,m.max(),200+m.argmax()/2,*out[-1,7:9],sum(np.mean(s!=np.roll(s,1,i)) for i in (0,1))/2,min(s.mean(),1-s.mean()),wrap(y<-.8),wrap(y>.8))
