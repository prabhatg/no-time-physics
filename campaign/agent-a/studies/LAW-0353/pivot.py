"""Exploratory scale-free forecast, Student t with one common random denominator."""
from cone import *
from scipy.special import gammaln
def components(k,a):
    f=least_squares(lambda w:calc(w[None],a,fit=True),np.zeros(k),max_nfev=500)
    assert f.success
    d,U=np.linalg.eigh(f.jac.T@f.jac)
    C=a*(U*np.minimum(1.25,1.16/np.sqrt(d)))@U.T
    return f.x*a,C,np.linalg.inv(C),np.linalg.slogdet(C)[1]
def logratio(w,mix):
    k=w.shape[1]
    lp=gammaln((k+1)/2)-gammaln(.5)-k*np.log(.685*np.sqrt(np.pi))-(k+1)/2*np.log1p((w*w).sum(1)/.685**2)
    lq=logsumexp([-.5*(((w-x)@I)**2).sum(1)-ld for x,C,I,ld in mix],axis=0)-np.log(len(mix))-k*.5*np.log(2*np.pi)
    return lp-lq
print('k grid lnLR rawLoss ESS relSE 95lowerLoss 95upperLoss')
for k in (8,16):
    mix=[components(k,a) for a in [.19,.35,.65,1.3]]
    rows=[]
    for j in range(8):
        w=np.vstack([x+ndtri(qmc.Sobol(k,scramble=True,seed=3536000+j*10+i).random_base2(10))@C for i,(x,C,I,ld) in enumerate(mix)])
        weights=logratio(w,mix)
        rows.append([weights-.5*(np.concatenate([calc(u,1,n) for u in np.split(w,16)])-base[0]) for n in [64,128]])
    for n,A in zip([64,128],np.array(rows).transpose(1,0,2)):
        L=lm(A);ess=np.exp(2*logsumexp(A)-logsumexp(2*A))
        se=np.std(np.exp([lm(q)-L for q in A]),ddof=1)/np.sqrt(8)
        print(k,n,*('%.7g'%v for v in (L,-2*L,ess,se,-2*(L+np.log1p(2.365*se)),-2*(L+np.log1p(-2.365*se)))),flush=True)
