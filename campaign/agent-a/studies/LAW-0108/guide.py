"""Stationary shell Hamiltonian. Run independently for each guide sector."""
import numpy as np, csv
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from math import sqrt,pi,log
d=.0005680457090088548
h=.0001
def s(r,m):return np.sqrt(1-2*m/r)
def F(r,m,u):return m+u*s(r,m)-u*u/(2*r)
A=4*(1-s(4,.95))
a=4*(1-s(4,.85))
def B(b):return b*(s(b,.95)-s(b,1.3))
def m(e):return F(4,F(2,0,e),A)
T=pi*h/(d*(s(10,.95)-s(10,m(.02))))
cases=[(e,b,128,65) for e,b in [(.02,10),(.01,10),(.034,10),(.027,10),(.027,12),(.02,12)]]+[(.02,10,1024,257)]
def save(name,cols):
    f=open(name+'.csv','w')
    w=csv.writer(f,lineterminator='\n')
    w.writerow(cols.split())
    return f,w.writerow
def setup(e,b,L):
    r=np.linspace(4,b,L+1)
    q=r*(s(r,.85)-s(r,.95))
    low=F(4,F(2,0,e),a)
    mid=F(r,low,q)
    assert abs(mid[0]-m(e))<1e-13
    mid[0]=m(e)
    j=np.arange(1,L+1)
    return mid,np.sqrt(j*(L+1-j))*pi*h/T
def diag(e,b,L,k):
    mid,o=setup(e,b,L)
    return F(b,mid,B(b)+k*d),o
def run(e,b,L,N,write,probe):
    R=N//2
    U=np.empty((2,N+2,3,L+1),complex)
    times=np.array([0,T/2,T])
    for x in (0,1):
        mid,o=setup(x*e,b,L)
        for k in range(-R,R+3):
            mass=B(b)+k*d
            D=F(b,mid,mass)
            p=np.max((1/(s(b,mid)*s(b,D))-1)/4)
            assert p<1 and mass>0 and min(s(b,mid)-mass/b)>0
            if x==0 or k in (-R,0,R+2):
                w,V=eigh_tridiagonal(D-D[0],o,lapack_driver='stev' if L<300 else 'stemr')
            else:
                w,V=eigh_tridiagonal(D-D[0],o,lapack_driver='stemr')
            amp=(np.exp((-1j/h)*times[:,None]*w)*V[0])@V.T
            amp*=np.exp(-1j*D[0]*times[:,None]/h)
            U[x,k+R]=amp
            for i,z in enumerate(amp):
                P=abs(z)**2
                J=2*np.real((z[1:].conj()*z[:-1])@o)
                err=P@D+J-D[0]
                assert max(abs(P.sum()-1),abs(err))<1e-7
                if x==0:assert abs(P[-1 if i==1 else 0]-1)<1e-7
                write([e,b,L,x,k,i,D[0],D[-1]-D[0],p,P[0],P[-1],P@np.arange(L+1)/L,J,err,P.sum()-1])
            if k==0:
                for j in range(L+1):
                    probe([e,b,L,x,j,D[j],abs(amp[1,j])**2,abs(amp[2,j])**2,amp[2,j].real,amp[2,j].imag])
    np.save('u%d_%d_%d.npy'%(round(1000*e),b,L),U)
def geom():
    f,w=save('geometry','e b m arrival incident compensated_launch radar proper_length recoil_new_mass pressure_max')
    for b in [10,12]:
        for e in (0,.01,.02,.027,.034):
            u=m(e)
            E=.1/s(4,.95)*s(4,u)/s(b,u)
            light=b-4+2*u*log((b-2*u)/(4-2*u))
            t=light*s(b,u)
            width=quad(lambda r:1/s(r,u),4,b)[0]
            radar=2*s(b,u)*quad(lambda r:1/(1-2*u/r),4,b)[0]
            assert abs(radar-2*t)<1e-10
            # Check stress in all static intermediate inserts and both inner states.
            r=np.linspace(4,b,1025)
            lo=F(4,F(2,0,e),a)
            hi=F(r,lo,r*(s(r,.85)-s(r,.95)))
            p=max(1/s(2,F(2,0,e)),1/(s(4,F(2,0,e))*s(4,u)),max(1/(s(r,lo)*s(r,hi))))
            assert (p-1)/4<1
            w([e,b,u,t,E,.1/s(b,.95)*s(b,u)/s(4,u),radar,width,sqrt(B(b)**2+2*B(b)*E),(p-1)/4])
    f.close()
if __name__=='__main__':
    print('boundary time',T,'angular rate',2*pi/T)
    geom()
    f,w=save('sectors','e b L x step halfcycles M0 detuning max_outer_pressure_ratio Psource Preceiver mean_site_fraction hopping mean_energy_error norm_error')
    g,v=save('profile','e b L x j mass Pmid Pfinal real_final imag_final')
    for z in cases:
        print(z,flush=True)
        run(*z,w,v)
    f.close();g.close()
