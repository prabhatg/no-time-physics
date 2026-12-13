"""Physical and information audit. No measurement is inserted on the active orbit."""
from graph import *
from itertools import product

def erase():
    # one sign entangled with a passive reference, a blank bank, selector and cell
    idx=np.arange(32)
    def swap(i,a,b):
        u=((i>>a)^(i>>b))&1
        return i^(u<<a)^(u<<b)
    U=np.eye(32)[swap(swap(idx,0,1),3,4)]
    check(U@U,np.eye(32))
    energy=((idx>>3)&1)+((idx>>4)&1)
    check(energy[:,None]*U,U*energy)
    phi=np.zeros(32,complex);phi[8]=1/np.sqrt(2);phi[13]=1j/np.sqrt(2)
    out=U@phi
    target=np.zeros(32,complex);target[16]=1/np.sqrt(2);target[22]=1j/np.sqrt(2)
    check(out,target);check(U@out,phi)
    M=out.reshape(16,2);check(M.T@M.conj(),np.diag([1,0]))
    # For a controlled reset with arbitrary input and a spectator, check all
    # pairs of matrix units. Order is C,B,E.
    for n in (2,4,7):
        e=3
        T=np.eye(n*n*e).reshape(n,n,e,-1).transpose(1,0,2,3).reshape(n*n*e,-1)
        Q=T[:,[i*n*e+j for i in range(n) for j in range(e)]]
        check(Q[:n*e],np.eye(n*e));check(Q[n*e:])
        check(Q.T@Q,np.eye(n*e))
    # Distinct orthogonal histories at fixed payout, all must remain distinct.
    for k in (3,4):
        histories={t for t in product((1,-1),repeat=8) if sum(t[i]==t[i+4] for i in range(4))==k}
        assert len(histories)==(1<<4)*comb(4,k)
    print('Bell transfer, charge, inverse and basis checks pass')

def hidden():
    # Hidden cells h=0=(D0,B1), h=1=(D1,B0). On rung transitions
    # exchange h. Every occupied vertex has a fixed admissible label.
    H,R,S,m=graph()
    rows=[]
    for hide in (0,1):
        tag=np.zeros(len(H),int); tag[S]=hide
        J=np.eye(2*len(H))[:,2*np.arange(len(H))+tag]
        M=np.kron(H,np.eye(2))
        if hide:
            for r,s in zip(R,S):
                M[2*r:2*r+2,2*s:2*s+2]=M[2*s:2*s+2,2*r:2*r+2]=H[r,s]*np.eye(2)[::-1]
        check(M@J,J@H)
        E,V=eigh(M)
        for t in (24,48,96):
            w=(V@(np.exp(-1j*t*E)*V[0])).reshape(-1,2)
            base=expm(-1j*t*H)[:,0]
            check(abs(w[:,0])**2+abs(w[:,1])**2,abs(base)**2)
            im=2*np.vdot(w[R],w[S]).imag
            if hide:check(im)
            else:check(im,2*np.vdot(base[R],base[S]).imag)
            rows.append(dict(hidden=hide,t=t,visibleY=im,dumpCharged=np.vdot(w[:,1],w[:,1]).real,
                 joint=np.vdot(w[S[m:]],w[S[m:]]).real))
    save('hidden',rows)
    print('hidden supply intertwining and full evolution pass')

def challenge():
    # Untimed coherence. Pinch on the input sector before lifting.
    H,R,S,m=graph()
    e,V=eigh(H)
    assert min(np.diff(e))>1e-4
    rho=(V*V[0]**2)@V.T
    rows=[]
    for theta,mode in [(0,'direct'),(np.pi/2,'feed'),(np.pi/3,'partial'),(np.pi/2,'tag')]:
        # rotate a degenerate hidden pair by theta on every R to S transition
        T=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
        M=np.kron(H,np.eye(2))
        W=np.kron(np.eye(len(H)),np.array([[1.],[0.]]))
        for r,s in zip(R,S):
            M[2*s:2*s+2,2*r:2*r+2]=H[s,r]*T
            M[2*r:2*r+2,2*s:2*s+2]=H[s,r]*T.T
            W[2*s:2*s+2,s]=T[:,0]
        check(M@W,W@H);check(W.T@W,np.eye(len(H)))
        out=W@rho@W.T
        check(M@out,out@M)
        vis=out[::2,::2]+out[1::2,1::2]
        check(vis.diagonal(),rho.diagonal())
        off=2*vis[R[m:-1],S[m+1:]].sum()
        check(off,np.cos(theta)*2*rho[R[m:-1],S[m+1:]].sum())
        rows.append(dict(mode=mode,joint=vis[S[m:],S[m:]].sum(),
            overlap=np.cos(theta),interference=off,tag=out[1::2,1::2].trace(),
            dump=out[1::2,1::2].trace() if mode in ('feed','partial') else 0))
    assert rows[0]['interference']<-.12
    save('challenge',rows)

def window():
    H,R,S,m=graph();E,V=eigh(H,driver='evd')
    C=V[S[m:]]*V[0];diff=E[:,None]-E[None,:]
    rows=[]
    for T,s in product((520,52000,104000),(0,150,25700)):
        mass=np.sum(C.T@C*np.sinc(T*diff/(2*np.pi))*np.cos((s+T/2)*diff))
        if T>=52000:assert mass>1/64
        rows.append(dict(T=T,start=s,mean=mass))
    save('window',rows)
    # Deterministic check on the residual inequality. Worst singular
    # direction is controlled by positivity of the squared relaxation.
    vals=[]
    P=np.zeros(len(H));P[S[m:]]=1
    for a in np.linspace(-1.4,1.4,15):
        B=H-a*np.eye(len(H))
        Q=(3.2**2*2)*np.diag(P)+2*(64*26)**2*(B@B)-np.eye(len(H))
        lo=np.linalg.eigvalsh(Q)[0]
        assert lo>0
        vals.append(lo)
    print('window and relaxation checks',min(vals))

def geometry():
    rows=[]
    for ratio,hand,sign in product((1,2,3),(1,-1),(1,-1)):
        f=hand*(1-1/ratio**3)
        # slow thin rings at fixed inertia, equal specific charge.
        rows.append(dict(radiusRatio=ratio,hand=hand,specificSign=sign,
                marker=hand,loadImpulse=hand,reactionImpulse=-hand,B=sign*f,frame=f))
    save('field',rows)

if __name__=='__main__':erase();hidden();challenge();window();geometry()
