"""Arb controls for the decimals, with LAW-0246 tube.calc unchanged."""
from flint import arb as A,arb_series as S,ctx
import csv
ctx.prec=112
ctx.cap=16
xend=(A(1000)/17).log()
one=A(0,1)
alternate=True
def controls(l,r):
    y,d=l
    Y,D=r
    b=[y,y+d/96,Y-D/96,Y]
    v=96*(b[2]-b[1])
    g=[d,(d+2*v)/3,(2*v+D)/3,D]
    return b,g,[4*t+u for t,u in zip(b,g)]
def setup(name):
    global rows,idx
    rows=[]
    p=(A('34.50342350519143')-A('.5869782958233656'))/3
    minG=A(100); maxcs=A(1)/3; minF=A(10)
    with open(name+'.csv') as src:
        samples=[list(map(A,r)) for r in list(csv.reader(src))[1:]]
    with open('curve.csv') as src:
        central=[list(map(A,r)) for r in list(csv.reader(src))[1:]]
    if name.startswith(('lock','annulus')):
        from fractions import Fraction as R
        def decimal(file):
            with open(file+'.csv') as src:
                return [list(map(R,r[:3])) for r in list(csv.reader(src))[1:]]
        a,z=decimal(name),decimal('curve')
        i=int(name.removeprefix('lock').removeprefix('annulus'))
        j0=40 if name.startswith('annulus') else 10
        if j0==40:assert a[:33]==z[:33]
        assert a[i:]==z[i:] and a[0]==z[0]
        delta=sum(l[1]-r[1] for l,r in zip(a,z))
        assert abs(delta)<R('1e-10')
        a[j0][1]-=delta
        samples[j0][1]=A(a[j0][1].numerator)/a[j0][1].denominator
        def integral(X):
            return sum(((r[1]+l[1])/2+(l[2]-r[2])/384)/32 for l,r in zip(X,X[1:]))
        assert integral(a)==integral(z)
        print('lock GeV and exact pressure correction',float(170*(A(i)/32).exp()),str(delta))
    assert len(samples)==132
    for j,(l,r) in enumerate(zip(samples,samples[1:])):
        assert l[0]==A(j)/32 and r[0]==A(j+1)/32
        d,c=l[1:]
        D,B=r[1:]
        a=(2*(d-D)*32+c+B)*32**2
        b=(3*(D-d)*32-2*c-B)*32
        rows.append((A(j)/32,a,b,c,d,p))
        p=thermP(A(1)/32,a,b,c,d,p)
        f,dx,g=controls(l[1:],r[1:])
        for i in range(4):
            assert f[i]>0 and g[i]>-1
            if name.startswith('sub'):assert g[i]>0
            if (A(j+1)/32)>(A(5000)/170).log():minF=min(minF,f[i].lower())
            minG=min(g[i].lower(),minG)
        maxcs=max(maxcs,(1/(3+minG/(4*A(11)))).upper()) if minG<0 else maxcs
    if name.startswith('free'):assert minF>A('.0219') and minG>A('-.951')
    if name=='sub0':assert minF>A('.01240')
    if name=='sub2':assert minF>A('.0007333')
    if name=='subw':assert minF>A('.0010046')
    if name=='lock80':assert minG>A('-.934')
    if name=='lock110':assert maxcs<A('.333444')
    if name.startswith(('annulus','lock')):
        assert any(4*y+d<0 for _,y,d in samples)
    print('certified floor 5-10 TeV',float(minF),flush=True)
    print('G lower, cs^2 upper',float(minG),float(maxcs))
    def pair(r):
        out=[]
        for temp in [700,2000,3000,10000]:
            x=(A(temp)/170).log()
            i=int(float(x*32))
            assert i<32*x and 32*x<i+1
            y=(x-i/A(32))*32
            F=controls(r[i][1:3],r[i+1][1:3])[0]
            out.append(sum(a*b for a,b in zip(F, [(1-y)**3,3*y*(1-y)**2,3*y*y*(1-y),y**3])))
        return out+[out[0]-A('1.46')*out[1]]
    base,res=pair(central),pair(samples)
    print(name,'reference f700 2k 3k 10k W',*(float(x) for x in base))
    print(name,'candidate f700 2k 3k 10k W',*(float(x) for x in res))
    if name[-1]!='0' or name.startswith(('lock','annulus')):
        assert abs(res[-1]-base[-1])<A('1e-8')
    if name[-1] in '23':
        n=int(name[-1])
        assert all(abs(x-y)<A('1e-8') for x,y in zip(base[:n],res[:n]))
    if name.startswith(('lock','annulus')):assert all(abs(x-y)<A('1e-8') for x,y in zip(base[:3],res[:3]))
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
            assert abs((1-u)/3-w)<dw
            assert abs(30*e/A.pi()**2-g)<dg
            assert abs(A('7.5')*(4-u)*e/A.pi()**2-s)<ds
            count+=1
    print(name,'Bernstein verified. Rows',count)
    assert count==779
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
        assert d>.34 and d<2 and abs(u)<1 # strict positivity already follows from Bernstein controls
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
        if alternate:assert amp/K<A('1.82e-8') and Y>0 and Y<A('.00001')
        else:assert amp/K>480 and amp/K<566
        return
    assert V<0
    X=Z*(r+Z/2-Z/4)-Y
    print("entry Xlo Ylo h2lo",*(float(t.lower()) for t in (X,Y,h*h)))
    assert X>0 and Y>0 and h*h>1
if __name__=='__main__':
    import sys
    for name in sys.argv[1:]:
        setup(name)
        calc('5.43157422','9.34352946794e-7','-3.65332766e-9','0','2.739456e-8',forward=True)
