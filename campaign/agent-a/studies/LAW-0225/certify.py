import z3 as z
import sympy as s
import numpy as np
from fractions import Fraction as Q
def solve(name,cond,ans=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*cond)
    r=q.check()
    print(name,r)
    assert r==ans
    if r==z.sat:print(q.model())
x,y,t,b,E,L,V,U,P,F,K,H,D,M,Z,c,w=z.Reals('x y t b E L V U P F K H D M Z c w')
solve('half coupling requires one visible energy',[E>0,b>=0,b<E,2*E<=E+b])
solve('identical audited energy, different routing',[E==1,b==1,L==2*E,H==0,D==b,E+H==Q(1,2)*(E+D)],z.sat)
solve('hidden total energy from independent exterior flux',[E>0,K*E==E,K!=1])
solve('normalized t signal instrument',[V>0,P==K*(V+H),H==0,D*V==P,D!=K])
solve('switch drift and compliance',[V>0,P==K*(V+b*V+H),D*V==P,D*V!=K*(1+b)*V+K*H])
solve('independent initial, exclusion fails',[x==1,H==0,V==x,P==Q(1,2)*(V+H+x),P==V],z.sat)
solve('classical product witness',[x*x+y*y<=1,V*V+U*U<=1,x*V+y*U>1])
solve('reciprocal visibility limit',[U==1,V==1,x*x+y*y==1,x>0,b>=0,b<1,V*V*x*x<=b*b*(1-U*U*y*y)])
solve('Z basis selective loss',[x==Q(3,5),y==Q(2,3),t==Q(4,5),b>=0,b<=1,L>=0,L<=1,x*b==y*t,(1-x)*L==(1-y)*t],z.sat)
solve('twirl cancels input bias',[U==V/2+H/2,P==H/2+V/2,U!=P])
solve('angle alias quadrature',[x*x+y*y==1,c*c+w*w==1,x>0,c>0,y>=0,w>=0,x*w==c*y,x!=c])
solve('ratio for any cut',[x>0,y>0,K>=0,D==x+y-K*x*y,D>0,
 (F-1)*D*(x+y)**2==2*K*x*x*y*y,M*(x+y)*D==4*x*y,
 (M-2*(F-1))*(x+y)**2!=4*x*y])
solve('prior cancels',[K>0,F>0,M>0,D>0,P==K*M,V==F*M,P*F!=V*K])
solve('no calibrated visible energy',[E==1,b==1,L==Q(1,2),L*(E+b)==E],z.sat)
for j in (1,2,3,5):
    h,H=Q(1),Q(j)
    D=h+H-Q(2,5)*h*H
    f=1+2*Q(2,5)*h*h*H*H/(D*(h+H)**2)
    r=h/(h+H)
    q=4*h*H/((h+H)*D)
    assert q==4*r*(1-r)+2*(f-1)
    print('asymmetric diameter squared',j,q)
# Rank-k orthogonal matter frames. In two extra components use the indicated spinors.
def link(a,b):
    u,_,vh=np.linalg.svd(a.conj().T@b)
    p=u@vh
    return p*np.exp(-1j*np.angle(np.linalg.det(p))/len(p))
def observe(frames):
    n=frames[0].shape[1]
    A=np.zeros((4*n,4*n),complex)
    H=np.eye(n)
    for j in range(4):
        a=frames[j]; b=frames[(j+1)%4]
        u=link(a,b)
        assert abs(np.linalg.det(u)-1)<1e-13
        H=H@u
        row=slice(n*j,n*(j+1)); col=slice(n*((j+1)%4),n*((j+1)%4+1))
        A[row,col]=u
        A[col,row]=u.conj().T
    l4=np.trace(np.linalg.matrix_power(A,4)).real/4
    assert abs(l4-6*n-2*np.trace(H).real)<1e-12
    return np.trace(H),l4
for n in [2,3,4]:
    frames=[]
    for a,b in [(1,0),(1,1),(1,1j),(1,-1)]:
        f=np.eye(n+1,n,dtype=complex)
        f[-2:,-1]=np.array([a,b])/np.linalg.norm([a,b])
        frames.append(f)
    tr,k4=observe(frames)
    ang=np.pi/2
    assert abs(tr-((n-1)*np.exp(-1j*ang/n)+np.exp(1j*ang*(1-1/n))))<1e-12
    assert abs(observe([frames[0]]*4)[0]-n)<1e-12
    # endpoint frame changes of determinant one
    q=[]
    for j in range(4):
        h=np.eye(n,dtype=complex)
        h[:2,:2]=[[np.cos(j),np.sin(j)],[-np.sin(j),np.cos(j)]]
        q.append(frames[j]@h)
    assert abs(observe(q)[0]-tr)<1e-12
    print('rank, trace real and imaginary, fourth coefficient, relative action change/t^4',n,*('%.10g'%v for v in [tr.real,tr.imag,k4,2*(n-tr.real)]))
