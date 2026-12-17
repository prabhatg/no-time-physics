"""Arb transport from a cold projected energy disk and for correlated sources."""
import csv,tube
from tube import A,one,therm,thermP,field,coeff
from functools import lru_cache
def read(file):
    with open(file) as s:return [list(map(A,r)) for r in list(csv.reader(s))[1:]]
P=(A('34.50342350519143')-A('.5869782958233656'))/3
xc=(A(14)/17).log()
xh=(A(1000)/17).log()
data=read('hot.csv')
def cubic(l,r,w):
    d,c=l
    D,B=r
    return ((2*(d-D)/w+c+B)/w**2,(3*(D-d)/w-2*c-B)/w,c,d)
def cold():
    p=P
    rows=[]
    c=read('cold.csv')
    w=-xc/400
    for i in reversed(range(400)):
        a,b,g,d=cubic(c[i],c[i+1],w)
        p-=thermP(w,a,b,g,d,A(0))
        rows.append((xc+i*w,a,b,g,d,p))
    tube.rows=rows[::-1]
@lru_cache(None)
def basis(i):
    rows=[]
    p=P
    w=A(1)/32
    points=[(v[i],v[10+i]) for v in data]
    for j,(l,r) in enumerate(zip(points,points[1:])):
        poly=cubic(l,r,w)
        rows.append((j*w,*poly,p))
        p=thermP(w,*poly,p)
    return rows
def hot(i,q):
    # Affine interpolation, after integrating both endpoint traces.
    tube.rows=[tuple(a+q*(b-a) for a,b in zip(l,r)) for l,r in zip(basis(2*i),basis(2*i+1))]
def unit(m):return A('1.7e11')**4/(3*A('2.435e27')**2*(A(m)/1000)**2)
def start(r,y,v,w):
    def second(Y,V):
        return ((V*V+(1+Y)*(4*r*r+Y*Y)).sqrt()-V)/(1+Y)-2*r
    z=second(y,v).mid()
    return y,z,(w**2+(second(y+w*one,v+w*one)-z).abs_upper()**2).sqrt().upper()
def end(r,y,z,R):
    Y,Z=y+R*one,z+R*one
    h=r+Z/2
    V=(Y*Y/4-Z*(r+Z/4))/h-Y*h
    return Y,V,h,Z*(r+Z/4)-Y
def advance(C,state,x,t,k=11,cap=.14):
    y,z,R=state
    back=t>x
    indices=range(len(tube.rows))
    cnt=0
    for i in (indices if back else reversed(indices)):
        tube.idx=i
        nextx=((tube.rows[i+1][0] if i+1<len(tube.rows) else t) if back else tube.rows[i][0])
        r=therm(x,C)[0]
        n=int(abs(float(nextx-x))/min(.025,cap*float(r.lower())))+1
        step=(nextx-x)/n
        mag=step.abs_upper()
        for _ in range(n):
            span=x+step/2*(1+one)
            r,u,d=therm(span,C)
            assert d>.34 and d<2 and abs(u)<1
            f,g=field(y,z,r,u,d)
            rad=(2*mag*(f.abs_upper()+g.abs_upper())+A('1e-22')).upper()
            Y,Z=y+rad*one,z+rad*one
            f,g=field(Y,Z,r,u,d)
            assert mag*f.abs_upper()<rad and mag*g.abs_upper()<rad and r+Z/2>0
            q,s=coeff(x,y,z,C,k-1)
            qr,sr=coeff(span,Y,Z,C,k)
            def finish(Q,last):
                value=last
                for a in reversed(Q):value=value*step+a
                return value.mid(),value.rad()
            ny,dy=finish(q,qr[-1])
            nz,dz=finish(s,sr[-1])
            Y,Z=Y+R*2*one,Z+R*2*one
            h=r+Z/2
            assert h>0 and Y>-.5
            delta=1+Y/h**2
            mix=(Y*Y/4-Z*(r+Z/4))/h**3
            mu=d.upper()*(3+(delta.abs_upper()**2+mix.abs_upper()**2).sqrt())/2
            if not back:mu=(mu-3*d.lower()).upper()
            growth=(mag*mu).exp()
            assert growth<2
            R=(R*growth+(dy*dy+dz*dz).sqrt()).upper()
            y,z,x=ny,nz,x+step
            cnt+=1
        x=nextx
    r=therm(t,C)[0]
    return (y,z,R),end(r,y,z,R),cnt
light='5.43157422'
cases={light:('5.15723763924e-7','-9.24795275e-9','2.03815974e-8','9.34352946794e-7','-3.65332766e-9','2.739456e-8'),
       '20':('3.80443404294e-8','-1.85342795e-10','5.53520795e-9','6.89038139e-8','-7.43764668e-11','7.4397793e-9')}
def show(*args):print(*(float(x) if isinstance(x,A) else x for x in args),flush=True)
def bridge(m):
    y,v,K,Y,V,k=map(A,cases[m])
    C=unit(m)
    cold()
    tube.idx=0
    r=therm(xc,C)[0]
    # A_140^2 <= 1.1, Phi < 1.00001.
    init=start(r,y,v,K*A('1.05'))
    st,(a,b,_,_),n=advance(C,init,xc,A(0))
    amp=(((a-Y).abs_upper()**2+(b-V).abs_upper()**2/(1+a).lower())/(1+a).sqrt()).sqrt()/k
    show('cold',m,n,'center y z radius norm_upper',*st,amp.upper())
    assert amp<4
    hot(2,A(0))
    st,(a,b,h,X),n=advance(C,st,A(0),xh)
    show('entry',m,n,'Ylo Vhi h2lo Xlo',a.lower(),b.upper(),(h*h).lower(),X.lower())
    assert a>0 and b<0 and h>1 and X>0
def forward(i,q,m=light):
    hot(i,q)
    Y,V,k=map(A,cases[m][3:])
    st,(a,b,h,X),n=advance(unit(m),(A(0),)*3,xh,A(0),k=9,cap=.18)
    lo=((a-Y).abs_lower()**2+(b-V).abs_lower()**2/(1+a).upper()).sqrt()/((1+a).sqrt().sqrt()*k)
    return float(lo.lower()),float(st[-1]/k)
if __name__=='__main__':
    for m in cases:bridge(m)
