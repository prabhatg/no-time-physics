import numpy as np
from numpy.linalg import norm,det
from scipy.optimize import brentq
from data import interp,ckm
M=513974356.2636227
high=interp(M)[0][:10]
low=np.array([6.15e-6,1.35e-5,2.68e-4,3.11e-3,.01401,.8616,.22704,.04275,.00377,1.139])
def fmt(*v):return ' '.join('%.8g'%x for x in v)
def row(x):return fmt(*np.ravel(x))
def near(x,y,tol=1e-8):assert norm(x-y)<tol*max(norm(y),1e-24),(x,y)
def build(m,k,mode='gain'):
    # Work in cyclic order i,j,k. Undo permutations on output.
    idx=[(k+1)%3,(k+2)%3,k]
    inv=np.argsort(idx)
    V=ckm(m)[idx]
    d=m[[1,2,4]]
    H=(V*d**2)@V.conj().T
    K=(V*d**-2)@V.conj().T
    h=H[2,2].real
    e=h*K[2,2].real-1
    v=H[:2,2]
    I=(H[0,1]*H[1,2]*H[2,0]).imag
    def pars(c):
        p=2/(1+np.sqrt(1+4*c*(1-c)/e))
        u=h*c*p/(1-c*p)
        L=u*H[0,1]+v[0]*v[1].conj()
        D=np.prod(d**2)/((h+u)*(1-p))
        a=c if mode=='gain' else .5-c
        b=1-c-a
        return p,u,L,a,b,I**2/(abs(L)**2*D*p**2*a*b)
    c=brentq(lambda c:pars(c)[-1]-1,.25,.4999,xtol=1e-15)
    p,u,L,a,b,val=pars(c)
    t=np.sqrt(p/(1-p))
    assert abs(val-1)<1e-8
    x=np.r_[-v/np.sqrt(u),np.sqrt(u)]
    P=np.diag([np.exp(-1j*np.angle(L)),1,1])
    R=P@(H+np.outer(x,x.conj()))@P.conj().T
    assert norm(R.imag)<1e-14*norm(R)
    assert norm(R[2,:2])+norm(R[:2,2])<1e-14*norm(R)
    R[2,:2]=0; R[:2,2]=0  # exact texture zeros, avoid roundoff in long words
    Y=np.linalg.cholesky(R.real)
    q=np.linalg.solve(Y,P@x)/np.sqrt(p)
    # common phase to make first two components' real and imaginary parts orthogonal
    psi=-np.angle(q[:2]@q[:2])/2
    if a<b:psi+=np.pi/2
    P=np.diag([np.exp(1j*psi)]*2+[1])@P
    x=P@x
    q=np.linalg.solve(Y,x)/np.sqrt(p)
    O=np.eye(3)
    O[:2,0]=q[:2].real/np.sqrt(a)
    O[:2,1]=-q[:2].imag/np.sqrt(b)
    sign=np.sign(det(O))
    O[:,1]*=sign
    near(O.T@O,np.eye(3))
    Y=Y@O
    B=t*np.array([np.sqrt(a),1j*sign*np.sqrt(b),np.sqrt(c)])
    V=P@V
    G=(V*d**2)@V.conj().T
    rec=Y@(np.eye(3)-np.outer(B.conj(),B)/(1+t*t))@Y.T
    near(rec,G)
    near(Y@B.conj()/np.hypot(1,t),x)
    assert det(Y)>0 and norm(rec-G)/norm(G)<1e-8
    Yu=m[[0,3,5]][idx]
    A=np.diag(Yu**2)
    # response from direct multiplication and invariant expression
    slope=(B@np.linalg.solve(Y,A@Y@B.conj())).imag
    expected=-(A[1,1]-A[0,0])*I/(p*c*np.prod(d**2))
    near(slope,expected)
    return dict(k=k,c=c,t=t,gain=np.sqrt(b/(a+c)),slope=slope,V=V[inv],x=x[inv],Y=Y[inv],B=B,
                ratio=pars(.25)[-1],a=a,b=b,m=m)
def finite(r,L):
    B,Y,t=r['B'],r['Y'],r['t']
    bare=L/np.hypot(1,t)
    F=np.block([[174*Y,np.zeros((3,1))],[bare*B[None,:],np.array([[bare]])]])
    # Largest singular state is heavy, light columns in ascending order
    W,D,_=np.linalg.svd(F)
    U=W[:3,3:0:-1]
    loss=abs(W[:3,0])**2
    col=abs(W[3,3:0:-1])**2
    ell=(U*D[3:0:-1]**2)@U.conj().T
    k=r['k']
    i,j=(k+1)%3,(k+2)%3
    near(loss[i]*abs(ell[j,k])**2,loss[j]*abs(ell[i,k])**2,2e-6)
    near(loss.sum(),col.sum(),1e-6)
    return loss,col,D[0]/L-1
def leading(r,L):
    x=r['x']*174/L
    return abs(x)**2,abs(r['V'].conj().T@x)**2
if __name__=='__main__':
    for m,label in [(high,'high'),(low,'1TeV')]:
        for mode in ['gain','angle']:
            for k in [2,0,1]:
                r=build(m,k,mode)
                print(label,mode,'isolated',k+1,'equal score, alpha, norm, g/f, slope',fmt(*[r[q] for q in ['ratio','c','t','gain','slope']]))
                print('real Y',row(r['Y']),'row Re, Im',row(r['B'].real),row(r['B'].imag))
                if mode=='angle':assert abs(r['B']@r['B'])<1e-10
                if label=='1TeV' and mode=='gain':
                    for L in [2000,20000]:
                        a,b=leading(r,L)
                        u,v,dm=finite(r,L)
                        print('L',L,'leading rows',row(a),'columns',row(b))
                        print('finite rows',row(u),'columns',row(v),'fractional mass correction',fmt(dm))
