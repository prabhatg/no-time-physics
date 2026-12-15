"""Fourier inner products of Weyl-displaced clouds give a small exact Gram block."""
import numpy as np
from modes import total
sx=np.array([[0,1],[1,0]])
g=np.ones(4)/2
r=np.eye(4)[0]
p=np.outer(r,r)
s=np.ones(2)/np.sqrt(2)
for L in (8,16,32,64):
    (var,W,noise,*_),_=total(L)
    Z=np.exp(-var/2)
    same=np.array([1.,0.])
    kicked=np.array([Z,np.sqrt(1-Z**2)])
    # Basis at right in frame of the translated static minimum
    shift=np.stack((kicked,[-kicked[1],kicked[0]]),axis=1)
    for model,r0,cap in [('full',r,1.),('projected',g,.25)]:
        T=np.kron(np.kron(p,sx),shift)
        state=lambda u:np.kron(np.kron(r0,s),u)
        for name,u,sign,expected in [('correlated',kicked,1,cap),('dephased',kicked,0,0),
                                     ('minus',kicked,-1,-cap),('static',same,1,cap*Z)]:
            v=sign*state(u)@T@state(same)
            assert abs(v-expected)<1e-12
            print(L,model,name,'%.10f'%v)
    print('full correlated excess %.9f, impulse second moment %.9f'%(2+W/2,W*W+noise))
