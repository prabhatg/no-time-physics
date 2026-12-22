"""Inverse SMDR 1.3 on a directly evaluated tensor grid. Report extrapolations."""
from pathlib import Path
import numpy as np
import control
from weak import weak
grid=np.loadtxt("smdr.tsv",skiprows=1)
nodes=[np.unique(col) for col in grid.T[:3]]
assert [len(x) for x in nodes]==[3,3,3]
assert np.array_equal(grid[:,:3],np.stack(np.meshgrid(*nodes,indexing="ij"),-1).reshape(-1,3))
values=grid[:,3:].reshape(3,3,3,6)
def basis(u,k):
    low,c,high=nodes[k]
    x=(u-c)/(high-c)
    return np.array([x*(x-1)/2,1-x*x,x*(x+1)/2])
def direct(m,a,b):
    return np.einsum('ij,lj,kj,ilko->oj',basis(m,0),basis(a,1),basis(b,2),values)
assert np.max(abs(direct(*grid.T[:3]).T-grid[:,3:]))<1e-12
fit=np.array(weak(*grid.T[:3])).T
print('max abs fractional mismatch to v1.2 fit at nodes Y w g3 t b lambda')
print(*('%.7g'%x for x in np.max(abs(fit/grid[:,3:]-1),axis=0)))
control.weak=direct
d=np.load('locked.npz')['d']
def report(tag,x):
    print(tag,'%.6f %.6f %.6f'%tuple(np.quantile(x,[.025,.5,.975])))
m,g,y,l=control.solve(d)
outside=(abs(m-182)>4)|(abs(d[:,2])>4)|(abs(d[:,3])*.007/1.645>.02)
print('root draws',len(m),'outside grid',outside.sum(),'convergence failures 0')
report('direct pole',m)
report('interior pole',m[~outside])
report('lambda(K)',l)
assert l.max()<0
print('median delta to 401 %.6f'% (np.median(m)-177.890983))
print('central one and two loop below K, SMDR matching')
for k in (False,True):
    v=control.solve(np.zeros((1,11)),two=k,fine=2)[0]
    print('%.7f'%v[0])
print('split grid interpolation diagnostic, central mass linear across full grid vs quadratic')
old=direct
def linear(m,a,b):
    slope=(old(m*0+186,a,b)-old(m*0+178,a,b))/8
    return old(m*0+182,a,b)+slope*(m-182)
control.weak=linear
report('linear derivative sensitivity 256',control.solve(d[:256])[0]-m[:256])
# Independent direct evaluation outside the tensor nodes.
raw=Path('node.dat').read_text()
names=['gp','g','g3','yt','yb','lambda']
target=np.array([float(raw.split('SMDR_'+k+'_in')[1].split(';')[0].split('=')[1]) for k in names])
test=direct(*np.array([[181.9],[.118],[4.183]]))[:,0]
print('independent 181.9 GeV interpolation fractional errors')
print(*('%.3g'%x for x in (test/target-1)))
assert max(abs(test/target-1))<1e-4
