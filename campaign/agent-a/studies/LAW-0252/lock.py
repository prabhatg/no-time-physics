import sys,ctypes as ct,numpy as np
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL(sys.argv[1]).run
f.argtypes=[ct.c_int,ct.c_int,ct.c_double,ct.c_double,P,P]
f.restype=None
x=np.random.default_rng(252541).standard_normal((4096,6))
print('case steps time R se mixed mean6Ssq fields sumEffectiveE2 dissipation birth n total')
for a,m in [(0,0),(1,0),(10,0),(100,0)]+[(0,m) for m in (200,400,600,800,1200)]:
 for steps in [128,512]:
  o=np.zeros((len(x),9,8))
  f(len(x),steps,a,m,x,o)
  for t,s in zip([-6,-5,-4,-3,-2,-1,-.5,-.25,0],o.transpose(1,0,2)):
   z=s.mean(axis=0);b=s.reshape(16,-1,8).mean(axis=1)
   assert np.all(np.isfinite(z))
   print(('A'+str(a) if a else 'D'+str(m)),steps,t,*['%.10g'%u for u in [z[1]/z[0]**2,(b[:,1]/b[:,0]**2).std(ddof=1)/4,*z]],flush=True)
