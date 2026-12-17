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
    a,b,c,h,l,u=y
    return [v/(16*pi*pi) for v in (41*a*a/3,-19*b*b/3,-14*c*c,
             h*(9*h-17*a/6-9*b/2-16*c),
             24*l*l+l*(12*h-9*b-3*a)-6*h*h+3*(2*b*b+(a+b)**2)/8)]+[beta(u)]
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
    g,w,_,y,l,a=Y
    c=4*pi*pi*a
    tau=(A(125)/T)**2/2
    ew=(395*w*w/288-10269*g*g/7776-w*g/32
        -y*(7*y/32-5*c/6-15*w/64-85*g/576)-l*(l+y/2-(g+3*w)/8)
        +tau*(y+2*l-(g+3*w)/4)-2*tau**2
        -(12*w*w*w.sqrt()*11/6*(A(11)/6).sqrt()*19/24-4*g*g*g.sqrt()*11/6*(A(11)/6).sqrt()*41/24)/(4*pi))/(4*pi)**2
    return qcd(a,s,q)+ew
def value(file,T):
    x=(A(T)/170).log()
    i=int(float(x*32))
    assert i<32*x and 32*x<i+1
    left,right=read(file)[i:i+2]
    t=x-A(i)/32
    a,b,c,d=cubic(left[-2:],right[-2:],A(1)/32)
    return d+t*(c+t*(b+t*a))
def bins(T,N):
    y=[A(i)**2 for i in ['.3583','.6478','1.1666','.9369']]+[A('.126'),(A('1.1666')/(2*pi))**2]
    h=(pi*T/346).log()/320
    for _ in range(320):y,_=step(y,h)
    w=A(2).log()/N
    vals=[]
    for i in range(-N,N):
        if i==0:ref=f(T,y,A(0),0)
        y,Y=step(y,w)
        s=(2*i+1+one)/(2*N)
        vals.append([f(T,Y,s,q) for q in (-1,1)])
    return vals,ref
if __name__=='__main__':
    N=1024
    a,A0=bins(700,N)
    b,B0=bins(2000,N)
    c=A('1.46')
    def base(T):
        # The central cubic is the q=0, scale-index 2 hot array.
        x=(A(T)/170).log()
        j=int(float(32*x))
        assert j<32*x and 32*x<j+1
        r,s=read('hot.csv')[j:j+2]
        p,q,g,h=cubic((r[4],r[14]),(s[4],s[14]),A(1)/32)
        t=x-A(j)/32
        return h+t*(g+t*(q+t*p))
    raw=base(700)-c*base(2000)
    vals=[raw+(p-A0)-c*(q-B0) for x,y in zip(a,b) for p,q in zip(x,y)]
    print('base D700 D2000',float(raw),float(A0),float(B0))
    print('cells bounds',2*N,min(float(v.lower()) for v in vals),max(float(v.upper()) for v in vals))
    assert all(abs(v)<A('.004') for v in vals)
    for file in ['curve.csv']+['shape/'+t+'.csv' for t in ['abs','down','tight','tail','u']]:
        W=value(file,700)-c*value(file,2000)
        assert W>A('.021')
        print(file,float(W))
