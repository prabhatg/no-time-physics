"""Independent algebra, stationary phase targets and stored distribution checks."""
import numpy as np
from fractions import Fraction as Q
from ring import *
import gzip
def test():
    # Z3 witnesses, including an unphysical root.
    F=lambda x:100-x*x
    assert F(-2)>F(-3) and F(1)<F(0)
    assert F(-3)-F(-4)!=F(-4)-F(-5)
    x=y=Q(141,5);t=1/x
    assert x*t==y*t==1 and x*y*t%1==Q(1,5)
    assert (1+3)==2*2 and 1-3!=0
    f,w=sheet('phase','case k x y differential_cycles residual_mod_one')
    from binding import configs
    for name,t,q,L,rule in configs():
        E=mass(.02,10,q,0)
        J=E[3]-E[2]-E[1]+E[0]
        print(name,'static mixed phase modulo',np.angle(np.exp(-1j*J*t/h)))
        for k in range(-16,18):
            D=mass(.02,10,q,k)
            for i in range(4):
                cycles=((D[i]-D[0])-(E[i]-E[0]))*t/(2*pi*h)
                w([name,k,i//2,i%2,cycles,cycles-round(cycles)])
                if name in ['double','idle']:assert abs(cycles-round(cycles))<1e-7
    f.close()
    for file in ['results','follow','local','binding']:
        a=np.genfromtxt(file+'.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
        print(file,len(a),int(sum(a['partial'])),int(sum(a['full'])),max(a['max_deficit']))
        assert max(a['max_deficit'])<2e-11
        assert max(a['ground']-1)<1e-7
        if file=='binding':
            assert set(a['name'][a['full']==1])=={'double','idle'}
            assert max(a['negativity'][a['name']=='bound'])<.003
        if file=='results':assert max(a['full'])==0
    # Constant local labels and edge-current identity in the reduced ring
    rng=np.random.default_rng(109)
    for L in [32,64]:
        S=np.roll(np.eye(L,dtype=complex),-1,axis=0);S[-1,0]=1j
        P=-.5j*(S-S.conj().T)
        psi=rng.normal(size=L)+1j*rng.normal(size=L)
        for K in [P,np.diag(rng.random(L))+P]:
            H=-K@K
            flux=2*np.imag(psi.conj()[:,None]*H*psi[None,:])
            assert np.max(abs(flux+flux.T))<1e-12
            assert np.max(abs(flux.sum(axis=1)-2*np.real(psi.conj()*(-1j*H@psi))))<1e-12
if __name__=='__main__':test()
