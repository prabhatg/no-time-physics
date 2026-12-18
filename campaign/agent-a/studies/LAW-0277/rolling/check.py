import sys
import numpy as np
raw=np.loadtxt(sys.argv[1]).reshape((5,2,4,13))
saved=np.loadtxt("finite.log").reshape(raw.shape)
assert np.isfinite(raw).all()
# Skip rapidly oscillating phase in the comparisons, bound its magnitude.
idx=[0,1,2,3,4,5,6,8,10]
np.testing.assert_allclose(raw[...,idx],saved[...,idx],atol=1e-5,rtol=1e-8)
assert np.max(np.abs(raw[:,0,:,4:7]-raw[:,1,:,4:7]))<.001
assert np.max(raw[...,11])<1e-7
assert np.max(abs(raw[...,12]))<1e-5
assert np.max(abs(raw[...,7]))<.001
assert np.max(abs(raw[:,:,0,8]-1))<.1
assert np.max(abs(raw[...,9]-saved[...,9]))<.001
assert abs(raw[1,1,2,4])<.01 and abs(raw[1,1,2,5]-1)<.01
assert abs(raw[3,1,2,4])>.1 and abs(raw[3,1,2,5]-1)>.01
back=np.loadtxt(sys.argv[2],skiprows=1).reshape(5,2,3,6)
np.testing.assert_allclose(back[...,:5],np.loadtxt("earlier.log",skiprows=1).reshape(back.shape)[...,:5],rtol=1e-6)
np.testing.assert_allclose(back[:,0,:,4],back[:,1,:,4],rtol=1e-6)
assert back[...,5].max()<1e-7 and back[:,:,2,4].min()>3.9e9
print("Finite charge forward, refinement and backward expansion checks passed")
