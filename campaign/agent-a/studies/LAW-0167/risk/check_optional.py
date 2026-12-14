"""Optional independent double-precision checks against the original 1-D integral."""
from scipy.integrate import quad
from scipy.special import ndtr
from math import sqrt,exp,pi
g=lambda a:1/sqrt(.00009+.3*a+.69991*a**4)
x=lambda a:4*pi/3*quad(lambda y:y**4*g(y)*quad(g,y,a)[0]**3,0,a)[0]
t,u,v=[1/x(1/(1+z)) for z in [0,.510,.934]]
print(t,u,v)
for A in [1,.5,.08*pi,.16*pi]:
 print(quad(lambda w:exp(-w*w/2)/sqrt(2*pi)*(ndtr((2.09973/A+sqrt(u-t)*w)/sqrt(v-u))-.5),0,15)[0])
