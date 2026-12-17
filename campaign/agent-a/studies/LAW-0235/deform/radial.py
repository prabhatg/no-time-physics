from flint import arb as A,ctx
from fractions import Fraction as F
from z3 import Reals,SolverFor,Or,sat,unsat
import sympy as S
ctx.prec=128
p=A('.0086543123993')
c=p/(1-2*p)
def algebra():
    a,h,b,t,q,Q,r0,y,k=S.symbols('a h b t q Q r y k')
    # k=-kappa. Div(r) V at fixed background with h=t*y, a'=t*q-a*Q, b'=(t-b)/r, y=Y/X.
    def V(a,b,c):return a+b+c-3+k*(a-1)*(b-1)*(c-1)
    J=1+k*(b-1)**2
    W=1+k*(a-1)*(b-1)
    P=V(a,b,b)
    rot=S.diff(P,a)*(t*q-a*Q)+S.diff(P,b)*(t-b)/r0+Q*(P-V(h,b,b))+2*(P-V(a,h,b))/r0
    assert S.factor(rot.subs(h,t*y)-t*(J*(q-y*Q)+2*W*(1-y)/r0))==0
    # exact time-density pieces when Y/X=1
    def div(z):return 3*z+(t-b)*S.diff(z,b)
    assert S.expand(div(b-1+k*(b-1)**3/3)-V(t,b,b))==0
    assert S.factor(div((1-b**3-k*(b-1)**3)/3)/(b*b*t)-(1/(t*b*b)-1-k*(1-1/t)*(1-1/b)**2))==0
    print('symbolic radial identity, two primitives passed')
    # weak leading long-radius transfer
    d,e,C,T=S.symbols('d e C T')
    L=S.solve([T-3*d-3*C*(d+e),-3*e-3*C*(d+e)],(d,e))
    assert S.factor((T-L[d])/(T+L[d])-(2+5*C)/(4+7*C))==0
    # ratio c=p/(1-2p) gives (2+p)/(4-p)
    print('dilute d/T',S.factor(L[d]/T),'e/T',S.factor(L[e]/T))
    B,A,x,K,T,w,g=Reals('B A x K T w g')
    def test(name,*conditions,want=unsat):
        s=SolverFor("QF_NRA")
        s.add(*conditions)
        out=s.check()
        print(name,out)
        assert out==want
    test('seed dense balance',K==0,1+K*(B-1)**2==2)
    test('decrease without k>1',B>0,B<=1,K<=1,1+K*(B-1)**2==2)
    test('k=4 dense roots',K==4,1+K*(B-1)**2==2,B!=.5,B!=1.5)
    test('upper branch root',B>1,K==4,1+K*(B-1)**2==2,want=sat)
    test('slip bound',T>0,x>=0,2*x<=1,3*A==-3*x-4*x**3,g*(T+A+2*x)==T+A,Or(g>1,(1-g)*T>1))
    test('radial coordinates',B>0,x>=0,w>0,A<=0,(B+x)*w-B*A<=0)
    test('positive J',K>=0,1+K*(B-1)**2<=0)
def calc(u,v,k):
    def L(u):return (1-u**3+k*(1-u)**3)/(3*u**3)
    def dL(u):return -(1+k*(1-u)**2)/u**4
    hub=c*(L(u)+L(v))
    slip=c*(u**(-2)+v**(-2)-2)
    def residual(y,z):
        d=y-1
        J=1+k*d*d
        A=d+k*d**3/3
        F=J*(y*(hub-slip)-A+2*d)+2*(A-y*y*hub)
        # fixed other radial coordinate
        def partial(x):return c*(J*y*(dL(x)+2/x**3)-2*y*y*dL(x))
        Fy=partial(y)+2*k*d*(y*(hub-slip)-A+2*d)+J*(hub-slip-J+2)+2*J-4*y*hub
        return F,Fy,partial(z)
    f,fu,fv=residual(u,v)
    g,gv,gu=residual(v,u)
    return f,fu,fv,g,gv,gu
def root(u,k):
    v=A(1)
    for _ in range(9):
        *_,g,gv,gu=calc(u,v,k)
        v=(v-g/gv).mid()
    return v
def proof(k,count):
    # v lies in [.99,1.05]. Strict v monotonicity of g, and opposite signs at endpoints.
    l=A('0.99');r=A('1.05')
    V=l.union(r)
    for i in range(count):
        u=A(1)/2+A(2*i+1,1)/(4*count)
        f,fu,fv,g,gv,gu=calc(u,V,k)
        assert calc(u,l,k)[3]<0 and calc(u,r,k)[3]>0
        assert gv>0 and gu>0
        slope=fu-fv*gu/gv
        assert slope>0,(i,slope)
    print('cover k and closed boxes',k,count)
def witnesses(k):
    for raw in ['.999999','.9','.75','.55','.501','.500001','.500000001','.5']:
        u=A(raw);v=root(u,k)
        v=v+A(0,A('1e-27'))
        lo,hi=v.lower(),v.upper()
        assert calc(u,lo,k)[3]<0 and calc(u,hi,k)[3]>0
        N=-calc(u,v,k)[0]
        d=1-u
        g=1-k*d*d
        a=-d-k*d**3/3
        z=N/g if g>0 else None
        val=[v,N] if z is None else [v,N,z,(z+a)/(z+a+2*d),1-(z+a)/(z+a+2*d)]
        print(raw,*[f'{float(x):.11g}' for x in val])
if __name__=='__main__':
    algebra()
    print('u v numerator [T gamma_loc deficit]')
    for k in [0,4]:
        proof(k,128)
        witnesses(k)
