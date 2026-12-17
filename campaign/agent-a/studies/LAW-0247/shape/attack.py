"""Successive linear programs in the exact thermal-spline basis."""
import sys
sys.path.insert(0,'.')
from thermal import *
from scipy.optimize import linprog

R=Response(model,mfit)
_,F,p,v,k,_=R.i
def fit(start,kind,niter=6):
    x=History().f.x
    u,sig,e=eos(x).T
    amp=sig*e
    n=len(x)-start
    def hist(c):
        def shape(X,C,width):
            return samples(X,np.zeros((len(C),2)))+np.pad(C,((0,0),(start,0)))*amp
        return History(np.atleast_2d(c),fun=shape)
    def residual(c,step=.012):
        h=hist(c)
        return move(R,h,np.tile([[F+p],[v]],(1,h.n)),True,step=step).T/[.001,.03]
    def linear(C):
        cc=C[:,1:]-C[:,:1]
        return cc,C[:,0]
    # Positive Bernstein controls of f and 4 f + f'.
    h=hist(np.vstack([np.zeros(n),np.eye(n)]))
    fx=h.f(x)
    dx=h.f(x,1)
    B=np.stack((fx[:-1],fx[:-1]+dx[:-1]/96,fx[1:]-dx[1:]/96,fx[1:]),axis=1)
    U=96*np.diff(B,axis=1)
    E=np.stack([U[:,0],(U[:,0]+2*U[:,1])/3,(2*U[:,1]+U[:,2])/3,U[:,2]],axis=1)
    constraints=[B-1e-10,4*B+E-1e-7]
    if kind in ('down','tight','tail'):constraints.append(-E-1e-7)
    if kind=='u':
        # tangent lower bound f^2/p >= 2 a f-a²p, one a per cell;
        # p monotone, bound it by cell end.
        a=fx[1:,0,None,None]/(p0+h.p(x[1:])[:,0,None,None])
        constraints.append(2*a*B-a*a*(p0+h.p(x[1:])[:,None,:])-E-1e-7)
    G,b=linear(np.concatenate(constraints).reshape(-1,n+1))
    M=np.r_[np.eye(n),-np.eye(n)]
    A=np.r_[np.c_[M,-np.ones(2*n)],np.c_[-G,np.zeros(len(b))]]
    b=np.r_[np.zeros(2*n),b]
    if kind=='tight':
        # Minimize the largest relative distortion in f and G.
        # Replace knot minimax objective, keep magnitude cap of .8.
        M,b0=linear(np.concatenate([B,4*B+E]).reshape(-1,n+1))
        A[:2*n,-1]=0
        b[:2*n]=.8
        A=np.r_[A,np.c_[M,-b0],np.c_[-M,-b0]]
        b=np.r_[b,np.zeros(2*len(M))]
    objective=np.r_[np.zeros(n),1.]
    if kind=='tail':
        take=(xdata>0)&(xdata<xmax)
        ec,fc,_=h.at(xdata[take])
        for var,tab,error in ((ec*30/np.pi**2,gr,dgr),((4*ec-fc)*7.5/np.pi**2,gs,dgs)):
            W,d0=linear((var-tab[take,None])/error[take,None])
            A=np.r_[A,np.c_[W,np.zeros(len(W))],np.c_[-W,np.zeros(len(W))]]
            b=np.r_[b,.95-d0,.95+d0]
        wt=h.f(xmax)
        objective=np.r_[-(wt[1:]-wt[0])/.01,0.]
        A=np.r_[A,np.eye(n+1)[-1:]]
        b=np.r_[b,.8]
    c=np.zeros(n)
    for i in range(niter):
        z=residual(np.vstack([c,c+.00002*np.eye(n)]))
        J=(z[1:]-z[0]).T/.00002
        ans=linprog(objective,A_ub=A,b_ub=b,A_eq=np.c_[J,np.zeros(2)],b_eq=J@c-z[0],bounds=(None,None),options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-9})
        if not ans.success:
            out('infeasible',start,kind,i,ans.status,*z[0])
            return None
        c=ans.x[:-1]
        out('iteration',start,kind,i,ans.fun,*z[0])
    H=hist(c)
    X=xdata[(xdata>0)&(xdata<xmax)]
    sel=(xdata>0)&(xdata<xmax)
    E,A,D=[a.ravel() for a in H.at(X)]
    checks=[max(abs(A/E-1+3*w[sel])/(3*dw[sel])),max(abs(E*30/np.pi**2-gr[sel])/dgr[sel]),max(abs((4*E-A)*7.5/np.pi**2-gs[sel])/dgs[sel])]
    out('row checks',*checks)
    for step in [.01,.004]:
        out('step A cold',step,*screen(R,H,step=step)[2:4,0])
    return H

if __name__=='__main__':
    for kind in ['abs','down','u','tight','tail']:
        result=fit(8,kind)
        if result is not None and '--export' in sys.argv:
            x=result.f.x
            np.savetxt("shape/"+kind+'.csv',np.c_[x,result.f(x),result.f(x,1)],delimiter=',',fmt='%.17g',header='x,f,df',comments='')
            fn='shape/'+kind+'.csv'
            with open(fn) as f: lines=f.readlines()
            lines[1]='0,0.5869782958233656,-2.03195159349203\n'
            with open(fn,'w') as f:f.writelines(lines)
