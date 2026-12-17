"""Real-ball certificate for the hot part of the backward map."""
from flint import arb as A,arb_series as S,ctx
ctx.prec=112
ctx.cap=16
import csv
xend=(A(1000)/17).log()
one=A(0,1)
def setup(alt=False):
    global rows,alternate
    alternate=alt
    rows=[]
    p=(A('34.50342350519143')-A('.5869782958233656'))/3
    with open('curve.csv') as src:
        samples=[list(map(A,r)) for r in list(csv.reader(src))[1:]]
    i=3 if alt else 1
    for j,(l,r) in enumerate(zip(samples,samples[1:])):
        d,c=l[i:i+2]
        D,B=r[i:i+2]
        a=(2*(d-D)*32+c+B)*32**2
        b=(3*(D-d)*32-2*c-B)*32
        rows.append((A(j)/32,a,b,c,d,p))
        p=thermP(A(1)/32,a,b,c,d,p)
    assert len(rows)==131
    bands()
def bands():
    global idx
    count=0
    with open('sm.csv') as src:
        for row in list(csv.reader(src))[1:]:
            T,w,dw,g,dg,s,ds=map(A,row)
            if T<170 or T>10000:continue
            x=(T/170).log()
            idx=int(float(32*x))
            assert x>rows[idx][0] and x<rows[idx][0]+A(1)/32
            r,u,_=therm(x,A(1))
            e=r**2*(-4*x).exp()
            assert abs((1-u)/3-w)<dw*(.27 if alternate else .12)
            assert abs(30*e/A.pi()**2-g)<dg*.75
            assert abs(7.5*(4-u)*e/A.pi()**2-s)<ds*.75
            count+=1
    print("alternate",alternate,"matched",count)
def thermP(t,a,b,c,d,p):
    return p+t*(d+t*(c/2+t*(b/3+t*a/4)))
def therm(x,C):
    x0,a,b,c,d,p=rows[idx]
    t=x-x0
    f=d+t*(c+t*(b+t*a))
    g=4*f+c+t*(2*b+3*t*a)
    p=thermP(t,a,b,c,d,p)
    e=3*p+f
    return (C*e).sqrt()*(2*x).exp(),f/e,1+g/(3*(e+p))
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
def calc(m,y,v,width,k0,k=14,forward=False,perturb=None):
    global idx
    idx=len(rows)-1 if forward else 0
    C=A('1.7e11')**4/(3*A('2.435e27')**2*(A(m)/1000)**2)
    x=xend if forward else A(0)
    y,v,width=map(A,[y,v,width])
    refy,refv,K=y,v,A(k0)
    if forward:y=v=width=A(0)
    r=therm(x,C)[0]
    def second(Y,V):
        return ((V*V+(1+Y)*(4*r*r+Y*Y)).sqrt()-V)/(1+Y)-2*r
    z=second(y,v).mid()
    R=(width**2+(second(y+width*one,v+width*one)-z).abs_upper()**2).sqrt().upper()
    print('initial',m,k,'z radius',float(z),float(R))
    cnt=0
    while True:
        r=therm(x,C)[0]
        direction=-1 if forward else 1
        bound=A(idx if forward else idx+1)/32
        if not forward and idx==len(rows)-1:bound=xend
        dist=(bound-x)*direction
        n=max(1,int(float(dist)/min(.011,.075*float(r)))+1)
        step=(bound-x)/n
        mag=step.abs_upper()
        span=x+step/2*(1+one)
        r,u,d=therm(span,C)
        assert d>.34 and d<2 and u>0 and u<1
        # Picard box for the midpoint orbit, then normalized Taylor remainder.
        f,g=field(y,z,r,u,d)
        rad=(2*mag*(f.abs_upper()+g.abs_upper())+A('1e-25')).upper()
        Y,Z=y+rad*one,z+rad*one
        f,g=field(Y,Z,r,u,d)
        assert mag*f.abs_upper()<rad and mag*g.abs_upper()<rad and r+Z/2>0
        q,t=coeff(x,y,z,C,k-1)
        qr,tr=coeff(span,Y,Z,C,k)
        def finish(Q,last):
            value=last
            for s in reversed(Q):value=value*step+s
            return value.mid(),value.rad()
        ny,dy=finish(q,qr[-1])
        nz,dz=finish(t,tr[-1])
        # Symmetric Jacobian in y,z. Enlarge midpoint orbit to cover all perturbed orbits.
        if perturb:
            assert not forward
            transported=perturb(R,r,u,d,Y,Z,mag)
        else:
            E=R*2
            Y,Z=Y+E*one,Z+E*one
            h=r+Z/2
            assert h>0 and Y>-.5
            delta=1+Y/h**2
            mix=(Y*Y/4-Z*(r+Z/4))/h**3
            mu=d.upper()*(3+(delta.abs_upper()**2+mix.abs_upper()**2).sqrt())/2
            if forward:mu=(mu-3*d.lower()).upper()
            growth=(mag*mu).exp()
            assert growth<2
            transported=R*growth
        R=(transported+(dy*dy+dz*dz).sqrt()).upper()
        y,z,x=ny,nz,x+step
        cnt+=1
        if n==1:
            x=bound
            if (forward and idx==0) or (not forward and idx==len(rows)-1):break
            idx+=direction
    r=therm(x,C)[0]
    Y,Z=y+R*one,z+R*one
    h=r+Z/2
    V=(Y*Y/4-Z*(r+Z/4))/h-Y*h
    print('final',m,cnt,'Y z radius Vlo Vhi',*(float(w) for w in [y,z,R,V.lower(),V.upper()]),flush=True)
    if forward:
        amp=(((Y-refy)**2+(V-refv)**2/(1+Y))/(1+Y).sqrt()).sqrt()
        print('free and normalized',amp.str(8),(amp/K).str(8))
        if alternate:assert amp/K<A('0.0001')
        else:assert amp/K>480 and amp/K<566
        return
    assert V<0
    X=Z*(r+Z/2-Z/4)-Y
    print("entry Xlo Ylo h2lo",*(float(t.lower()) for t in (X,Y,h*h)))
    assert X>0 and Y>0 and h*h>1
if __name__=='__main__':
    setup()
    for args in [('5.43157422','9.34352946794e-7','-3.65332766e-9','8.23e-8','2.739456e-8'),
                 ('20','6.89038e-8','-7.438e-11','2.24e-8','7.4397793e-9')]:
        calc(*args)
        calc(*args,forward=True)

    setup(True)
    calc('5.43157422','9.34352946794e-7','-3.65332766e-9','0','2.739456e-8',forward=True)
