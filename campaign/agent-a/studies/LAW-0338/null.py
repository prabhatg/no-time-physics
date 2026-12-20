"""Rigorous separated-source bounds per causal quadrant for expected Poisson kernels."""
from flint import arb,ctx
ctx.prec=160
for rho in (4096,16384,65536):
    r=arb(rho)/2
    z=r/64
    clip=(1-(1+z+z*z)*(-z).exp())/(2*r)
    Y=r/16
    farmax=(Y+Y*Y/2)*(-Y).exp()*arb(1.5).log()
    covermin=(arb(11)/9).log()*(1-(-arb(rho)/16).exp())
    covermax=(arb(rho).log()+1)/rho
    assert clip>0 and farmax/clip<arb('0.001') and covermin/covermax>10
    print('rho',rho,'cover ratio lower', (covermin/covermax).str(10),
          'signed magnitude ratio upper',(farmax/clip).str(10))
# Independent finite integral of x P(x) exp(-x) log(Z/x) by high precision quadrature.
import mpmath as mp
mp.mp.dps=65
for Z in (2,5,32,128):
    f=lambda x:x*(1-2*x+x*x/2)*mp.exp(-x)*mp.log(Z/x)
    assert abs(mp.quad(f,[0,Z])-((1+Z+Z*Z)*mp.exp(-Z)-1)/2)<mp.mpf('1e-55')
    print('quadrature',Z,'passed')
