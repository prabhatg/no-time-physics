# Agent B: does a smooth exit from low-scale inflation prepare a heavy scalaron without the launch residual?
# Units of A's reheat model: x=mt, h=H/m, densities in C=3M^2 m^2, Y=Phi-1, V=dY/dx.
# Matter: vacuum energy v (trace 4v) converting at rate c(x) into dust d (trace d), dust decaying at rate g into radiation b (trace 0).
import numpy as np
from scipy.integrate import solve_ivp
def hub(r,y,v): return (np.sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
def run(hinf,cw,g,launch,xend=None):
    v0=hinf**2
    if launch=='desitter':      # exact de Sitter fixed point: Y=4v, h^2=v, V=0, then a smooth turn-on of conversion
        z0=[4*v0,0.0,v0,0.0,0.0]
        xc=8.0/hinf
        c=lambda x:cw*hinf*0.5*(1+np.tanh((x-xc)/(2.0/hinf)))
    else:                       # A-style abrupt launch: pure dust at the static minimum Y=d, V=0
        z0=[v0,0.0,0.0,v0,0.0]; c=lambda x:0.0
    def f(x,z):
        Y,V,vv,d,b=z; h=hub(vv+d+b,Y,V)
        return [V,4*vv+d-Y-3*h*V,-c(x)*vv,-3*h*d+c(x)*vv-g*d,-4*h*b+g*d]
    xend=xend or 60.0/hinf**1+400
    s=solve_ivp(f,(0,xend),z0,rtol=1e-10,atol=1e-16,method='DOP853',max_step=0.2)
    Y,V,vv,d,b=s.y[:,-1]; h=hub(vv+d+b,Y,V)
    q=Y-(4*vv+d); amp=np.sqrt(q*q+V*V/(1+Y))
    return amp*(1/(2*h))**0.75, d/b, h
if __name__=="__main__":
  print("comoving free amplitude A*(1/2h)^(3/4); all of the dark matter at 5.43 meV needs about 1.2e-6 (order of magnitude)")
  print(" h_inf  gamma/h_inf  abrupt-dust-launch  smooth-inflation-exit   (dust/rad at end, h at end)")
  for hinf in (0.3,0.1,0.05):
      for gr in (0.3,1.0):
          g=gr*hinf
          a1=run(hinf,1.0,g,'abrupt'); a2=run(hinf,1.0,g,'desitter')
          print(" %.2f   %.1f        %.2e             %.2e              (%.1e, %.1e)"%(hinf,gr,a1[0],a2[0],a2[1],a2[2]))
