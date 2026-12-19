"""Work distribution of two energy measurements. Post-score budgeting."""
from cells import *
H,A,B,G,C,V=pair('joint',.1)
T,Vv,M,O=cell('joint')
def at(x):
    return sides(T/(1+x)+Vv*(1+x)+M)[0]+sides(T/(1-x)+Vv*(1-x)+M)[1]+.1*np.kron(O,O)
E,Q=eigh(H)
p=gibbs(E)
for h in (.0001,.001):
    U=np.eye(len(E),dtype=complex)
    for i in range(256):
        e,R=eigh(at((i+.5)*h/256),driver='evd')
        U=R@(np.exp(-1j*e*(10000/256))[:,None]*(R.T@U))
    e,R=eigh(at(h))
    def budget(name,Y,L,s):
        a=abs(L)**2
        prob=a/a.sum(0)*p
        dw=Y[:,None]-E[None,:]+s
        mean=np.sum(prob*dw)
        var=np.sum(prob*(dw-mean)**2)
        print(name,h,'mean sd N5',mean,np.sqrt(var),25*var/mean**2)
    U=R.T@U@Q
    budget('arm',e,U,2*support('joint')*h*h/(1-h*h))
    budget('cycle',E,U.T@U,0.)
# Linear work second moment. w = (p_low-p_high)|A|²/gap for ordered terms.
# For pair i<j multiply the one-way transition variance by p_i+p_j.
a=Q.T@A@Q
gap=E[:,None]-E[None,:]
w=-p[None,:]*np.expm1(-.25*gap)/np.where(gap==0,1,gap)*a**2
h=.00001
sig=2/h*np.sqrt(np.sum(p[None,:]*a*a*np.sinc(gap/(2*np.pi))**2))
k=p@np.diag(Q.T@B@Q)+4*support('joint')-(w*(1-np.sinc(gap/(2*np.pi))**2)).sum()
for i in range(16):
    z=gap*2**i/2
    f=4*np.sin(z)**2*np.sinc(z/np.pi)**2
    sig+=.5/h*np.sqrt(np.sum(p[None,:]*a*a*f))
    k-=(w*f).sum()/4
    if k<0:print('cycles upper linear-only N5',i+1,k,25*sig**2/k**2)
