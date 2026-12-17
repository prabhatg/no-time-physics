"""Real-ball certificate for the hot part of the backward map."""
from flint import arb as A,arb_series as S,ctx
ctx.prec=112
ctx.cap=16
L=(A(17000)/19).log()
xend=(A(1000)/17).log()
f0=A('.5869782958233656')
p0=(A('34.50342350519143')-f0)/3
def setup(coef):
    global K,a,b
    K=coef
    b=(A('.3159615898014326')-K*(4-2/L)/L**2)/2
    a=f0-b-K/L**2
setup(A(1))
one=A(0,1)
def therm(x,C):
    t=(-2*x).exp()
    w=1/(L+x)
    f=a*t*t+b*t+K*w*w
    g=2*b*t+K*(4-2*w)*w*w
    p=p0+a*(1-t*t)/4+b*(1-t)/2+K*(1/L-w)
    e=3*p+f
    return (C*e).sqrt()/t,f/e,1+g/(3*(e+p))
def field(y,z,r,u,d):
    h=r+z/2
    return d*(y+(z*(r+z/4)-y*y/4)/(h*h)),d*(2*z-y/h+u*r)
def coeff(x,y,z,C,k):
    r,u,d=therm(S([x,1],prec=k),C)
    yy,zz=[y],[z]
    for j in range(k):
        m,n=field(S(yy,prec=j+1),S(zz,prec=j+1),r,u,d)
        yy.append(m[j]/(j+1))
        zz.append(n[j]/(j+1))
    return yy,zz
def calc(m,y,v,width,k=12):
    C=A('1.7e11')**4/(3*A('2.435e27')**2*(A(m)/1000)**2)
    x=A(0)
    y,v,width=map(A,[y,v,width])
    r=therm(x,C)[0]
    def second(Y,V):
        return ((V*V+(1+Y)*(4*r*r+Y*Y)).sqrt()-V)/(1+Y)-2*r
    z=second(y,v).mid()
    R=(width**2+(second(y+width*one,v+width*one)-z).abs_upper()**2).sqrt().upper()
    print('initial',m,k,'z radius',float(z),float(R))
    cnt=0
    while True:
        r=therm(x,C)[0]
        step=A(min(.012, .095*float(r)))
        last=x+step>xend
        if last:step=xend-x
        else:assert x+step<xend
        span=x+step/2*(1+one)
        r,u,d=therm(span,C)
        assert d>1 and d<2 and u>0 and u<1
        # Picard box for the midpoint orbit, then normalized Taylor remainder.
        f,g=field(y,z,r,u,d)
        rad=(2*step*(f.abs_upper()+g.abs_upper())+A('1e-25')).upper()
        Y,Z=y+rad*one,z+rad*one
        f,g=field(Y,Z,r,u,d)
        assert step*f.abs_upper()<rad and step*g.abs_upper()<rad and r+Z/2>0
        q,t=coeff(x,y,z,C,k-1)
        qr,tr=coeff(span,Y,Z,C,k)
        def finish(Q,last):
            value=last
            for s in reversed(Q):value=value*step+s
            return value.mid(),value.rad()
        ny,dy=finish(q,qr[-1])
        nz,dz=finish(t,tr[-1])
        # Symmetric Jacobian in y,z. Enlarge midpoint orbit to cover all perturbed orbits.
        E=R*2
        Y,Z=Y+E*one,Z+E*one
        h=r+Z/2
        assert h>0 and Y>-.5
        delta=1+Y/h**2
        mix=(Y*Y/4-Z*(r+Z/4))/h**3
        mu=d.upper()*(3+(delta.abs_upper()**2+mix.abs_upper()**2).sqrt())/2
        growth=(step*mu).exp()
        assert growth<2
        R=(R*growth+(dy*dy+dz*dz).sqrt()).upper()
        y,z,x=ny,nz,x+step
        cnt+=1
        if last:break
    r=therm(x,C)[0]
    Y,Z=y+R*one,z+R*one
    h=r+Z/2
    V=(Y*Y/4-Z*(r+Z/4))/h-Y*h
    print('final',m,cnt,'Y z radius Vlo Vhi',*(float(w) for w in [y,z,R,V.lower(),V.upper()]),flush=True)
    assert V<0
    X=Z*(r+Z/2-Z/4)-Y
    print("entry Xlo Ylo h2lo",*(float(t.lower()) for t in (X,Y,h*h)))
    assert X>0 and Y>0 and h*h>1
if __name__=='__main__':
    calc('5.43157422','9.34353e-7','-3.65333e-9','8.23e-8')
    calc('20','6.89038e-8','-7.438e-11','2.24e-8')
