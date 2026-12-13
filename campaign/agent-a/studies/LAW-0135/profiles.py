"""Sine-Galerkin eigenvalues with independent quadrature and exact interval bounds."""
import csv
from fractions import Fraction as Q
import numpy as np
from scipy.fft import dct
from scipy.linalg import eigvalsh
from scipy.integrate import quad
pi=np.pi
def data(name,x):
    if name=='sine':
        D=1+.3*np.sin(2*pi*x)
        f=.6*pi*np.cos(2*pi*x)/D
        return 25*D/16, .75*f*f+.6*pi*pi*np.sin(2*pi*x)/D
    if name=='gauss':
        t=(x-.4)/.15
        r=.8*np.exp(-t*t)
        return 1+r,(3*t*t*(r/(1+r))**2-(2*t*t-1)*r/(1+r))/.15**2
    if name=='flat':return 1+0*x,0*x
    if name=='affine':return 2/(1+.2*x)**2,0*x
    if name=='sec':return 1.25/np.cos(.5*x)**2,-.25+0*x
    j=int(name[-1])
    t=2*pi*j*x
    return 25/16*np.exp(.2*(1-np.cos(t))),pi*pi*j*j*(.04*np.sin(t)**2-.4*np.cos(t))

def spectral(name,M,grid):
    # orthonormal sin i pi x and sin j pi x give cos(i-j) minus cos(i+j)
    x=(np.arange(grid)+.5)/grid
    _,V=data(name,x)
    co=dct(V,type=2)/(2*grid)
    I=np.arange(1,M+1)
    H=co[abs(I[:,None]-I)]-co[I[:,None]+I]+np.diag((pi*I)**2)
    return eigvalsh(H,driver='evd')-(pi*I)**2

def cert(j,n):
    # Rigorous support-specific bound in pi^2 units.
    c={2*j:Q(-2*j*j,5),4*j:Q(-j*j,50)}
    a=sum(map(abs,c.values()))
    b=sum(v*v for v in c.values())/2
    d=2*n-1
    assert n>4*j and d>2*a
    center=Q(j*j,50)+sum(v*v/(2*(4*n*n-i*i)) for i,v in c.items())
    width=2*a*b/(d*(d-2*a))
    return center-width,center+width
def shift_limits(j,n):
    lo,hi=cert(j,n)
    N=25*n//2
    # sqrt(n^2+z)-n = z/(sqrt(n^2+z)+n), 0<z<1
    assert 0<lo<hi<1
    lower=N*lo/(2*n+hi/(2*n))
    upper=N*hi/(2*n)
    return lower,upper

if __name__=='__main__':
    lengths={}
    with open('profiles.csv','w') as f,open('drift.csv','w') as g:
        tab=csv.writer(f,lineterminator='\n')
        tab.writerow('profile n squared_gap_320 squared_gap_448 mean finite_minus_mean survey_length'.split())
        dt=csv.writer(g,lineterminator='\n')
        dt.writerow('j n scalar_count model_low model_high readout_low readout_high low_exact high_exact'.split())
        for name in ['flat','affine','sec','sine','gauss','ripple1','ripple2']:
            mu=quad(lambda x:data(name,x)[1],0,1,epsabs=1e-12,epsrel=1e-12)[0]
            length=quad(lambda x:data(name,x)[0]**(-.5),0,1,epsabs=1e-13)[0]
            lengths[name]=length
            s=spectral(name,320,4096)
            t=spectral(name,448,8192)
            print(name,"mean",format(mu,'.12f'),"n=256",format(t[255],'.12f'),"max refinement difference",format(max(abs(s[:256]-t[:256])),'.3g'))
            assert abs(t[255]-mu)<.001
            for n in [1,2,8,16,32,64,128,256]:
                tab.writerow([name,n,s[n-1],t[n-1],mu,t[n-1]-mu,length])
                assert abs(t[n-1]-s[n-1])<1e-7
            if name.startswith('ripple'):
                j=int(name[-1])
                for n in [32,64]:
                    lo,hi=cert(j,n)
                    assert float(lo)<t[n-1]/pi**2<float(hi)
                    L,U=shift_limits(j,n)
                    l,u=L-Q(1,32),U+Q(1,32)
                    assert (u<Q(1,5) if j==1 else l>Q(2,5))
                    print("ripple",j,n,"guarded",float(l),float(u))
                    dt.writerow([j,n,25*n//2,float(L),float(U),float(l),float(u),l,u])
        assert abs(lengths['ripple1']-lengths['ripple2'])<1e-12
