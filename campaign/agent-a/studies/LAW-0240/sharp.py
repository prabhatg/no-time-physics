import math
import numpy as np
import z3 as z
from scipy.linalg import qr
def check(label,*args,out=z.unsat):
    s=z.SolverFor("QF_NRA")
    s.set(timeout=12000)
    s.add(*args)
    a=s.check()
    print(label,a)
    assert a==out
I,E,G,D,v,f,p,d,t,u,w,x,b,a,h,K,c,R,A=z.Reals('I E G D v f p d t u w x b a h K c R A')
check('per outcome', D>=0,p>0,v>=0,f*p==t*t,t*t<=4*D*p*v,f>4*D*v)
check('gap floor', D>0,G>0,I<=4*D*v,E>=G*v,4*D*E<G*I)
check('moment deficit',25*d*d>=9,c>=0,c*c+d*d+16*I/9<=1,9*w*w==9-25*I,w>=0,5*c>4*w)
check('sharp envelope',w>=0,w<=1,5*d>=3,5*c<=4*w,a*a+(4*d-3*c/2)**2<=z.Q(73,4),b*b+(z.Q(12,5)-6*w/5)**2==z.Q(73,4),b>=0,a>b)
check('rotated saturation',u*u+w*w==1,(32+9*u)**2+225*w*w+(24-12*u)**2!=1825)
check('cannot keep ground at finite information',w>=0,w<1,1681+(24-12*w)**2<=1825)
check('full rank needed',p==0,v==0,E==0,I>0,I<=1,out=z.sat)
check('one scale counterexample',K==1,t==1,b==z.Q(1,2),a==1,K*t==b*(t+a),b!=K,out=z.sat)
check('complete flux',K>0,b>0,t>0,K*t==b*t,K!=b)
check('gain defeats flux',K==1,b==z.Q(1,2),t==1,a==2,K*t==b*a,2*t==a,out=z.sat)
check('time only',t>0,d>0,R>0,K>0,t==2,d==1,R*t**4==K*d**4,R!=K,out=z.sat)
check('independent arm',t>0,d>0,R>0,K>0,R*t**4==K*d**4,R==K,d!=t)
check('monitor cannot reach Planck rate',R<=3*10**19,A>=3*10**109,R>=A)
check('thermal balance',G>0,v>0,E>v,G*(v-E)>=0)
check('shift invariance',a+c-(b+c)!=a-b)
# attack the optimal curve on arbitrary local instruments with complex amplitudes
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
J=np.array([[0,-1],[1,0.]])
U=np.eye(2)
k=np.kron
H=-4*k(X,X)-1.5*(k(Z,U)+k(U,Z))
P=np.array([2.,0,0,1.])/math.sqrt(5)
D=k(J,U)@P/2
def opt(I):
    return 4.1-math.sqrt(18.25-(2.4-1.2*math.sqrt(max(0,1-I/.36)))**2)
def score(ops):
    I=E=0.
    for K in ops:
        A=k(K,U)
        T=A@P
        prob=np.vdot(T,T).real
        assert prob>0
        I+=(2*np.vdot(T,A@D).real)**2/prob
        E+=np.vdot(T,(H+5*np.eye(4))@T).real
    return I,E
def optimal_ops(w):
    l=math.sqrt(1-w*w)
    th=math.atan2(1.5*w,3.2+.9*l)
    A,B=math.sqrt((1+w)/2),math.sqrt((1-w)/2)
    for sign in [1,-1]:
        S=((A+B)*U+sign*(A-B)*X)/2
        yield (math.cos(th/2)*U-sign*math.sin(th/2)*J)@S
for w in np.linspace(0,1,101):
    I,E=score(optimal_ops(w))
    assert abs(I-.36*w*w)<1e-13 and abs(E-opt(.36*w*w))<1e-12
    if round(w*100)%20==0:print('w I min bare',*(format(a,'.9g') for a in [w,I,E if w else 0.,.9*(1-math.sqrt(1-w*w))]))
rng=np.random.default_rng(240)
margin=[]
for j in range(4096):
    n=j%7+2
    a=rng.standard_normal((n*2,2))+1j*rng.standard_normal((n*2,2))
    B=qr(a,mode='economic')[0]
    I,E=score(B.reshape((n,2,2)))
    assert I<.36+1e-12 and E>=opt(I)-1e-12
    margin.append(E-opt(I))
print('complex local controls',len(margin),'minimum slack','%.8g'%min(margin))
