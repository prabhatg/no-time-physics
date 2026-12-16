from flint import arb as A, acb as C, ctx
from fractions import Fraction as R
ctx.prec=160
tower=[(A('0.5'),64,0),(A(1),0,64),(A(2),84,0),(A(4),0,11),(A(8),2,0)]
B=8*A(2).log()/3
z0=sum((s+4*d)*(x/16).expint(1)/3 for x,s,d in tower)
def out(tag,*vals):
    scaled=[v*10**13//1 if isinstance(v,R) else (v*10**13).floor().unique_fmpz() for v in vals]
    assert None not in scaled
    print(tag,*scaled,sep=',')
def integral(fn):
    a=C.integral(fn,0,1,abs_tol=1e-23,rel_tol=1e-24)
    assert a.imag.contains(0)
    return a.real

def pol(Q,der=False):
    # Single unit Dirac species, unscaled by e^2/(16 pi^2).
    def f(v,ana):
        w=v*(1-v)
        y=1+Q*w
        if not y.real>0:return C('nan')
        return 8*w*(w/y if der else y.log())
    return integral(f)

def paired(Q,x,s,d,vector=False):
    # positive TT form in beta, optionally add real vector + scalar + Dirac
    def f(y,ana):
        u=1-y*y
        a=4*x+Q*u
        b=4*x+4*Q*u
        if not (a.real>0 and b.real>0):return C('nan')
        shape=(s*y**5+d*y**3*(5-2*y*y))/30
        if vector:
            shape+=y*(13+14*u+3*u*u)/60
        return shape*(8*x*y)/(a*b)
    return 12*Q*Q*integral(f)/B

def pole(label,x,y,w,j):
    # Coefficients at first order in the polarization insertion.
    F=-x*pol(-x)/z0
    dF=(pol(-x)-x*pol(-x,True))/z0
    deltaQ=w*F
    relative=w*dF+2*j*F/(y-x)
    tangent=-y*pol(-y)/z0-F-(x-y)*dF
    assert deltaQ>0 and tangent>0
    out(label,deltaQ,relative,tangent)

def main():
    print('# ticks of 1e-13 after label; x=mu^2; signed moments separately')
    print('# coupling: z0,e2,active induced fraction lower and upper,minimum remaining fraction lower')
    rmin=A('0.06602445542')*17/16
    rmax=A('0.06602445543')*17/16
    assert rmax<A('0.070151')
    out('coupling',z0,16*A.pi()**2/z0,rmin,rmax,1-rmax)
    print('# vac: c,cx,cx2,cx2log,d,dx,dxlog')
    print('# pair: original,TT_added,polarization_added,total')
    print('# pole: deltaQ,deltaResidue/weight,tangent_excess_to_other')
    print('# line: tree,first_relative_current_correction')
    for inv in (2,4):
        x=A(1)/(inv*inv)
        c=A(3)/2
        out(f'vac_mu1_{inv}',2*c,c*(x+1),c*(x*x+1),c*x*x*x.log(),
            -2*c,-c*(x+1),-c*x*x.log())
        for i in (4,2):
            Q=A(1)/(i*i)
            old=sum(paired(Q,y,s,d) for y,s,d in tower)
            extra=sum(paired(Q,y,A(1)/2,1,True) for y in (x,A(1)))
            check=Q/B*sum(pol(4*Q/y)-pol(Q/y) for y in (x,A(1)))
            assert (extra-check).contains(0) and abs(extra-check)<A('1e-18')
            assert extra>0
            out(f'pair_mu1_{inv}_k1_{i}',old,extra,check,old+extra)
        pole(f'light_mu1_{inv}',x,A(1),A(1),A(1)/16)
        pole(f'heavy_mu1_{inv}',A(1),x,A(1)/16,A(1))
        for Q in map(A,('0.25','1','4','16')):
            tree=1/(Q+x)+1/(16*(Q+1))
            q=R(int((4*Q).unique_fmpz()),4)
            exact=1/(q+R(1,inv*inv))+1/(16*(q+1))
            assert (tree-A(str(exact))).contains(0)
            out(f'line_mu1_{inv}_4Q{int((4*Q).unique_fmpz())}',exact,Q*tree*pol(Q)/z0)
if __name__=='__main__':main()
