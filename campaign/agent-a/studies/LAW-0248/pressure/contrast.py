"""An interval test of the running model without sampling the renormalization scale."""
from flint import arb as A,arb_series as S,ctx
from bound import read,one,cubic
ctx.prec=112
ctx.cap=14
pi=A.pi()
z=A(3).zeta()
n=A(6)
B=[11-2*n/3,102-38*n/3,A(2857)/2-5033*n/18+325*n**2/54,
 A(149753)/6+3564*z-(A(1078361)/162+6508*z/27)*n+(A(50065)/162+6472*z/81)*n*n+1093*n**3/729]
def beta(a):
    v=a/4
    return -8*v*v*(B[0]+v*(B[1]+v*(B[2]+v*B[3])))
def rhs(y):
    a,b,c,h,l,u,r,p=y
    return [v/(16*pi*pi) for v in (41*a*a/3,-19*b*b/3,-14*c*c,
             h*(9*h-17*a/6-9*b/2-16*c),
             24*l*l+l*(12*h-9*b-3*a)-6*h*h+3*(2*b*b+(a+b)**2)/8)]+[beta(u),3*r*(-(a+3*b)/4+h+2*l)/(8*pi*pi),r*r/(8*pi*pi)]
def taylor(y,k):
    co=[[v] for v in y]
    for i in range(k):
        g=rhs([S(row,prec=i+1) for row in co])
        for j,row in enumerate(co):row.append(g[j][i]/(i+1))
    return co
def step(y,h):
    rad=A('.5')*h
    box=[v+one*rad for v in y]
    assert all(abs(v)<A('.5') for v in rhs(box))
    p=taylor(y,5)
    q=taylor(box,6)
    end=[]
    for t,e in zip(p,q):
        v=e[-1]
        for a in reversed(t):v=h*v+a
        end.append(v)
    return end,[x+h*(1+one)*v/2 for x,v in zip(y,rhs(box))]
def qcd(a,s,q):
    L=(s-1)*A(2).log()
    k=1-2*n/33
    t=1+n/6
    d=1+5*n/12
    F=A('237.2')+A('15.96')*n-A('.415')*n*n+135*t*(a*t).log()/2-165*d*k*L/8
    G=t.sqrt()*(-A('799.1')-A('21.96')*n-A('1.926')*n*n+495*t*k*L/2)
    M=-A('659.2')-A('65.89')*n-A('7.653')*n*n+1485*t*k*L/2
    J=(M*(a*t).log()-A('475.6')*a.log()-1815*d*k*k*L*L/16
       +(A('2932.9')+A('42.83')*n-A('16.48')*n*n+A('.2767')*n**3)*L+5000*q)
    deriv=-15*d/4+45*t*(t*a).sqrt()+(2*F+135*t/2)*a+5*G*a*a.sqrt()/2+(3*J+M-A('475.6'))*a*a
    return 8*pi*pi/45*deriv*beta(a)
def f(T,Y,s,q):
    g,w,_,y,l,a,r,p=Y
    c=4*pi*pi*a
    tau=r*(A(125)/T)**2/2
    ew=(395*w*w/288-10269*g*g/7776-w*g/32
        -y*(7*y/32-5*c/6-15*w/64-85*g/576)-l*(l+y/2-(g+3*w)/8)
        +tau*(y+2*l-(g+3*w)/4)-2*tau**2
        -(12*w*w*w.sqrt()*11/6*(A(11)/6).sqrt()*19/24-4*g*g*g.sqrt()*11/6*(A(11)/6).sqrt()*41/24)/(4*pi))/(4*pi)**2
    return qcd(a,s,q)+ew

ln2=A(2).log()
eg=A.const_euler()
zet=S([-1,1],prec=2).zeta()
zp=zet[1]/zet[0]
def pressure7(a,s):
    # a = alpha_s/pi. Keep log terms fixed by p3 and p5.
    L=(s-1)*ln2
    b,d=B[0]/2,B[1]/8
    t=1+n/6
    p3=30*t*t.sqrt()
    p50=t.sqrt()*(-A('799.1')-A('21.96')*n-A('1.926')*n*n)
    p7=(5*b*p50/2+3*d*p3/2)*L+15*b*b*p3*L*L/8
    G=8*pi*pi/45*beta(a)*7*a*a*a.sqrt()/2
    return G*p7,G*10000

def vacuum(g,w,y,l):
    # Eq. 6.7 at 173 GeV, divide through by 4 nu_0^4/T^4.
    m=A(173)**2*2/A(125)**2
    def V(w):return w*w*((4*l*m/w).log()+A(5)/6)
    return (1/l+4/(4*pi)**2*(m.log()+A(3)/2)
            +3/(16*pi*l)**2*(2*V(w)+V(w+g))
            -3*y*y/(4*pi*l)**2*((2*l*m/y).log()+A(3)/2))/4

def higgs(T,Y,s):
    g,w,_,h,l,a,r,p=Y
    t0=(A(125)/T)**2/2
    t=t0*r
    E1=(11*g/6).sqrt()
    E2=(11*w/6).sqrt()
    x,z=l/w,g/w
    y=(-t+(g+3*w)/16+l/2+h/4)/(w*w)
    assert y>A('.2')
    L=y.log()
    F=4*pi
    cond= -y.sqrt()/(2*pi)+(6*x+(3+z)*(-L/2-ln2+A(1)/4))/F**2
    cond+=(51*L/32+61*ln2/16+3*pi*pi/16+A(485)/64
           +x*(9*L/2+3*ln2+A(39)/4)+x*x*(-6*L-24*ln2+A(3)/2)
           +z*(-9*L/16-27*ln2/8+pi*pi/8+A(51)/32)
           +z*z*(-5*L/32-41*ln2/48+pi*pi/48+A(47)/192)
           +x*z*(3*L/2-3*ln2+A(21)/4))/(F**3*y.sqrt())
    m=s*ln2 # log(mu/(pi*T))
    b=m-2*ln2+eg
    c=g+3*w
    D2=-2*t*w*cond*(1+3/(2*F**2)*((c-8*l)*b-4*h*(m+eg)))
    D2-=t/3*(1-3/(2*F**2)*(c*(4*((w/pi).log()-m)+3*(b-eg)+eg+A(5)/3+2*zp)
                 +4*h*(b-ln2)+8*l*b))
    D2+=2*t/F**3*(g*E1+3*w*E2+g*g/(16*E1)+3*g*w/(4*(E1+E2))
            +w*w/(2*E2)*(A(35)/24+(2*E2/w).log()))-8*t*t/F**2*b
    return D2+4*p*t0*t0
def evaluate(T,y,s):
    m=f(T,y,s,0)
    a=y[5]
    u,v=pressure7(a,s)
    h=higgs(T,y,s)
    return m+h+u,qcd(a,s,1)-qcd(a,s,0),v,h,u

def bins(T,N):
    y=[A(i)**2 for i in ['.3583','.6478','1.1666','.9369']]+[A('.126'),(A('1.1666')/(2*pi))**2]
    y+=[A(1),vacuum(y[0],y[1],y[3],y[4])]
    h=(pi*T/346).log()/320
    for _ in range(320):y,_=step(y,h)
    w=A(2).log()/N
    vals=[]
    for i in range(-N,N):
        if i==0:ref=evaluate(T,y,A(0))
        y,Y=step(y,w)
        s=(2*i+1+one)/(2*N)
        vals.append(evaluate(T,Y,s))
    return vals,ref
def base(T):
    x=(A(T)/170).log()
    j=int(float(32*x))
    assert j<32*x and 32*x<j+1
    r,s=read('hot.csv')[j:j+2]
    p,q,g,h=cubic((r[4],r[14]),(s[4],s[14]),A(1)/32)
    t=x-A(j)/32
    return h+t*(g+t*(q+t*p))
if __name__=='__main__':
    N=512
    a,A0=bins(700,N)
    b,B0=bins(2000,N)
    c=A('1.46')
    print('T reference raw dq dk dHiggs-vac d7log')
    for T,z in [(700,A0),(2000,B0)]:
        print(T, float(base(T)),*(float(x) for x in z))
    raw=base(700)-c*base(2000)
    ref=A0[0]-c*B0[0]
    vals=[]
    for x,y in zip(a,b):
        z,u,v=[x[i]-c*y[i] for i in range(3)]
        vals.extend([z+i*u+j*v for i in (-1,1) for j in (-1,1)])
    for tag,shift in [('direct',0),('matched',raw-ref)]:
        W=[v+shift for v in vals]
        print(tag,'cells',2*N,'min,max',min(float(v.lower()) for v in W),max(float(v.upper()) for v in W))
        if tag=='matched':assert all(A('-.00575')<v and v<A('.00204') for v in W)
        else:assert all(A('-.01107')<v and v<A('-.00328') for v in W)
    def shape(file,T):
        x=(A(T)/170).log()
        j=int(float(32*x))
        assert j<32*x and 32*x<j+1
        r,s=read(file)[j:j+2]
        p,q,g,h=cubic(r[-2:],s[-2:],A(1)/32)
        t=x-A(j)/32
        return h+t*(g+t*(q+t*p))
    for name in ['curve.csv']+['old/'+case+'.csv' for case in ['abs','down','tail','tight','u']]:
        val=shape(name,700)-c*shape(name,2000)
        print(name,'W',float(val))
        assert val>A('.021')
