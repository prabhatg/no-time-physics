from seek import *
def dr(n,k,it,rad):
    X,h,rows,L=data(n,k)
    def project(H):
        Z=np.zeros_like(H)
        for b,(_,a,_,_,u) in enumerate(rows):
            ix=np.s_[2*b:2*b+2,(2*a[:,None]+np.arange(2)).ravel()]
            G=H[ix].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
            Z[ix]=(G-(G@u)@u.T).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
        return Z
    y=L.copy(); z=L.copy()
    for t in range(it):
        R=2*y-z
        w,U=np.linalg.eigh(R@R.conj().T)
        s=np.sqrt(w.clip(0))
        v=s>rad
        E=U[:,v]
        g=(E*(1-rad/s[v]))@(E.conj().T@R)
        z=y-g
        y=y-project(g)
        if t%20==19:
            b=np.linalg.eigvalsh(y@y.conj().T)[-1]**.5
            print(t,b,s[-1],sum(v),flush=True)
            if b<.9999:
                save(sys.argv[1]+'/case%d_%d.json'%(n,k),n,k,X,h,rows,y)
                break
if __name__=='__main__':dr(1024,int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]))
