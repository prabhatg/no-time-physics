"""Charged scale and two-loop gauge gates. No oscillation likelihood here."""
from flow import *
from scipy.special import ndtr,ndtri
from scipy.stats import qmc
from scipy.optimize import least_squares
# Antusch et al. 2510.01312 table 2; u,d,s,c,b,t, CKM, e,mu,tau
raw=np.array([[4.39,3.90,3.37],[.97,.87,.75],[1.93,1.72,1.50],[2.22,1.98,1.71],
 [.961,.844,.719],[.6462,.5838,.5138],[.22706,.22706,.22707],[4.486,4.560,4.650],
 [3.96,4.03,4.11],[1.139]*3,[2.8681,2.8508,2.7978],[6.0421,6.0056,5.8939],[1.0264,1.0201,1.0012]])
err=np.array([[.10,.09,.08],[.01]*3,[.03,.02,.02],[.04,.04,.03],[.008,.007,.006],
 [.0047,.0048,.0048],[.00082]*3,[.044,.045,.046],[.09]*3,[.023]*3,[.0039,.0054,.0072],
 [.0083,.0113,.0152],[.0014,.0019,.0026]])
units=10.**np.array([-6,-5,-4,-3,-2,0,0,-2,-3,0,-6,-4,-2])
def interp(M):
    assert 1e7<=M<=1e12
    return [units*np.array([np.interp(np.log10(M),[7,9,12],v) for v in data]) for data in (raw,err)]
def ckm(x):
    a,b,c,d=x[6:10]
    def R(i,j,t,p=0):
        q=np.eye(3,dtype=complex)
        q[i,i]=q[j,j]=np.cos(t)
        q[i,j]=np.sin(t)*np.exp(-1j*p)
        q[j,i]=-q[i,j].conjugate()
        return q
    return R(1,2,b)@R(0,2,c,d)@R(0,1,a)
def fit(M):
    t,s=interp(M)
    def res(z):
        v=t+s*z
        tb=np.cos(.04275*v[7]/t[7])*np.cos(.00377*v[8]/t[8])
        return np.r_[z,(tb-.97)/.1]
    a=least_squares(res,np.zeros(13))
    y=t+s*a.x
    V=ckm(y)
    for L,d in [(np.eye(3),y[[0,3,5]]),(V,y[[1,2,4]]),(V,y[-3:])]:
        A=L.conj()@np.diag(d)@L.conj().T
        assert np.allclose(A,A.T) and np.max(abs(L.T@A@L-np.diag(d)))<1e-12
        assert np.max(abs(np.linalg.svd(A,compute_uv=False)[::-1]-d))<1e-12
    chi=a.fun@a.fun
    print('charged', ' '.join('%.7g'%v for v in y))
    print('chi2/1 %.8f max pull %.3g |Vud| %.7f'%(chi,max(abs(a.x)),abs(V[0,0])))
    assert chi<6.635
    return abs(V[0,0])
def root_scales(ref,k=None,rounded=False):
    m=Spec('3221',ref)
    U,I=m.thresh(np.array([[log(k or 1.)]]))
    if k is None: U*=0;I*=0
    A=np.array([[59.,29.6,8.50]]) if rounded else obs(np.zeros((1,3)))
    v=m.check(A[0],U[0],I[0])
    sim,ok=m.solve(A,U,I,N=64)
    assert ok[0] and max(abs(sim[0]-v))<1e-6
    return display(v)[:3]
def gates():
    samples=ndtri(ndtr(-3)+(ndtr(3)-ndtr(-3))*qmc.Sobol(2,seed=409).random_base2(16))
    H=.159+np.sqrt(.00125)*samples[:,0]
    R=2.726*exp(.2*samples[:,1])
    for ref in [False,True]:
        for k in [None,1]:
            print('same inputs, ref',ref,'k',k,'MI MU inv',*(f'{x:.7g}' for x in root_scales(ref,k)))
    for name,r in [('common',root_scales(False,1)),('soft',root_scales(False,.5)),('hard',root_scales(False,2)),
                   ('reference',root_scales(True,None,True)),('published',[1.57e10,5.18e15,root_scales(True,None,True)[2]])]:
        M,U,w=r
        print(name,'MI MU inv',*(f'{x:.8g}' for x in r))
        ud=fit(M)
        tau=3.8859554e-33*w*w*U**4/(H*R)**2*((1+.974**2)/(1+ud**2))**2
        p=np.mean(tau<2.4e34)
        print('conditional proton median %.6g below %.6f'%(np.median(tau),p))
        assert p<=.95 and 79<152
        yield name,M
if __name__=='__main__': list(gates())
