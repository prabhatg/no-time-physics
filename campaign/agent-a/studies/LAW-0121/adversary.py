"""Exact checks on the hypotheses used in the analytic arguments."""
import z3 as z
from pathlib import Path
from fractions import Fraction
from collision import *
Q=z.Q
queries=[];answers=[]
def test(name,*terms,sat=False,logic='QF_NRA'):
    s=z.SolverFor(logic);s.set(timeout=10000)
    s.add(*terms)
    queries.append('; '+name+'\n(reset)\n(set-logic '+logic+')\n'+s.sexpr()+'\n(check-sat)\n')
    result=s.check()
    print(name,result,flush=True);answers.append(str(result))
    if result==z.sat:
        model=s.model()
        print('witness',sorted((str(k),str(model[k])) for k in model))
        assert all(z.is_true(model.eval(t,model_completion=True)) for t in terms)
    assert str(result)==('sat' if sat else 'unsat')
    if sat:return model
def val(m,x):return float(Fraction(str(m.eval(x))))
def run():
    p,r,t,u,v,h,c,k,a,b,f,g,x,y,w,M,q,E,D,H,X,Y,R=z.Reals('p r t u v h c k a b f g x y w M q E D H X Y R')
    n,l,d,s=z.Ints('n l d s')
    def linear(name,*args,sat=False):return test(name,*args,sat=sat,logic='QF_LIA')
    linear('net_displacement',n-d==l,n+d+s==4,l==4,n>=0,d>=0,s>=0,z.Or(s>0,d>0))
    linear('reverse_extra',n-d==l,n+d!=l+2*d)
    linear('idle_length',n-d==l,l==4,n+d+s==5,n>=0,d>=0,s>=0,s!=1)
    linear('recross_before_success',l==4,n-d==l,n+d+s==6,d==1,n>=0,s>=0,sat=True)
    # Replay the word up up down up up up.
    assert list(np.cumsum([1,1,-1,1,1,1]))==[1,2,1,2,3,4]
    thermal=[p+2*r==1,p>0,r>=0,p>=r,0<t,t<=1,u==p*t,v==r*t,h==1-u-v]
    test('nonnegative_stay',*thermal,h<0)
    test('thermal_ratio',*thermal,r==R*p,v!=R*u)
    test('unbiased_step',*thermal,p==r,u!=v)
    test('absorption_gradient',u+v+h==1,x==u*y+v*w+h*x,u*(y-x)!=v*(x-w))
    test('hit_L4',R>=0,a==1,b==1+R,x==(1+R)*b-R*a,y==(1+R)*x-R*b,y!=1+R+R*R+R*R*R)
    test('tilted_deficit',c>=0,c<=1,t==1-c*c,2-t-2*c!=(1-c)*(1-c))
    test('primary_monotonic',0<=a,a<b,b<1,(1-a)*(1+b)<=(1-b)*(1+a))
    test('conjugate_monotonic',0<=a,a<b,b<1,(1+b)*(1-a)<=(1+a)*(1-b))
    test('phase_split',c>0,k>0,k<1,r>0,r*(1-k)*(1+c)*(1+c)<=r*(1-k)*(1-c)*(1-c))
    # k here is |chi|^2. c is the stay amplitude. x=cos(phi).
    test('hold_positive_bound',*thermal,0<=c,c<=1,t==1-c*c,0<=k,k<=1,-1<=x,x<=1,
        g==h-r*(1-k)*(1+c*c-2*c*x),z.Or(g>h,g< -h))
    test('hold_reconstruction',2*f==r*k*a,g==h-r*(1-k)*a,k*(h-g)!=2*(1-k)*f)
    test('hold_unique',k>0,k*(h-x)==2*(1-k)*f,k*(h-y)==2*(1-k)*f,x!=y)
    test('real_mirror',a*a+b*b==1,x==a*a-b*b,y==2*a*b,x*x+y*y!=1)
    test('invert_momentum',q>0,M==4*q*q*f,k*(h-g)==2*(1-k)*f,2*q*q*k*(h-g)!=(1-k)*M)
    test('energy_split',w==6,M==4,q>0,E+q==w,E*E-q*q==M*M,3*q!=5)
    test('two_body_general',w>0,q>0,E+q==w,E*E-q*q==M*M,2*w*q!=w*w-M*M)
    test('receiver_invariant',M>0,q>0,(M+q)*(M+q)-q*q!=M*M+2*M*q)
    test('rest_charge',E==M-w,M+q!=E+q+w)
    test('memory_denominators',0<q,q<E,E<M+q,-1<x,x<1,
        z.Or(q*q<=x*x*q*q,E*E<=q*q,(M+q)*(M+q)<=E*E))
    test('tidal_conservation',z.Or(t*x*x*a-x*x*t*a!=0,-t*x*t*a+x*t*t*a!=0))
    test('tidal_response',x==0,t==1,a==1,x*x*a==0,x*t*a==0,t*t*a!=0,sat=True)
    assert np.array_equal(np.array([1,0])@np.diag([0,-1]),[0,0])
    # Exact main instance. Check two distinct holds without modifying the diagonals.
    fixed=[p==Q(3,5),r==Q(1,5),t==Q(9,25),c==Q(4,5),k==Q(9,25),h==1-(p+r)*t]
    m=test('phase_rival',*fixed,X==h-r*(1-k)*(1-c)*(1-c),Y==h-r*(1-k)*(1+c)*(1+c),
        X>Y,sat=True)
    for angle,key in [(0.,X),(pi,Y)]:
        check(gram(blocks(4,.36,.6,angle,1,1),gibbs(1/3))[0,1],val(m,key))
    m=test('conjugate_rival',*fixed,2*f==r*k*(1+c*c),X==h-r*(1-k)*(1+c*c),
        Y==X-2*r*k,D==2*r*c*(1-k),Y<X,D>0,sat=True)
    pair=blocks(4,.36,.6,(pi/2,-pi/2),1,1)
    check(gram(pair,gibbs(1/3))[0,1],val(m,Y)+1j*val(m,D))
    check(.4*abs(pair[0][1,2])**2,val(m,f))
    m=test('direction_mirror',a==Q(4,5),b==Q(3,5),a*a+b*b==1,
        X==a,Y==-a,X*X==Y*Y,X!=Y,sat=True)
    for sign,key in [(1,X),(-1,Y)]:
        check(sign*np.dot(bright(.6,0)**2,[1.,-1.]),val(m,key))
    m=test('same_reverse_different_phase',*fixed,a==Q(3,5),b==Q(4,5),X==r*t*a,Y==r*t*b,
           Y!=0,sat=True)
    tau=gibbs(1/3).astype(complex);tau[1,2]=.2j;tau[2,1]=-.2j
    check(gram(blocks(4,.36,.6,0,1,0),tau)[0,1],val(m,X)+1j*val(m,Y))
    test('singular_orthogonal',*fixed[:4],k==0,f==0,h==1-(p+r)*t,X==h-r*(1-c)*(1-c),
        Y==h-r*(1+c)*(1+c),X!=Y,sat=True)
    assert all(abs(blocks(4,.36,0,angle,1,1)[0][1,2])<1e-12 for angle in [0.,pi])
    # Pole determinant is increasing for tridiagonal positive-definite three-state case.
    test('determinant_gap',x>0,y>x,w>=0,x*x>=4*w,y*y*y-2*w*y<=x*x*x-2*w*x)
    test('excursion_energy',p+r+t==1,p>=0,r>=0,t>=0,M==24*p+w,w>=0,M<24*p)
    Path('queries.smt2').write_text(''.join(queries))
    Path('expected.log').write_text(''.join(s+'\n' for s in answers))
if __name__=='__main__':run()
