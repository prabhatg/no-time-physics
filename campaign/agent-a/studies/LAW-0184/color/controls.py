import numpy as np
scalar=4.1
l=1/scalar**2
def g(c,x):return x*(c-x)/(1-x*c)
def pole(c,L=l,a=1.):
    R=1-sum(g(t,L*a*a) for t in c)
    return (R+L*L)/(L*(1+R))
def ratio(j):
    return 1/pole([0]*j+[1]*(3-j))
def derivative(z,x):return x*(1-x*x)/(1-x*z)**2
def meson(a=1.,L=l):
    Z=pole([1]*3,L,a)
    M=np.arccosh(Z)
    d=derivative(1,L*a*a)/derivative(Z,L)
    return M,np.sqrt(d*M/np.sinh(M)) if M>0 else np.sqrt(d)
def free(c,m=.1):
    r=1+m+sum(1-z for z in c)
    return np.arccosh((1+r*r+sum(1-z*z for z in c))/(2*r))
def photon(c,v=1.):
    return 2*np.arcsinh(v*np.sqrt(sum(1-z for z in c)/2))
def fmt(y):return ' '.join('%.9g'%a for a in np.atleast_1d(y))
def walk():
    # Direct 8 directed states independently check scalar partial fractions.
    d=np.vstack([np.eye(4),-np.eye(4)])
    B=(1+d@d.T)/2
    for a in [.9,1,1.1]:
        for p in np.random.default_rng(184).normal(size=(11,4)):
            w=np.exp(1j*(d@p))*np.tile([l]*1+[l*a*a]*3,2)
            Z=4+2*w@np.linalg.solve(np.eye(8)-B*w,np.ones(8))
            denom=1-sum(g(np.cos(p),np.array([l,*[l*a*a]*3])))
            assert abs(Z*denom-4)<1e-12
    print('lambda',fmt(l))
    print('spatial hopping, M, c, gluon if beta_s/beta_t=a^2')
    for a in [.9,1,1.1]:
        print(fmt([a,*meson(a),a]))
    for L in [.16,.23,.249,.25]:
        print('critical check',fmt([L,*meson(1.,L)]))
    for j in range(4):
        c=[0]*j+[1]*(3-j)
        z=pole(c)
        print('star meson R photon freeWilson',j,fmt([np.arccosh(z),1/z,photon(c),free(c)]))
    for h in [.01,.001,.0001]:
        def sec(f):return np.sqrt((f([np.cos(h),1,1])**2-f([1]*3)**2)/h**2)
        print('secant h photon Wilson pair',fmt([h,sec(photon),sec(free),sec(lambda c:np.arccosh(pole(c)))]))
    # Period-4 Fourier inverse check including contact.
    for j in range(4):
        c=[0]*j+[1]*(3-j)
        G=np.fft.ifft([4*l/(1-sum(g(np.array(c),l))-g(y,l)) for y in (1,0,-1,0)]).real*3
        print('C012',j,fmt(G[:3]))
        assert abs(G[2]/G[1]-ratio(j))<1e-14
def thermal():
    print('L beta v photon/(pi^2/15) gluons fermions meson mD^2/(gT)^2 kmin/T')
    for L in (32,64,128):
        # reflect axes analytically, retaining multiplicities.
        p=np.arange(L//2+1)*2*np.pi/L
        w=1+((p>0)&(p<np.pi)).astype(int)
        W=np.einsum('i,j,k->ijk',w,w,w)/L**3
        c=list(np.meshgrid(*([np.cos(p)]*3),indexing='ij'))
        E=free(c);M=np.arccosh(pole(c))
        for beta in [8,16,32]:
            for v in [.9,1.,1.1] if L==64 and beta==16 else [1.]:
                P=photon(c,v)
                def rho(E,spin):
                    e=np.exp(-beta*E)
                    if spin==1 and E[0,0,0]==0:e[0,0,0]=0
                    return beta**4*np.sum(E*W*e/(1-spin*e))
                def fluct(E,spin):
                    e=np.exp(-beta*E)
                    if spin==1:e[0,0,0]=0
                    return beta**3*np.sum(W*e/(1-spin*e)**2)
                print(fmt([L,beta,v,2*rho(photon(c),1)/(np.pi**2/15),16*rho(P,1),24*rho(E,-1),rho(M,1),
                    6*fluct(P,1)+4*fluct(E,-1),beta*2*np.pi/L]))
if __name__=='__main__':walk();thermal()
