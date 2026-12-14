"""Fixed-energy outgoing resolvent. Quadrants gauged to two uncoupled half-planes with one seam."""
import numpy as np,sys,json,os,time
from scipy.linalg import eig, schur, solve
from design import cases,geometry,inputs,links

def basis(w,p=0):
    n=len(w)
    H=np.diag(-1j*w)+np.diag(np.full(n-1,-.5),1)+np.diag(np.full(n-1,-.5),-1)
    H[0,0]-=p*.5
    z,T=eig(H,check_finite=False)
    T=T/np.sqrt(np.sum(T*T,axis=0))
    assert abs(T.T@T-np.eye(n)).max()<1e-6
    return z,T
class Problem:
    def __init__(self,H,B,subset):
        self.H,self.B=H,B
        self.N=N=H+B
        x,w=geometry(H,B)
        a,A=basis(w[N:],1); b,Bb=basis(w[N:],-1)
        self.z=np.r_[a,b];self.T=np.block([[A[::-1],-Bb[::-1]],[A,Bb]])/np.sqrt(2)
        self.u,self.V=basis(w[N:])
        self.w=w
        self.groups={}
        self.sel=subset
        for m in sorted({cases[i][-2] for i in subset}):
            S,R=links(m)
            K=S.T@R.T@S@R
            d,P=schur(K,output='complex')
            assert np.linalg.norm(d-np.diag(np.diag(d)))<1e-10
            W=np.ones((5,2*N),complex)
            W[:,N:]=np.diag(d)[:,None]
            if m=='defect':W[:,N]*=-1
            x0=[];y0=[];index=[]
            for i in subset:
                if cases[i][-2]!=m: continue
                X,Y,_=inputs(cases[i],H,B)
                index.append((i,len(x0),len(x0)+len(X)))
                x0.extend(X[:,:N][:,::-1]);y0.extend(Y)
            self.groups[m]=(S,R,P,W,self.V.T@np.array(x0).T,self.T.T@np.array(y0).T,index)
    def energy(self,E):
        N,B,V,T,w=self.N,self.B,self.V,self.T,self.w
        g=1/(E-self.u[:,None]-self.z[None,:])
        line=V@(V[0,:,None]*g)
        G=(T*line[0])@T.T
        # Flux surfaces: outer x strip in either y half, outer y strip except corners
        # The corner is counted on each edge with its own sink rate.
        out=np.zeros((len(cases),4,5,4))
        for mode,(S,R,P,W,X,Y,index) in self.groups.items():
            b=g[:,:,None]*X[:,None,:]*Y[None,:,:]
            free= (V@b.reshape(N,-1)).reshape(N,2*N,-1)
            b0=T@free[0]
            # x left boundary L=b0-G W* R/2, x right R=-G W L/2
            start=P[0].conj()
            source=np.zeros((2,5,2*N,X.shape[-1]),complex)
            I=np.eye(2*N)
            for j in range(5):
                z=W[j]
                mat=I-.25*((G*z.conj())@(G*z))
                L=solve(mat,b0*start[j],check_finite=False)
                source[1,j]=-.5*z[:,None]*L
                source[0,j]=-.5*z.conj()[:,None]*(G@source[1,j])
            for side in range(2):
                base=S if side else np.eye(5)
                # Each y normal mode has a scalar half-line response.
                D=(T.T@source[side]).transpose(1,0,2)
                # (x, y mode, eigenchannel, preparation)
                for edge in range(2):
                    if edge==0:
                        # last B x sites, transform to all y positions
                        A=line[-B:,:,None,None]*D[None,:,:,:]
                        if side==0:A+=free[-B:,:,None,:]*start[None,None,:,None]
                        Z=(T@A.transpose(1,0,2,3).reshape(2*N,-1)).reshape(2*N,B,5,-1)
                    else:
                        A=line[:,:,None,None]*D[None,:,:,:]
                        if side==0:A+=free[:,:,None,:]*start[None,None,:,None]
                        Z=(np.vstack([T[:B],T[-B:]])@A.transpose(1,0,2,3).reshape(2*N,-1)).reshape(2*B,N,5,-1)
                    for half,M in enumerate(np.split(Z,2)):
                        loss=(w[-B:][None,:] if edge==0 else (w[:B] if not half else w[-B:])[:,None])
                        J=(R@base if half else base)@P
                        L=(J@M.transpose(2,0,1,3).reshape(5,-1)).reshape(5,*M.shape[:2],-1)
                        # detector side x-, x+, y-, y+
                        loc=side if edge==0 else 2+half
                        a=(L*np.sqrt(loss)[None,:,:,None]).reshape(5,-1,X.shape[1])
                        for i,l,h in index:
                            if h-l==1:
                                v=(abs(a[:,:,l])**2).sum(1)/4
                                out[i,loc]+=v[:,None]
                            else:
                                vals=a[:,:,l:h]/2
                                n=(abs(vals)**2).sum(1)
                                for k,sg in [(3,1),(4,-1)]:
                                    cross=(vals[k,:,1].conj()@vals[k,:,2]).real
                                    c=.5*(n[k,1]-n[k,2])+sg*np.sqrt(3)*cross
                                    t=n[k,1]+n[k,2]
                                    n[k,1:3]=[(t+c)/2,(t-c)/2]
                                out[i,loc]+=n
        for i in self.sel:
            if cases[i][7]=='none':
                for k,s in [(3,1),(4,-1)]:
                    out[i,:,k,1]*=1+s*np.sqrt(3)/2
                    out[i,:,k,2]*=1-s*np.sqrt(3)/2
        return out/np.pi
if __name__=='__main__':
    n,idx,workers,H,B=map(int,sys.argv[1:6])
    subset=list(range(len(cases))) if len(sys.argv)==6 else [int(i) for i in sys.argv[6:]]
    start=time.perf_counter()
    P=Problem(H,B,subset)
    mat=[]
    for j in range(idx,n,workers):
        E=(j+.5)*4.4/n-2.2
        mat.append(P.energy(E)[subset])
    np.save('s%d_%d_%d_%d.npy'%(n,H,B,idx),np.array(mat))
    print(idx,len(mat),round(time.perf_counter()-start,3),flush=True)
