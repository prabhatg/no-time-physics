"""Independent numerical inversion from collective line positions and weights."""
import numpy as np
def test(t,aa,bb):
    g=np.sqrt(aa)
    beta=np.array(bb)
    mass=np.eye(len(aa)+1)
    mass[0,1:]=g
    mass[1:,0]=g
    invroot=np.diag(1/np.sqrt([t,*bb]))
    z,U=np.linalg.eigh(t*invroot@mass@invroot)
    assert np.all(z>0)
    weights=U[0]**2
    assert abs(sum(weights)-1)<1e-12 and abs(z@weights-1)<1e-12
    v=weights@((z-1)**2)
    predicted=1/(1-v/3)
    static=np.diag(beta)-t*np.outer(g,g)/3
    observed=1+(t/3)*g@np.linalg.solve(static,g)
    assert abs(predicted-observed)<1e-12
    if t==12:print('omega',np.sqrt(t/z),'weights',weights,'v',round(v,9),'R',round(predicted,9))
np.set_printoptions(precision=7)
labels=[8,12,16,24,32,48,64]
for a,b in [([.25],[4]),([.25,.125],[4,9])]:
    for t in [1,2,4,8,12]+[4*j*np.sin(np.pi/L)**2 for L in labels for j in range(1,4)]:
        test(t,a,b)
print('52 spectral/static comparisons within 1e-12')
logs=np.log(2*np.sin(np.pi/np.array(labels)))
info=sum((logs-logs.mean())**2)
print('profile Fisher times sigma²',round(info,9),'standard error at sigma=.1',round(.1/np.sqrt(info),9))
# Perturbative derivative of ln R with respect to the improvement coefficient
t=np.array([1.,2.,4.,8.,12.])
a=.25
d=4-a*t/3
slope=2*a*t*t/(3*d)
print('dlogR/db',slope,'profile vs unknown gain',round(sum((slope-slope.mean())**2),9))
# open midpoint and complete energy vs rest mass
H=np.diag(np.full(5,3.0))-np.diag(np.ones(4),1)-np.diag(np.ones(4),-1)
X=np.diag(np.arange(5))
D=(H@X+X@H)/2
assert np.array_equal(H@D-D@H,(H@H@X-X@H@H)/2)
print('two-site separation element',int((H@D-D@H)[0,2]))
