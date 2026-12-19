"""Full Hermitian dynamics at the bare crossing vs coherent retuning and binary control."""
from model import *
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
def physical():
    for tag,(r,s,R) in cases.items():
        k=.008;c=3;R=float(R)
        for label,length in [('bare',R),('late',3.)]:
            H,m,e,u,v,d=system(tag,c,(1,1,1),k,length)
            h,B=eigh(H.toarray(),driver='evd')
            t=np.pi/(h[1]-h[0])
            p=abs(B@(np.exp(-1j*(h-h[0])*t)*(B.T@u)))**2
            assert abs(p.sum()-1)<1e-8
            # all-time upper bound with triangle inequality
            upper=np.linalg.norm(abs(B[v>0,:])@abs(B.T@u))**2
            assert p@v<=upper+1e-8
            log('compare',tag,label,t,p@v,upper,h[0],e@(B[:,0]**2),m@(B[:,0]**2))
        # pinned zero-flux reference for r, including the same off-diagonal hopping
        rr=cases['3']
        try:
            cases['neutral']=((0,0),(1,0),F(2))
            Z=system('neutral',c,(1,1,1),k,3.)[0]
            baseline=eigh(Z.toarray(),eigvals_only=True,subset_by_index=(0,0))[0]
        finally:del cases['neutral']
        log('static R3 minus vacuum',tag,h[0]-baseline,2*dist(r,(0,0)),baseline)
def binary(n,w,k):
    sites=np.array(list(product([0,1],repeat=n)))
    base=abs(np.diff(np.pad(sites,((0,0),(1,1))),axis=1)).sum(axis=1)
    E=1-sites@np.array(w)
    T=(np.sum(sites[None,:,:]!=sites[:,None,:],axis=2)==1)*(-k)
    def spec(R):return eigh(T+np.diag(base+R*E),driver='evd')
    def gap(x):
        a=spec(x+2)[0];return a[1]-a[0]
    sol=minimize_scalar(lambda x:gap(x)**2,method='bounded',bounds=(-.08,.08),options={'xatol':1e-13})
    a,B=spec(sol.x+2)
    pred=2*k**n*leading(w)
    assert sol.success
    log('binary n first k retuned bare gap pred ratio bare-max',n,w[0],k,sol.x+2,gap(0),gap(sol.x),pred,gap(sol.x)/pred,np.sum(np.abs(np.prod(spec(2)[1][[0,-1]],axis=0)))**2)
def phase():
    h=.25
    for eps in [1,-1]:
        H=np.array([[0,-h,-h],[-h,1,-eps*h],[-h,-eps*h,2]])
        v,B=eigh(H)
        if eps==1:mu=np.linalg.matrix_power(H,4)[0,0]
        else:assert abs((mu-np.linalg.matrix_power(H,4)[0,0])/12+h**3)<1e-12
        log('triangle eps mu2 mu4 returns',eps,(H@H)[0,0],np.linalg.matrix_power(H,4)[0,0],*[abs(np.exp(-1j*v*t)@(B[0]**2))**2 for t in [.01,.1,1,3]])
physical()
for n in range(2,7):binary(n,[1/n]*n,.02)
for q in [.25,.1,.01,.001,.0001]:binary(2,[q,1-q],.02)
phase()
