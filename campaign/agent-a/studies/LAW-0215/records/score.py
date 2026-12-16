import csv,math
import numpy as np
from scipy.optimize import brentq
from scipy.special import exp1
def mean(x):
    return 3*(math.sqrt(math.pi*x)*(1-1/(2*x))*math.erf(math.sqrt(x))+math.exp(-x)-np.euler_gamma-math.log(x)-exp1(x))
with open('panel.csv') as f:raw=list(csv.DictReader(f))
def col(g,k='M'):return np.array([int(r[k]) for r in raw if r['class']==g])
def pr(tag,*v):print(tag,*[f'{x:.8f}' for x in v])
for l in ('256','4096','65536'):
    a=int(l)
    w=col(l)
    assert len(w)=={'256':4096,'4096':2048,'65536':256}[l]
    var=np.var(w,ddof=1)
    v=mean(a);sig=np.std(w,ddof=1)/np.sqrt(len(w))
    fano=w.reshape(16,-1).var(1,ddof=1)/w.reshape(16,-1).mean(1)
    delta=(w.mean()-v)/sig
    pr(l+' mean target SE z Var Fano 16-block-SE CV covariance-excess',w.mean(),v,sig,delta,var,var/w.mean(),fano.std(ddof=1)/4,np.sqrt(var)/w.mean(),var-w.mean())
    assert abs(delta)<5
    if a==4096:
        ok=col(l,'pre')!=0
        pr('accepted number, pre-mean, post-mean, minimum post excess vs target',ok.sum(),w[ok].mean(),np.sort(w)[:ok.sum()].mean(),np.sort(w)[:ok.sum()].mean()/v-1)
g=['reference','clock','A','B','AB','BA']
def infer(chord):
    r,t,a,b,u,v=chord
    k=(a+b)/2
    d=(u*u-v*v)/(4*k)
    return np.array([t/r,d/r,math.sqrt(k*k+d*d-(u*u+v*v)/2)/r])
N=[col(t,'N').mean() for t in g]
M=[col(t).mean() for t in g]
pr('N',*N)
pr('M',*M)
counts=infer(np.array(N)**.25)
uncorrected=infer(np.sqrt(M))
def calibrated(z):return brentq(lambda x:mean(x)-z,1,1e6)**.25
corrected=infer([calibrated(z) for z in M])
for label,v in [('counts',counts),('raw links',uncorrected),('corrected',corrected)]:
    pr(label+' timing offset arm',*v)
assert abs(corrected[0]*math.sqrt(2)-1)<.1 and abs(corrected[2]/.7-1)<.1
