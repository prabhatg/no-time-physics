from apparatus import rows,axes,prepare
import numpy as np, ctypes as ct, sys,json
from scipy.special import jv
from readout import package
def coupled(g,a,b,V,T,extra=110):
    n=len(g)
    c=a+b+.55
    h=a+b+.65
    l=np.arange(int(max(T)*h)+extra)
    w=np.array([np.exp(-1j*c*t)*jv(l,h*t)*np.array([1,-1j,-1,1j])[l%4]*np.where(l,2,1) for t in T])
    out=np.zeros((len(T),n,n),complex)
    f=ct.CDLL('./step.so').propagate
    f.argtypes=[ct.c_int]*3+[ct.c_double]*3+[np.ctypeslib.ndpointer(flags='C_CONTIGUOUS')]*4
    f.restype=None
    f(n,len(T),len(l),a,b,h,V-.55,g,w,out)
    return out
def one(g,a,V,T):
    n=len(g)
    H=np.diag(a+V)-.5*a*(np.roll(np.eye(n),1,0)+np.roll(np.eye(n),-1,0))
    d,U=np.linalg.eigh(H)
    return (U@(np.exp(-1j*np.outer(d,T))*(U.T@g)[:,None])).T
def fourier(n):
    return np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
def memory(A,x,tag):
    # 0 = no flag. 1..d = flag and label. Coordinate blocks are orthogonal.
    P=np.zeros((3,4))
    S,R=fourier(2),fourier(3)
    for p in (0,1):
        for q in (0,1):
            D=A[:,(x>=17)==p][:,:,(x>=15)==q].reshape(6,-1)
            B=D@D.conj().T
            if tag:
                B=B*np.eye(6)
            F=np.kron(S if p else np.eye(2),R if q else np.eye(3))
            hist=np.diag(F@B@F.conj().T).real.reshape(2,3)
            for i,j in np.ndindex(2,3): P[p*(i+1),q*(j+1)]+=hist[i,j]
    return P
def run(idx,n):
    row=rows[idx];name,M,*_,mode=row
    a,b=1+1/M,1/1.15+1/M
    x,k=axes(n)
    T=[0,30,94,112]+([210,340] if name=='sign' else [])
    g=prepare(row,n)
    i0,j0=np.unravel_index(abs(g).argmax(),g.shape)
    vx=[((x>0)&(x<13))*v for v in (0.,.21)]
    vy=[((x>0)&(x<11))*v for v in (0.,.135,.246)]
    X=[one(g[:,j0].copy(),a,v,T) for v in vx]
    Y=[one(g[i0,:]/g[i0,j0],b,v,T) for v in vy]
    A=[];pots=[]
    for i,j in np.ndindex(2,3):
        pair=(.22*i*j*(mode==2))*np.outer((3<=x)&(x<=9),(2<=x)&(x<=8))
        pots.append([vx[i][:,None],vy[j][None,:],pair])
        if mode*i*j:
            A.append(coupled(g,a,b,sum(pots[-1]),T))
        else:
            A.append(X[i][:,:,None]*Y[j][:,None,:])
    data={}
    for t,U in zip(T,np.stack(A,axis=1)/np.sqrt(6)):
        pow2=abs(U)**2
        W=pow2.sum(0)
        D=U[:,x>=17][:,:,x>=15].reshape(6,-1)
        rho=D@D.conj().T
        flags=[W[(x>=17)==p][:,(x>=15)==q].sum() for p,q in np.ndindex(2,2)]
        K=np.sum(abs(np.fft.fft2(U,norm='ortho'))**2,axis=0)
        J=[-K.sum(1)@k,-K.sum(0)@k]
        d=package(rho,flags,J) if t else {}
        motion=[K.sum(w)@(1-np.cos(k)) for w in (1,0)]
        Ek=[motion[0],motion[1]/1.15,sum(motion)/M]
        Ev=[sum((p*v[h]).sum() for p,v in zip(pow2,pots)) for h in range(3)]
        bond=2*a*np.vdot(U[4:,x==4][:,:,(x>=2)&(x<=8)],U[4:,x==5][:,:,(x>=2)&(x<=8)]).real if mode else 0.
        mem=memory(U,x,False)
        tag=memory(U,x,True)
        if t:
            assert abs(mem[1,1]-d['output'][-1])<1.e-10 and abs(tag[1,1]-flags[3]/6)<1.e-10
        d.update(N=W.sum(),E=sum(Ek)+sum(Ev)+bond,parts=Ek+Ev+[bond],mem=mem.tolist(),tag=tag.tolist(),
                 H=-np.sum(mem[mem>0]*np.log(mem[mem>0])),Htag=-np.sum(tag[tag>0]*np.log(tag[tag>0])))
        data[str(t)]=d
        if t==112: np.savez('m_%d_%d.npz'%(idx,n),power=K)
    json.dump(data,open('t_%d_%d.json'%(idx,n),'w'))
if __name__=='__main__': run(*map(int,sys.argv[1:]))
