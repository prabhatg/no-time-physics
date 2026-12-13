"""Two ideal clock flips and energy-preserving static comparison."""
from score import *
def echo(L,Nmax,out):
    b,e=10,.02
    R=Nmax//2
    U=np.load('u20_10_%d.npy'%L)[:,:,1]
    # Clock order 00 01 10 11. x=0 half period is an exact mirror.
    ks=np.arange(-R,R+2)
    D=np.array([F(b,m(x*e),B(b)+(ks+y)*d) for x in (0,1) for y in (0,1)])
    J=D[::-1]-D
    free=np.exp(-1j*D*T/h)
    ideal=np.exp(-1j*(D+D[::-1])*T/(2*h))
    weightphase=np.exp(-1j*(-J)*T/(2*h))
    paid=ideal*weightphase
    assert np.max(abs(paid-free))<1e-7
    A=np.empty((4,len(ks),L+1),complex)
    flip=np.empty((2,4,len(ks)))
    for i,k in enumerate(ks):
        for y in [0,1]:
            # 0,y evolves to end then 1,1-y evolves from end
            j=k+1-y
            E,o=diag(e,b,L,j)
            w,V=eigh_tridiagonal(E-E[0],o,lapack_driver='stemr')
            pf=np.exp(-1j*E[0]*T/(2*h))*np.exp(-1j*w*T/(2*h))
            mirror=(-1j)**L*np.exp(-1j*D[y,i]*T/(2*h))
            A[y,i]=mirror*(V@(pf*V[-1]))
            A[3-y,i]=mirror*U[1,j+R,::-1]
            flip[0,y,i]=E[-1]-D[y,i]
            flip[0,3-y,i]=D[y,i]-abs(U[1,j+R])**2@E
            for t in (y,3-y):
                Z=A[t,i]
                E1=(abs(Z)**2@E)+2*np.real((Z[1:].conj()*Z[:-1])@o)
                E0=D[y,i]+2*np.real((Z[1:].conj()*Z[:-1])@o)
                flip[1,t,i]=(E0-E1)*(1 if t==y else -1)
                assert abs(Z.conj()@Z-1)<1e-7
    mid=gram(U,0)[2]
    for N in [1,33,65,257]:
        if N>Nmax:continue
        c=next(states(N))[1]
        for a0 in [0,1]:
            w=weight(np.pad(c,(R-N//2,R-N//2)),a0)
            for name,z in [('free',free),('ideal',ideal),('paid',paid),('guide',A)]:
                Z=z if z.ndim==3 else z[:,:,None]
                W=(Z*w[:,:,None]).reshape(4,-1)/2
                rho=W@W.conj().T
                n=neg(rho)
                if name=='ideal' and not a0:assert abs(n-.5)<1e-9
                if name=='ideal' and a0:assert abs(n-bounds(c)[0]/2)<1e-8
                g=name=='guide'
                cost=flip[0] if g else J if name!='free' else 0*J
                net=flip.sum(axis=0) if g else 0*J
                out([L,N,a0,name,n,(abs(Z[:,:,0]*w)**2).sum(axis=1).min(),(w*w*mid).sum(axis=1).min() if g else 0,
                     np.max(abs(cost)[w!=0]),np.sum(w*w*net)/4,np.max(abs(net)[w!=0]),4*abs(rho[2,0]),np.angle(rho[3,1]*rho[0,2])])
if __name__=='__main__':
    f,w=save('echo','L N shifted rule negativity min_final min_mid max_abs_flip mean_net max_abs_net fringe_x0 phase')
    for L,N in [(128,65),(1024,257)]:echo(L,N,w)
    f.close()
