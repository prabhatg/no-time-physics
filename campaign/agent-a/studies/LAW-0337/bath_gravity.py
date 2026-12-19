from bath import *
def test():
    gs=1/(1.22089e19)**2
    D=1.0
    for i,L in enumerate([11.545,18.419]):
        k=kstep(m,L)
        for e in (.1,100.,1000.):
            E=e*1e-9
            for R in (np.log(2*E*D/HC),100.):
                st=16*pi*gs**2*m**2*R
                # y=log(sin(theta/2)), dOmega=8 pi exp(2y)dy
                check=quad(lambda y:8*pi*np.exp(2*y)*(gs*m)**2*np.exp(-4*y)*2*np.exp(2*y),-R,0,epsabs=0,epsrel=1e-11)[0]
                assert abs(st/check-1)<1e-12
                u=3*k/(st*E)
                assert abs(k/(gs**2*m**2*E*u)/(16*pi*R/3)-1)<1e-12
                focal=8*pi*gs*u*(D/HC)**2
                si=u*GeV/HC**3
                assert abs(focal/(8*pi*G*si*D**2/c**4)-1)<1e-4
                print('gravity lengthID energy_eV log st_m2 u_J/m3 RicciD2 passes',i,e,'%.6f %.6g %.6g %.6g'%(R,st*HC**2,si,focal),bool(focal<.01))
        T=.983/170/H
        d=2*pi*T/(M*133e-9/HC)
        qmin=np.sqrt(.98*12*T*kstep(M,L)/(-np.log(.06)))
        assert 1000/d<qmin
        print('bounded isotropic transfer minimum cap GeV',i,'%.8g'%qmin)
    t=np.logspace(-7,8,2000)
    assert np.all(loss(t)>=.98*np.minimum(t*t/1e6,1))
    y=np.loadtxt('bath.dat')
    for a in y[(y[:,0]==0)&(y[:,2]==120)&(y[:,3]==2)]:
        E=a[1]*1e-9; u=a[12]*HC**3/GeV
        occ=2*pi*pi*u/(E**4*.01)
        # Compare final kick ensembles under changing the number of independently prepared particles.
        ntrial=a[11];x=a[6]
        p=-np.expm1(-x/ntrial)
        twin=-ntrial/10*np.log1p(-10*p)
        assert abs(twin/x-1)<1e-12
        print('short range E_eV f01 scatter mean exponent twin k/kNa heat/freeSites',a[1],*['%.8g'%z for z in [occ,a[5],x,twin,a[4]/kstep(m,11.545),(a[9]+a[10])*1.e-9/(6*(.983/120/H)*N*kstep(m,11.545)/m)]])
if __name__=='__main__':test()
