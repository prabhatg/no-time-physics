from z3 import *
from fractions import Fraction as F
from transfer import *
import numpy as np
import sympy as S
print('Z3',get_version_string())
def test(label,ans,*eq):
    so=SolverFor("QF_NRA")
    so.set(timeout=20000)
    so.add(*eq)
    result=so.check()
    print(label,result)
    assert result==ans
    if ans==sat:
        m=so.model()
        assert all(is_true(m.eval(e,model_completion=True)) for e in eq)
        print(' '.join(str(x)+'='+str(m[x]) for x in sorted(m,key=str)))
P,H,J=map(F,['.443923313481635','.0296930900839314','13.2910390806844'])
U=F(14425669875899,49675528125)
V=F(201251885508884,49675528125)
Q=lambda x:RealVal(str(x))
z,p,w,a,b,c,d,x,y,r,l,h=Reals('z p w a b c d x y r l h')
test('dual violation',unsat,z>=0,3*z*(Q(U)*(16*z+1)-Q(V)*(z+1))>(1+z)*(4*z+1)*(16*z+1))
for e in map(F,['0','.0001','.001','.01']):
    L=J*(U*P*(1-e)-V*H*(1+e))
    print('error, lower weight, upper share',float(e),float(L),float(1/(1+L)))
    if e==0:test('too large site',unsat,p>=Q(F('.008655')),w>=Q(L),p*(w+1)==1)
test('unfixed insertion scale',sat,p==Q(F('.1')),w==9,p*(w+1)==1,a>0,a*w==Q(J*(U*P-V*H)))
test('cancellation product',unsat,(a*r*x*y)*(b*d)*z!=(b*r*y*z)*(a*d)*x)
test('magnitude loses sign',sat,x==1,y*y==x*x,y!=x)
test('independent row drift',sat,x==1,y==2,a==1,a*x==b*y,b>0)
test('two independent directions',unsat,a>0,b>0,x*d!=y*c,(a*x*x+b*c*c)*(a*y*y+b*d*d)==(a*x*y+b*c*d)**2)
test('indefinite cancellation',sat,a==1,b==-1,c==1,d==0,x==1,y==0,a*x*x+b*c*c==0)
test('radiation ceiling',unsat,x>0,y>=x,x*x>y*y+a*a)
test('unknown additive baseline',sat,x==1,y==2,a+x==y)
# Check labels and shortest path prediction independently through powers.
for n in [3,4,6,9]:
    diag=S.diag(*range(1,n+1))
    for ring in [False,True]:
        L=S.zeros(n)
        for i in range(n-1+int(ring)):
            j=(i+1)%n
            e=S.eye(n)[:,i]-S.eye(n)[:,j]
            L+=(i+1)*e*e.T
        A=-diag.inv()*L-S.eye(n)*S.Rational(11,3)
        col=S.eye(n)[:,0]
        hits={}
        for i in range(n):
            for j,x in enumerate(col):
                if x and j not in hits:
                    assert x>0 and i==(min(j,n-j) if ring else j)
                    hits[j]=2*i+1
            col=A*col
        assert len(hits)==n
        print(n,ring,[hits[j] for j in range(n)])
print('clamped middle drive, complex gains, sensitivity')
for j in [1,-1,0]:
    w=2.5
    v=vec(1,w,j)
    base=k(1,w,int(j!=0))
    gam=.001
    rad=.4*w**5
    eta=1e-13
    B=1-1j*(gam*w+rad*eta)
    gains=[.3+.5j,1-3j]
    chi=.005+.009j
    q=[(g*(base+chi*v[1]*v[i])/(g*base)-1) for i,g in zip([0,2],gains)]
    assert abs(q[1]/q[0]-v[2]/v[0])<1e-12
    for gammaB in [gam,0]:
        # detuning one or exact radiative resonance
        den=abs(B) if gammaB else eta*rad
        frac=eta*abs(v[0]*v[1]/base)/den
        print(j,gammaB,'ratio %.8g %.8g raw fraction %.6g'%( (q[1]/q[0]).real,(q[1]/q[0]).imag,frac))
        for G in [1e-12,1e-30]:
            M=1e-9/G
            F0=M*.001*eta*abs(base)*frac
            # precision on two complex differences, ideal noise, neglect denominator noise here
            T=4*M*(gam+.4*eta*w**4)*w*(3.1*2**.5/(.0003*F0))**2
            print('G F0 T build-up',*(f'{x:.6g}' for x in [G,F0,T,2/(gammaB+.4*eta*w**4)]))
