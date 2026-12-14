import numpy as np,csv,json
from membrane import T,construct
from scipy.linalg import eigh

def data(file,**kw):
    return np.array([[float(row[col]) for col in ['XA','XB','site2']] for row in csv.DictReader(open(file+'.csv')) if all(row[k]==str(v) for k,v in kw.items())])
target=data('pulse',jitter=0,tag=0,sign=1)
null=data('instruments',case='locked',state='zero')
base=construct(0,j=0).toarray()
# With n fixed, flux has dimension one.
start=np.zeros(40)
start[::5]=8**-.5
def read(d):
    e,U=eigh(base+np.diag(np.repeat([d,2*d],20)))
    y=((np.exp(-1j*np.outer(T,e))*(U.T@start))@U.T).reshape(-1,2,2,2,5)
    return np.stack([(y.conj()*np.flip(y,j)).sum((1,2,3,4)).real for j in [2,3]]+[(abs(y[...,2])**2).sum((1,2,3))],1)
print('locked',abs(read(0)-null).max())
assert abs(read(0)-null).max()<1e-9
d=np.linspace(-4,4,4001)
z=np.array([abs(read(x)-target).max(0) for x in d])
i=np.argmin(z.max(1))
print('best d, residuals, lower bound',d[i],z[i],max(z[i])-T[-1]*.001)
np.savetxt('rivals.csv',np.c_[d,z],delimiter=',',fmt='%.12g',header='offset,A_error,B_error,light_error',comments='')
# Compare induced cross-sector energy moments and flavor obstructions.
M=construct(8)
v=np.zeros((2,17,2,2,5,2))
for i in [0,1]:v[:,8+4*i,:,:,0,i]=8**-.5
a=v.reshape(-1,2)
y=a
for j in range(5):
    print('energy moment off diagonal',j,a[:,0]@y[:,1])
    y=M@y
inp=json.load(open('inputs.json'))['NuFIT_6.0_IC19_NO']
for x,y,mix in zip([.0514614402,1.41997027],[1.08377648,2.55220538],json.load(open('benchmark.json'))['basin_e3']):
    print('old electron component',mix,'ratio',x/y,'minimum new spread at rank 1',min(x,y-x))
    assert not inp['s13'][1]<=mix<=inp['s13'][2]
    assert x/y>inp['d21'][2]/inp['d31'][1]
    assert min(x,y-x)>inp['d31'][2]
    r=np.diag([0,inp['d21'][0]-x,inp['d31'][0]-y])
    print('rank and new spectrum',np.linalg.matrix_rank(r),np.linalg.eigvalsh(np.diag([0,x,y])+r))
