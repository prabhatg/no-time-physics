from mpmath import mp as m
from sympy import Matrix, Rational as Q, eye, diag, symbols, simplify
from z3 import Reals, SolverFor, unsat, sat

def expect(label, verdict, *premises):
    solver = SolverFor("QF_NRA")
    solver.add(*premises)
    assert solver.check() == verdict
    print(label, verdict)

t, jx, jz, x, z, d, y, g, a, b, u, v, c, p0, rho = Reals("t jx jz x z d y g a b u v c p rho")
def ray(s, j, r):
    return t + 2*s*j + r
antipodal = (ray(1,jz,z)+ray(-1,jz,z)-ray(1,jx,x)-ray(-1,jx,x))/2
expect("angular cancellation",unsat,antipodal != z-x)
expect("one-sided false shear",sat,x==z,ray(1,jz,z)!=ray(1,jx,x))
expect("perfect fluid at nonzero relative strain",unsat,y>0,d!=0,(z-x)*y==-d,antipodal==0)
expect("free shear",sat,y>0,d!=0,(z-x)*y==-d,g>0,antipodal==g*a)
expect("unique determinant",unsat,a>0,b>0,a**3==b**3,a!=b)
expect("background missing energy",unsat,c>0,rho>0,g>0,3*u==g*rho,
       3*u*(4-c)/3-4*g*rho/3>=0)
expect("two-epoch variable load",unsat,a>0,b>0,u>0,v>0,a*v==b*u,
       a*(v+1)==b*u)
# Matrix mixed-index inverse over a rational Lorentz frame with time-space tilt.
I=eye(4)
eta=diag(-1,1,1,1)
boost=Matrix([[Q(5,4),0,0,Q(3,4)],[0,1,0,0],[0,0,1,0],[Q(3,4),0,0,Q(5,4)]])
assert boost.T*eta*boost==eta
SL=boost.inv()*diag(Q(7,5),Q(2,3),1,Q(8,7))*boost
SR=diag(Q(10,9),1,Q(5,6),Q(4,3))
def project(S):
    return S-(S.trace()-3)*I
def invert(D):
    return D+(1-D.trace()/3)*I
def recover(D,H):
    left=invert(D)
    rightA=2*I-left/left.det()-H
    assert rightA.det()>0
    return left,rightA/rightA.det()**Q(1,3)
leftG=eta*SL.inv()**2
rightG=eta*SR.inv()**2
D=project(SL)
hubH=2*I-SL/SL.det()-SR/SR.det()
l,r=recover(D,hubH)
assert l==SL and r==SR and leftG*l**2==eta and leftG*l**2*r.inv()**2==rightG
assert not SL*SR==SR*SL and leftG.T==leftG and rightG.T==rightG
assert not recover(D,hubH+I/100)[1]==SR
print('mixed matrices recovered, noncommuting and altered hub controls pass')
# Leading variations with anisotropic spatial mode on a diagonal background.
beta,alpha,P,d0,da=symbols("beta alpha P d da")
ds=diag(da,-beta*P,-beta*P,-beta*(P+d0))
S=diag(alpha,beta,beta,beta)
response=project(S+ds)-project(S)
assert simplify(response[3,3]-response[1,1]+beta*d0)==0
print("link anisotropy",-beta*d0)
m.dps=70
p=m.mpf('.0086543123993')
r=1-2*p
y0=m.mpf('1.003')
x0=p/r*(y0**3-1)
E0=p*(x0+y0**2*(x0+3*y0*(y0-1)))

def forward(B,f):
    e=E0/B**4
    def eq(y,v):
        x=p/r*(y**3+v**3-2)
        return y*y*(x+3*y*(y-1))-(1-f)*e/p, v*v*(x+3*v*(v-1))-f*e/p
    y,v=m.findroot(eq,(1,1))
    x=p/r*(y**3+v**3-2)
    return m.sqrt(x/3)/y, (1-f)*e/y**4, B*y, y, v

def inverse(H,rho):
    y=1/(1+H**2-rho/(3*p))
    x=3*(H*y)**2
    cube=2+r*x/p-y**3
    assert y>0 and cube>0
    v=m.root(cube,3)
    eL=rho*y**4
    eR=p*v*v*(x+3*v*(v-1))
    return eR/eL,y,v

def row(label,*values):
    print(label,*[m.nstr(0 if abs(t)<m.mpf('1e-40') else t,10) for t in values])
for f in (1-p*x0/E0,m.mpf(27)/32):
    H0,rho0,a0,_,_=forward(m.one,f)
    def ratio_derivative(step):
        def gradient(k):
            plus,minus=forward(m.exp(step),f),forward(m.exp(-step),f)
            return m.log(plus[k]/minus[k])
        return 4+2*gradient(0)/gradient(2)
    C=ratio_derivative(m.mpf('1e-19'))
    assert abs(C-ratio_derivative(m.mpf('1e-15')))<m.mpf('1e-25')
    R=3*H0**2
    wx=((1-C)*R-rho0)/(3*(R-rho0))
    assert 0<wx<1 and R>rho0
    row('f H_L C_L w_X',f,H0,C,wx)
    for g in (m.one,1/p):
        row('g, effective hidden density and enthalpy in curvature units',
            g,R-g*rho0,(R*(4-C)-4*g*rho0)/3)
    print('B tree ratio, rival ratio, ratio relative change, H relative change, ratio relative change for ppm H bias')
    for B in (m.one,m.mpf('.5'),m.mpf(2)):
        H,rho,a,y,v=forward(B,f)
        right,yl,yr=inverse(H,rho)
        assert max(abs(yl/y-1),abs(yr/v-1),abs(right*(1-f)/f-1))<m.mpf('1e-20')
        HGR=m.sqrt((rho+(R-rho0)*(a/a0)**(-3*(1+wx)))/3)
        alt=inverse(HGR,rho)[0]
        bias=inverse(H*m.mpf('1.000001'),rho)[0]
        row('test',B,right,alt,alt/right-1,HGR/H-1,bias/right-1)
        if B==1: assert abs(alt/right-1)<m.mpf('1e-20')
# Exploratory separate dark barotrope. All time steps below are in ln B.
for f,edge in [(1-p*x0/E0,m.mpf('803.222')),(m.mpf(27)/32,m.mpf('42.17764'))]:
    def hidden(B,h):
        H,rho,a,*_=forward(B,f)
        Hp,_,ap,*_=forward(B*m.exp(h),f)
        Hm,_,am,*_=forward(B*m.exp(-h),f)
        C=4+2*m.log(Hp/Hm)/m.log(ap/am)
        return 3*H**2-rho, (1-C)*H**2-rho/3
    def closure(B,h):
        R,P=hidden(B,h)
        Rp,Pp=hidden(B*m.exp(h),h)
        Rm,Pm=hidden(B*m.exp(-h),h)
        return R,R+P,P/R,(Pp-Pm)/(Rp-Rm)
    print('flexible dark barotrope at g=1, f, E/p, rho_X, rho_X+P_X, w_X, c_a^2')
    for B in (m.one,m.mpf('.5'),m.mpf(2),m.root(E0/(p*edge),4)):
        X=closure(B,m.mpf('1e-14'))
        Y=closure(B,m.mpf('1e-10'))
        assert max(abs(a-b) for a,b in zip(X,Y))<m.mpf('1e-14')
        row('dark',f,E0/B**4/p,*X)
expect("subluminal mixture upper",unsat,0<u,u<1,a<=1,(1-u)*a+u/3>1)
expect("nonnegative mixture lower",unsat,0<u,u<1,a>=0,(1-u)*a+u/3<0)
print("screen f, E/p, total c_a^2, hidden c_a^2 at g=1, visible enthalpy fraction at g=1")
for f,ep,ee in [(1-p*x0/E0,'10.36560','803.222'),(m.mpf(27)/32,'2.17588','42.17764')]:
    for e in (ep,ee):
        B=m.root(E0/(p*m.mpf(e)),4)
        A=closure(B,m.mpf('1e-12'))
        lambda0=forward(B,f)[1]*4/3
        weight=lambda0/(lambda0+A[1])
        def total(h):
            def data(B):
                R,P=hidden(B,h)
                rho=forward(B,f)[1]
                return R+rho,P+rho/3
            Rp,Pp=data(B*m.exp(h))
            Rm,Pm=data(B*m.exp(-h))
            return (Pp-Pm)/(Rp-Rm)
        sound=total(m.mpf('1e-14'))
        assert abs(sound-total(m.mpf('1e-10')))<m.mpf('1e-14')
        assert abs(sound-weight/3-(1-weight)*A[3])<m.mpf('1e-17')
        row('screen',f,m.mpf(e),sound,A[3],weight)
