from bulk import np,pi,grid,mf,K,pole,matrix,kernel
def vacuum(N):
    k,w=grid(N)
    y,z,o=k[:,None,None],k[None,:,None],k[None,None,:]
    A=4+mf-np.cos(y)-np.cos(z)-np.cos(o)
    r=np.sin(y)**2+np.sin(z)**2
    E=np.arccosh((1+A*A+r+np.sin(o)**2)/(2*A))
    b=2*(r+(np.sin(o)**2-(A-np.cosh(E))*np.cos(o))**2)/(A*np.sinh(E))**2
    return np.einsum('i,j,k,ijk',w,w,w,b/(4*np.sinh(E)**2*np.tanh(E)))
for n in (32,56,80):
    s=vacuum(n)
    print('N',n,'vacuum stiffness %.10f alpha_inv %.9f match'%(s,4*pi*(K+s)),abs(s-.0422909)<1e-5)
c,B,R=kernel(12,56)
kap=pole(12,56)[1]
for q in (pi/2,1j*kap):
    d=4*np.sin(q/2)**2
    expected=c+d*np.sum(R/(B+d))
    actual=matrix(12,32,q,True)
    print('q',('i_kappa' if np.iscomplex(q) else 'pi/2'),'projected %.10f direct %.10f'%(expected.real,actual))
    if np.iscomplex(q):
        print('pole residual / chi <1e-6',abs(K*d+actual)/c<1.e-6)
    else:
        print('agreement to 1e-7',abs(actual-expected)<1.e-7)
from scipy.special import zeta
for t in (12,16,24,32,48,64):
    # E=k-a k³ with angular mean a=1/40 or 1/40+1/24.
    # -a*T² integral x^5 (x/(e^x-1))' dx = 600*a*zeta(6)*T²
    cont=pi**2/15+600*(1/40)*zeta(6)/(pi*t)**2-2*(t/256)**3
    disc=cont+600*(1/24)*zeta(6)/(pi*t)**2
    print(t,'leading fixed-side smooth continuation %.8f discrete %.8f'%(cont,disc))
