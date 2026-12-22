"""Extract sufficient scores from NuFIT 7.0 and 6.1; pass a directory with 8 xz files."""
import numpy as np, lzma, hashlib, sys
from pathlib import Path
from io import StringIO
from scipy.integrate import trapezoid
hashes=['58b113927c13f55925558e1ef0a598b357a237cde5c466b9f660cc08569970f6','6e14ce52503d053ce4d8d0171ffecae24c2dd3dc41be99c3c5c952f321331f16','c74bd6df84297a8429cd3b9e1239751cd0762756f1ec0c2a31248d78570b26e4','d92fbd1886a85738080a394a6af513ec1ac49d5e474a6517cada0c2c6f3b96b2']
print('grid min s_lo s_hi n_s n_phase d90 d270 Z Zhalf uniform_theta max_edge min_s05')
for ver,hs in [('70',['4d3532a625073b95f6be5538d3894a38cae77e464b88ee957505d6b75413d8ba', 'a85941762a81c31f80f00cb029d3129209e44f9aeaec81b67111cd4c8a527f9b', 'ae447139816ed88d27b68620b3a7c576d5ca2ce1a58eb4a5555a72e10bb29e69', '5c85a0b87b836809d851067732e5e8b88cc153cb0a4c8b5bd120f9de84f6eb27']),('61',hashes)]:
 for name,sha in zip(['off-NO','off-IO','yes-NO','yes-IO'],hs):
  f=Path(sys.argv[1])/(('v'+ver+'.release-TB'+name+'.txt.xz'))
  assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
  z=lzma.decompress(f.read_bytes()).decode().split('# T23/DCP projection:')[1].split('\n',1)[1].split('#')[0]
  a,b,c=np.loadtxt(StringIO(z)).T
  u,v=np.unique(a),np.unique(b)
  assert len(u)*len(v)==len(c)
  C=c[np.lexsort((b,a))].reshape(len(u),len(v))
  mi=C.min()
  C-=mi
  def at(y):return C[u==.5][:,v==y].item()
  assert v[0]==-180 and v[-1]==180
  P=np.exp(-C/2)
  def mean(f,s=1):
   return trapezoid(trapezoid(f[::s,::s],v[::s],axis=1),u[::s])/360
  vals=[mi,u[0],u[-1],len(u),len(v),at(90),at(-90),mean(P),mean(P,2),
        mean(P/(np.pi*np.sqrt(u*(1-u)))[:,None]),P[[0,-1]].max(),C[u==.5].min()]
  print(ver+name,*('%.11g'%x for x in vals))
