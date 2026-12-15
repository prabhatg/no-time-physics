from flint import arb as R, ctx
ctx.prec=150
for s in ['.1','.10652','.33','.4']:
    m=R(s)
    A=8*(m/2).asinh()
    c=(2*A.sinh()).log()
    h=(2*(A.cosh()-1)).log()
    gain=c-h+(3*A/2).tanh().log()
    base=3*(c+h)-2*(R('4.1')**2+4).log()
    assert gain>0
    assert base+gain>0 if m>R('.3') else base+gain<0
    print(s,'gain',gain,'new bulk lower',base+gain)
# Self-check on the real preparation sizes and a larger periodic slice.
from itertools import product
from collections import Counter
import numpy as np
for L in [4,6,12]:
    links=Counter((axis,2*x+i,y,z) for x,y,z,axis,i in
                  product(range(L//2),range(L),range(L),'yz',range(2)))
    assert set(links)==set(product('yz',range(L),range(L),range(L)))
    assert set(links.values())=={1}
    print('slice',L,'faces',len(links)//2)
for m in [.1,.10652,.33,.4]:
    A=8*np.arcsinh(m/2)
    u=np.arange(256)*np.pi/128
    w=1/(2*(np.cosh(A)-np.cos(u)))
    # Direct two-increment integral on a product grid, independent of Fourier expansion
    for phi in [0,.4,np.pi/2,np.pi]:
        num=np.sum(w[None,:]*w[:,None]/(2*(np.cosh(A)-np.cos(phi+u[None,:]-u[:,None]))))/w.sum()**2
        exact=np.sinh(3*A)/(2*np.sinh(A)*(np.cosh(3*A)-np.cos(phi)))
        assert abs(num-exact)<1e-12
        print('mass %.5f phase %.5f weighted mean %.9f'%(m,phi,num))
