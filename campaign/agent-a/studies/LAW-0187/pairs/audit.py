"""Independent checks in real space and in discrete frequencies."""
from pair import *
worst=[0.]*4
for L in [4,6,8]:
    for r in RAYS:
        for T in [12,24]:
            A=model(L,r)
            for t in range(T//2+1):
                for j in [1,8]:
                    w=weight(A,T,t,j==8)
                    rel=np.max(abs(roots(A,T,t,j)/w-1))
                    idx=int(j==8)
                    worst[idx]=max(worst[idx],float(rel))
            # At a generic holonomy with anisotropy, scalar Fourier sum and image sum.
            P,k,l=split(L,r,(1/3,.5,.25))
            a,b,f,z=model(L,r,(1/3,.5,.25),.3,TILT,ISO)
            for t in [0,1,2,4]:
                u=.693
                x=finite_sum(k,M,TILT,T,t,u)*finite_sum(l,.3,ISO,T,t,-u)
                y=L**3*z*bare_twist(a,T,t,u)*bare_twist(b,T,t,-u)
                worst[2]=max(worst[2],float(abs(x-y).max()))
    # Translation-projected Wick sum in real space for dissimilar masses
    # and all 4x4 orbital entries. Source anchor at zero.
    T,t=12,2
    pos=points(L)
    ka=pos*2*np.pi/L
    def propagator(m,q):
        z=finite_sum(ka,m,q,T,t,0)
        return np.fft.ifftn(z.reshape((L,)*3))
    G,H=propagator(M,ISO),propagator(.31,TILT)
    zero=np.zeros(3,dtype=int)
    orbitals=[[ (zero,zero) ]]+[[ (zero,r),(r,zero) ] for r in np.eye(3,dtype=int)]
    for ray0 in RAYS:
        p=2*np.pi*np.array(ray0)/L
        target=matrix(model(L,ray0,m2=.31,q2=TILT),T)[t,:4,:4]
        for i,I in enumerate(orbitals):
            for j,J in enumerate(orbitals):
                y=0j
                for (u,v),(w,z) in product(I,J):
                    phase=np.exp(-1j*((pos+(u+v-w-z)*.5)@p))
                    y+=sum(phase*G[tuple(((pos+v-z)%L).T)]*H[tuple(((-pos+w-u)%L).T)])
                worst[3]=max(worst[3],float(abs(y/np.sqrt(len(I)*len(J))-target[i,j])))
for name,val,lim in zip(['periodic-relative','eight-root-relative','twisted-Matsubara-absolute','midpoint-Wick-absolute'],worst,[1e-12,1e-5,1e-10,1e-10]):
    print(name,'max',f'{val:.3g}','below',lim)
    assert val<lim
