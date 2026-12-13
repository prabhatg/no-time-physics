"""Exact real polynomial obligations. Each UNSAT result excludes the stated failure."""
import z3 as z
from pathlib import Path
Q=z.Q
a,b,c,d,x,y,u,w,A,B,X,R,t,j,p,q,m,n,l,e,f,r,h=z.Reals('a b c d x y u w A B X R t j p q m n l e f r h')
queries=[]
def sq(x):return x*x
def check(name,*constraints,sat=False):
    solver=z.SolverFor('QF_NRA')
    solver.set(timeout=10000)
    solver.add(*constraints)
    ans=solver.check()
    print(name,ans,flush=True)
    queries.append('; '+name+'\n(reset)\n(set-logic QF_NRA)\n'+solver.sexpr()+'\n(check-sat)\n')
    if ans==z.sat:
        model=solver.model()
        print('witness',sorted((str(v),str(model[v])) for v in model))
        assert all(z.is_true(model.eval(k,model_completion=True)) for k in constraints)
    assert ans==(z.sat if sat else z.unsat)
def run():
    check('two_axes',a*d!=b*c,a*x+b*y==a*u+b*w,c*x+d*y==c*u+d*w,z.Or(x!=u,y!=w))
    check('singular_kernel',a*d==b*c,z.Or(a*b-b*a!=0,c*b-d*a!=0))
    check('orthogonal_fourth_harmonic_null',a==1,b==0,c==-1,d==0,x==u,x==0,y==Q(1,2),w==-y,
          a*x+b*y==a*u+b*w,c*x+d*y==c*u+d*w,y!=w,sat=True)
    check('shell_even', sq(a+x)+sq(a-x)!=2*(a*a+x*x))
    check('paired_direction',A==Q(145,400),d==Q(-144,400),A+d>0,(A+d)-(A-d)!=Q(-144,145)*2*A)
    check('two_center_fit',4*a+9*b==4*u+9*w,4*a+5*b==4*u+5*w,a!=u)
    check('linked_sign',R>0,R*R*r==-X*x,x!=0,R*R*h==X*x,X!=0,r==h)
    check('third_moment',R>0,c*R==-2*X*x,R*R*r==-X*x,(A-R*c)-(A+R*c)!=-4*R*R*r)
    check('conditional_transfer',A>0,x!=0,B*A==-2*X*t,l==4*X*x,2*A*x*B!=-t*l)
    check('matched_sign_rival',a==Q(2,5),b==Q(3,10),R==Q(3,2),x==sq(a-R*b),y==sq(a+R*b),
          x+y==Q(29,40),x-y==Q(-18,25),x>0,y>0,sat=True)
    # U and V are complex intensity coefficients. Nullspace of four center readings.
    check('four_centers',x+u==0,4*x+u-y+4*w==0,4*x+u+y-4*w==0,4*x+3*u-3*y+4*w==0,
          z.Or(x!=0,y!=0,u!=0,w!=0))
    # Components of beta,gamma relative to the real alpha, scaled by 20.
    check('three_site_impostor',a+c==0,b+d==-9,a+d==3,b-c==6,a==9,b==-3,c==-9,d==-6,sat=True)
    # Optical theorem for G=x+iy, S=I-iGgg*/D, N=g*g.
    check('flux',d>0,n>0,2*d*y==-n*(x*x+y*y),2*d*y+n*(x*x+y*y)!=0)
    check('inversion',d>0,x*d==a,y*d==-b,d==a*a+b*b,2*b==n,
          2*y+n*(x*x+y*y)!=0)
    check('spectral_loss',a+b+c==1,72*a+63*b+18*a+27*b+90*c+10!=100)
    check('pulse_difference',sq(1+x)+sq(y)-(sq(1-x)+sq(y))!=4*x)
    check('finite_prior_bound',a+b>0,b>=0,a>=19*b,20*b>a+b)
    check('pulse_unpolarized',(a+b)*Q(1,2)!=(b+a)*Q(1,2))
    check('two_body',m>0,e>0,q>0,e+q==m,e*e-q*q==r*r,2*m*q!=m*m-r*r)
    check('absorption',m>0,q>0,sq(m+q)-sq(q)!=m*m+2*m*q)
    check('detector_more_massive',3*q==5,3*e==13,m==3,z.Or(q>=e,e>=m+q))
    check('retarded_sign',q>0,e>q,f>e,p>0,p<1,x==e*e-p*p*q*q,y==f*f-p*p*q*q,z.Or(x<=0,y<=x))
    check('transverse',p==0,q>0,e>q,(1-p*p)*q*q*(e+p*q)!=(1-p*p)*q*q*(e-p*q))
    # Symbolic derivatives t and j in a compact longitudinal quadrupole.
    check('conserved_energy',t*j*j*a+j*(-j*t*a)!=0)
    check('conserved_momentum',t*(-j*t*a)+j*t*t*a!=0)
    check('tidal_ambiguity',t==1,j==0,a==1,l==1,t*j*j*a+j*(-j*t*a)==0,t*(-j*t*a)+j*t*t*a==0,
          l*t*t*a!=0,sat=True)
    Path('queries.smt2').write_text(''.join(queries))
if __name__=='__main__':run()
