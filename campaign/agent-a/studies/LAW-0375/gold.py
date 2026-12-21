"""Actual reported geometry scale, prospective force scan and tail certificate."""
from five import R,regular as r,K,D,kernel,uv,ytable,band,show
A=R(197)
Z=79
t=1-2*Z/A
c=Z*(Z-1)/A**(R(4)/3)
q=(2+7*(R('.093')-R('.036')/A**(R(1)/3)-R('.020')*t**2-R('.00014')*c+R('.0017')*t+R('.00055')*Z/A))/9
m=R('.7')
sphere=lambda x:3*(x*x.cosh()-x.sinh())/x**3
form=sphere(m*R('1.07'))
alpha=2*(q*form)**2*R('1e-12')
G=R('6.67430e-11')
mass=R('92.1e-6')*R('90.7e-6')
newton=[G*mass/(x*R('.001'))**2 for x in r]
corr=[alpha*y for y in K(r,m)]
show('Au charge form alpha',q,form,alpha)
for x,F,z in zip(r,newton,corr):
    show('gap mm Newton N extra N relative equal-error gap m',x,F,z*F,z,x*R('.001')*z/2)
ds=kernel(r,m)
ys=[1+z for z in corr]
show('D0 D1 D2 in normalized force units',*D(r,ys))
for e in ['1e-2','1e-12','1e-15','1e-16','1e-17','1e-18']:
    code,z=band(r,D(r,[y+R(0,e) for y in ys]))
    print('Y-error',e,code)
    if z:show('mu-interval',z[0])
# Fixed tangent at 0.7/mm. Share here means D0 weight, not bare spectral weight.
dm=D(r,[-m*x*x*(-m*x).exp() for x in r])
a,b,c=ds
slope=(dm[2]*a-c*dm[0])/(dm[1]*a-b*dm[0])
u,v=b/a,c/a
def slack(j):
    U,V=uv(r,R(j))
    return V-v-slope*(U-u)
lower=min(slack('.35'),slack('1.4'))
assert lower>0
show('slope endpoint slacks',slope,slack('.35'),slack('1.4'))
for key,raw in [('synthetic',ytable(r,[(m,R('.01'))])),('Au',ys)]:
    for err in ['1e-9','1e-6','1e-16','1e-18']:
        d0,d1,d2=D(r,[x+R(0,err) for x in raw])
        if d0>0:
            gap=(d2-v*d0-slope*(d1-u*d0))/d0
            show(key+' tail ceiling '+err,(gap/lower).upper())
        else:print(key,err,'pivot unresolved')
# Independent integral check of the curvature kernel on all three intervals:
# integral e^-mr/r ds = integral e^-mr dr. Triangular weights are quadratic in r.
import scipy.integrate as it
import math
for i in range(3):
    l,h,z=map(float,r[i:i+3])
    tri=lambda x:min((x*x-l*l)/(h*h-l*l),(z*z-x*x)/(z*z-h*h))
    val=it.quad(lambda x:.7**3*math.exp(-.7*x)*tri(x),l,z,points=[h])[0]
    assert abs(float(ds[i])-val)<1e-12
print('independent triangular integrals pass')
