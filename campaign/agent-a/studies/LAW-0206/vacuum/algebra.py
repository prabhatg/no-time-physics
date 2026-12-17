from sympy import Matrix,diag,cancel,symbols,eye,zeros,Rational as R,trace,diff,expand
import z3 as z

def polarization():
    y=symbols("y")
    metric=diag(1,-1,-1,-1)
    m2=1-y*y
    r=m2/4
    p=Matrix([1,0,0,y])
    q=Matrix([1,0,0,-y])
    def pol(sign):
        return [Matrix([0,1,0,0]),Matrix([0,0,1,0]),Matrix([y,0,0,sign])]
    def ip(a,b):
        return (a.T*metric*b)[0]
    def norm(M):
        N=M[1:,1:]
        return trace(N*N)-trace(N)**2/3
    scalar=norm(p*q.T+q*p.T)
    assert expand(scalar-8*y**4/3)==0
    summed=0
    for a in pol(1):
        for b in pol(-1):
            assert ip(a,p)==ip(b,q)==0
            u=p*a.T-a*p.T
            v=q*b.T-b*q.T
            cross=u*metric*v.T
            base=cross+m2*a*b.T
            M=base+base.T-metric*(trace(cross*metric)/2+m2*ip(a,b))
            assert ((p+q).T*metric*M).applyfunc(expand)==zeros(1,4)
            summed+=norm(M)/(ip(a,a)*ip(b,b))
    assert cancel(summed/scalar-(13+56*r+48*r*r)/y**4)==0
    real=y**5/60
    vector=cancel(real*summed/scalar)
    spin=y**3*(5-2*y*y)/30
    current=2*y*(3-y*y)/3
    assert expand(4*(vector+real+spin)-current)==0
    assert vector.subs(y,1)==R(13,60)
    # determinant 1/2[one-form - scalar] in R/6 units
    assert (4-6-1)*R(1,2)==-R(3,2)
    print('9 physical polarization pairs conserved, TT scalar',scalar)
    print('vector',vector,'real scalar',real,'Dirac',expand(spin))
    print('complete TT = J_D/4, high energy',current.subs(y,1)/4)
    Q,s,t,u,v=symbols("Q s t u v")
    F=Q*Q/(s*(s+Q))
    assert cancel(diff(F,Q,2)-2*s/(s+Q)**3)==0
    tangent=F.subs(Q,t)-F.subs(Q,u)-(t-u)*diff(F,Q).subs(Q,u)
    assert cancel(tangent-s*(t-u)**2/((s+t)*(s+u)**2))==0
    w=Matrix([1,R(1,4)])
    A=diag(Q+u,Q+1)
    tree=1/(Q+u)+R(1,16)/(Q+1)
    assert cancel((w.T*A.inv()*w)[0]-tree)==0
    assert cancel((w.T*(A-v*w*w.T).inv()*w)[0]-tree/(1-v*tree))==0
    assert w.dot(Matrix([1,-4]))==0
    print('rank one propagator and tangent remainder checked')

def no(label,*preds):
    s=z.Solver()
    s.add(*preds)
    assert s.check()==z.unsat,label
    print(label,'unsat')
def smt():
    s,d,n=z.Ints("s d n")
    no('other massive completion',3+s-4*d==0,-3+s+2*d==0,z.Or(s!=1,d!=1))
    no('two vectors rescued by neutral scalars alone',s>=0,n>0,3*n+s==0)
    y,r,a,b,p,q,t,u,x,h=z.Reals('y r a b p q t u x h')
    no('nonpositive Proca cut',y>0,y<=1,r>=0,y*(13+56*r+48*r*r)<=0)
    no('rank one induces both canonical eigenmodes',a==1,a/16==1)
    no('charge budget exhausts bright direction',a>=0,100000*a<=6603,17*a>=16)
    no('positive cut tangent nonpositive',x>0,t+x>0,u+x>0,t!=u,
       z.Or(x*(t-u)*(t-u)<=0,(x+t)*(x+u)*(x+u)<=0))
    # t,u inverse functions differ by affine term, equality on both endpoints
    # and equality of the slope p at u forces zero tangent remainder.
    no('affine contact restores two poles plus one residue',a+b*t==q,a+b*u==h,
       b==p,q-h-(t-u)*p>0)
    no('positive tree line loses positivity',x>0,t>0,16*(x+1)+(x+t)<=0)
if __name__=='__main__':
    polarization()
    smt()
