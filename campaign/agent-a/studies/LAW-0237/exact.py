"""Exact moving central family. y_i and n_i here are inverse b_i and a_i."""
import sympy as s
from math import comb
R=s.Rational
p=R('0.0086543123993')
c=p/(1-2*p)
A,B=1,-1
b=R(99,100)
y=1/b
u,v,z=s.symbols('u v z')
a,h=s.symbols('a h')
d=b-1
J=1+2*d-d*d
X=1-d
def U(x):return 3*x+3*x**2-x**3
def V(t,x):return U(x)+(t-x)*(1+2*x-x**2)
def Uc(x):return 3*x-2*x**3
def Vc(t,x):return Uc(x)+(t-x)*(1-2*x*x)
x=2*c*Uc(y-1)
rho=b*b*x-U(d)
def Dh(a,h):
    return (x-3*c*(Vc(1/a-1,y-1)+Vc(1/h-1,y-1)))/2
a0=s.solve(z*b*Dh(z,z)-(b*b*x+rho-3*V(z-1,d))/2,z)[0]
H=b*Dh(a0,a0)+3*J/2
g=a0*H
k=3*c*J/(2*b)
e=k*g/(g+k)
theta=1+v/10
N=u/(1-u)
star=b-(2-theta)*J/(2*X)
l=N*X/J
al=s.cancel((g+e+l*star)/(H+e/a0+l))
ar=s.cancel(g/(H+e*(1/a0-1/al)))
def build():
    b1,b2=s.symbols('b1 b2')
    n,w=s.symbols('n w')
    x0=c*sum(Uc(1/t-1) for t in [b1,b2])
    D=(x0-3*c*(Vc(1/a-1,1/b1-1)+Vc(1/h-1,1/b2-1)))/2
    def E(t,z,r,P):
        j=1+2*(z-1)-(z-1)**2
        W=j+(t-z)*(2-z)
        xi=r+U(z-1)
        di=(xi+3*P-3*V(t-1,z-1))/2
        return 2*(W*(xi-z*z*x0)-j*(di-t*z*D))
    F=s.Matrix([E(a,b1,rho+n,rho/3+w*n/30),E(h,b2,rho,rho/3)])
    row=s.diag(1/a,1/h)/b**3
    sub={b1:b,b2:b}
    K=row*F.jacobian([a,h]).subs(sub)*s.diag(a*a,h*h)
    G=row*F.jacobian([b1,b2]).subs(sub)*b**2/3
    def ev(f):
        expr=s.cancel(f)
        return s.cancel(expr.subs({n:N,w:v,a:al,h:ar}))
    assert all(ev(f)==0 for f in F.subs(sub))
    for M in [K,G]:assert s.cancel(M[0,1]-M[1,0])==0
    return K.applyfunc(ev),G.applyfunc(ev)
def coeff(poly):
    p=s.Poly(poly,u,v)
    n,m=p.degree_list()
    n+=10; m+=2
    return [sum(c*R(comb(i,r),comb(n,r))*R(comb(j,t),comb(m,t)) for (r,t),c in p.terms() if r<=i and t<=j)
        for i in range(n+1) for j in range(m+1)]
def cert(name,f):
    top,bot=s.fraction(s.cancel(f))
    num,den=coeff(top),coeff(bot)
    if den[0]<0:num,den=[-x for x in num],[-x for x in den]
    print(name,len(num),len(den),float(min(num)/max(den)),float(max(num)/min(den)),flush=True)
    assert min(den)>0 and min(num)>0,name
if __name__=='__main__':
    print('b x rho a0 H g k effective',*(float(t) for t in [b,x,rho,a0,H,g,k,e]))
    assert min(x,rho,H,g,k,e,J,X)>0
    K,G=build()
    print('central identities and symmetry exact')
    for label,t in [('L',al),('R',ar)]:
        cert('a_'+label,t)
        cert('W_'+label,J+(t-b)*X)
    for name,M in [('K',K),('G',G),('K-G',K-G)]:
        cert(name+'11 scaled',(1-u)*M[0,0])
        cert(name+'22',M[1,1])
        cert(name+' det scaled',(1-u)*(M[0,0]*M[1,1]-M[0,1]**2))
    for label,a1 in [('denseL',al),('denseR',ar)]:
        cert(label+' positive',a1)
        # N>=10 corresponds to u=(10+u_new)/11
        r=a1.subs(u,(10+u)/11)
        if label=='denseL':
            cert('a_L upper',R(63,100)-r)
            cert('a_L lower',r-R(1,2))
            cert('visible contains vector L',2*b*J-(r+b)*(J+(r-b)*X))
        else:
            cert('right lapse above b',r-b)
            cert('visible contains vector R',2*r*r*J-b*(r+b)*(J+(r-b)*X))
    for ratio in [0,R(1,2),1]:
        s0={u:1,v:ratio}
        print('limit v aL aR',ratio,float(al.subs(s0)),float(ar.subs(s0)))
