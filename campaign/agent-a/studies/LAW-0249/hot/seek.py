from thermal import *
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.integrate import DOP853
import sys
R=Response(model,mfit)
_,F,p,v,k,_=R.i
X=History().f.x
H0=History()
start=1
n=2*(len(X)-start)
def hist(c):
    c=np.atleast_2d(c)
    h=History()
    h.n=len(c)
    q=np.pad(c.reshape(len(c),2,-1),((0,0),(0,0),(start,0))).transpose(1,2,0)
    h.f=CubicHermiteSpline(X,H0.f(X)+q[0]*.04,H0.f(X,1)+q[1]*.5)
    h.p=h.f.antiderivative()
    return h
def mat(X):return X[:,1:]-X[:,0,None],X[:,0]
def args(grade,lower):
    h=hist(np.vstack([np.zeros(n),np.eye(n)]))
    a=h.f(X)
    d=h.f(X,1)
    B=np.stack([a[:-1],a[:-1]+d[:-1]/96,a[1:]-d[1:]/96,a[1:]],axis=1)
    U=96*np.diff(B,axis=1)
    E=np.stack([U[:,0],(U[:,0]+2*U[:,1])/3,(2*U[:,1]+U[:,2])/3,U[:,2]],axis=1)
    C=4*B+E
    t=(xdata>0)&(xdata<xmax)
    ec,fc,_=h.at(xdata[t])
    def band(y,a,b):
        return ((a-b)[t,None],(a+b)[t,None])
    blocks=[(B,1e-6,1),(C,lower+1e-5,1)]
    for q,a,b in [(ec*30/np.pi**2,gr,dgr),((4*ec-fc)*7.5/np.pi**2,gs,dgs)]:
        blocks.append((q,*band(q,a,.97*b)))
    blocks.extend([(fc-ec*(1-3*w[t,None]+2.91*dw[t,None]),-1,0),(fc-ec*(1-3*w[t,None]-2.91*dw[t,None]),0,1)])
    A=[];b=[]
    for q,lo,hi in blocks:
        for P in (q-lo,hi-q):
            W,u=mat(P.reshape(-1,n+1))
            A.append(np.c_[-W,np.zeros(len(W))])
            b.append(u)
    W,u=mat(B[X[1:]>=np.log(5000/170)].reshape(-1,n+1))
    A.append(np.c_[-W,np.ones(len(W))])
    b.append(u)
    D=h.f(np.log(np.array([700.,2000.,3000.])/170))
    if grade=='w':D=(D[0]-1.46*D[1])[None,:]
    else:D=D[:int(grade)]
    Q=mat(D)[0]
    return csr_matrix(np.vstack(A)),np.concatenate(b),Q
def res(c,refine=1):
    h=hist(c)
    Z=np.tile([[F+p],[v]],(1,h.n))
    def rhs(t,y):
        a,w=y
        e,f,D=h.at(t)
        g=R.unit*(170*np.exp(t))**4
        b=hub(e*g,a,w)
        return np.array([-w*D/b,D*((a-g*f)/b+3*w)])
    for x,u in zip(X,X[1:]):
        u=min(u,xmax)
        nn=int(max(1,np.ceil((u-x)/min(.02,.18*.007*np.exp(2*x))))*refine)
        dt=(u-x)/nn
        for j in range(nn):
            x0=x+dt*j
            K=[]
            for ii,ci in enumerate(DOP853.C):
                dZ=sum(aa*k for aa,k in zip(DOP853.A[ii,:ii],K) if aa)
                K.append(rhs(x0+dt*ci,Z+dt*dZ))
            Z=Z+dt*sum(aa*k for aa,k in zip(DOP853.B,K) if aa)
    return Z.T/[.001,.03]
def solve(grade,lo):
    A,b,Q=args(grade,lo)
    c=np.zeros(n)
    for i in range(5):
        z=res(np.vstack([c,c+1e-18j*np.eye(n)]))
        J=z[1:].imag.T/1e-18
        v=z[0].real
        ans=linprog(np.r_[np.zeros(n),-1],A_ub=A,b_ub=b,A_eq=np.c_[np.r_[J,Q],np.zeros(2+len(Q))],b_eq=np.r_[J@c-v,np.zeros(len(Q))],bounds=[(-3,3)]*n+[(0,None)],options={'primal_feasibility_tolerance':1.e-9})
        out('program',grade,lo,i,*v,ans.status,ans.fun if ans.success else -1)
        if not ans.success:return
        c=ans.x[:-1]
    P=np.eye(n)-Q.T@np.linalg.solve(Q@Q.T,Q)
    D=np.linalg.lstsq(J@P,np.eye(2),rcond=None)[0].T@P
    for i in range(2):
        z=res(np.vstack([c,c+1.e-18j*D]),2)
        c-=np.linalg.solve((z[1:].imag/1.e-18).T,z[0].real)@D
    h=hist(c)
    fn=('sub' if lo==0 else 'free')+grade+'.csv'
    np.savetxt(fn,np.c_[X,h.f(X),h.f(X,1)],delimiter=',',fmt='%.17g',header='x,f,df',comments='')
    with open(fn) as f:lines=f.readlines()
    lines[1]='0,0.5869782958233656,-2.03195159349203\n'
    with open(fn,'w') as f:f.writelines(lines)
if __name__=='__main__':
    solve(sys.argv[1],float(sys.argv[2]))
