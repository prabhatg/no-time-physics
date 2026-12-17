from control import *
from reference import row
import math
def fs(r):return ' '.join('%.7g'%x for x in r)
D={}
for file in ['rows.dat','extra.dat']:
    for line in open(file):
        typ,N,j,total,edges,key,alpha,*rest=line.split()
        D.setdefault((typ,int(N),key,float(alpha)),[]).append(np.array(rest,float))
target=[1,-1,1,-1]
print('law alpha effective N, means E B affine compact, SD same order, absolute E, long fraction, joint passes of bias and SD')
for typ,N in [('poisson',n) for n in [128,512,2048]]+[('fixed',n) for n in [81,256,625]]:
    print(typ,N)
    for (t,m,key,alpha),samples in D.items():
        if t!=typ or m!=N:continue
        Y=np.array(samples)
        mu=Y.mean(0)
        sd=Y.std(0,ddof=1)
        print(key,alpha,fs([N**alpha,*mu[:4],*sd[:4],mu[4],mu[5]/mu[4]]),sum((abs(mu[:4]-target)<=.1)&(sd[:4]<=.1)))
        if typ=='poisson' and key=='all':
            pred=np.array(a)@np.array([row(N**alpha,n,'poisson') for n in range(2,6)],float)
            print('exact mean E B',fs(pred),'discrepancy se',fs((mu[:2]-pred)/(sd[:2]/math.sqrt(len(Y)))))
# Independently compare quadrature in the compact probe with an adaptive integral.
from scipy.integrate import quad
P,O=sample(4,128,0)
ix,jy=np.nonzero(O)
v=fields(P,ix,jy)[:,3]
def form(x,y):
    d=y-x
    def f(u):return norm*d[2]*max(0,1-np.sum((x+d*u-[1,0,0,0])**2)/R**2)**l
    return quad(f,0,1,epsabs=1e-13,epsrel=1e-13)[0]
for i,j,coeff in zip(ix,jy,v):
    assert abs(form(P[i],P[j])-coeff)<1e-10
print('Chord checks passed.')
