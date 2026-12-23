from pairs import *
from scipy.stats import binom
from itertools import product
A=cells(32).toarray()
def prob(t,u):
    return (abs(exact(abs(A),u,1,t)[0][1:16])**2).sum()
print('cell trial Jt=1')
for u in [0,4,6,8,10,12]:
    print('u %d p %.10f'%(u,prob(1,u)))
p=prob(1,8)
assert .1101<p<.1102
N=200
k=int(binom.isf(.01,N,.01))+1
print('null .010 alternative .100 n %d k %d size %.10g missed %.10g'%(N,k,binom.sf(k-1,N,.01),binom.cdf(k-1,N,.10)))
print('known simple hypotheses KL per shot %.10f'%( .1*math.log(10)+.9*math.log(.90/.99)))
print('if t fixed error budget for extra Hamiltonian norm .01, probability shift at most .01')
# Quench of a single edge
A=A.astype(float)
for mode in ['delete','sham','flip']:
    B=A.copy()
    B[0,16]=B[16,0]={'delete':0.,'sham':1.,'flip':-1.}[mode]
    U=expm_multiply(1j*B*math.pi/4,np.eye(len(A))[:,0])
    print(mode,'revival %.10f'%abs(U[0])**2)
