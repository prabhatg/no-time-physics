"""Perturb the actual equation of state at fixed energy density. See trace.md."""
import tube
from tube import A,one,field
def compare(R,r,u,d,Y,Z,mag):
    # Direction here strictly backward. q=(u_alt-u)/(4-u_alt).
    q=tol*u.abs_upper()/(4-(1+tol)*u.abs_upper())
    assert (1+tol)*u.abs_upper()<1
    f,g=field(Y,Z,r,u,d)
    S=q*(f*f+(g+(4-u)*r*d)**2).sqrt()
    E=(2*(R+mag*S)).upper()
    Y,Z=Y+E*one,Z+E*one
    h=r+Z/2
    assert h>0 and Y>-.5
    delta=1+Y/h**2
    mix=(Y*Y/4-Z*(r+Z/4))/h**3
    mu=d.upper()*(1+q)*(3+(delta.abs_upper()**2+mix.abs_upper()**2).sqrt())/2
    growth=(mag*mu).exp()
    assert growth<2
    return ((R+mag*S)*growth).upper()
if __name__=='__main__':
    tube.setup()
    for m,y,v,width,K in [('5.43157422','9.34352946794e-7','-3.65332766e-9','8.23e-8','2.739456e-8'),
                          ('20','6.89038e-8','-7.438e-11','2.24e-8','7.4397793e-9')]:
        tol=A('.015')
        end=3000 if m!='20' else 5500
        tube.xend=(A(end)/170).log()
        tube.rows=tube.rows[:int(float(32*tube.xend))+1]
        print('reference density GeV',end)
        print("relative tolerance",float(tol))
        tube.calc(m,y,v,width,K,perturb=compare)
        tube.setup()
