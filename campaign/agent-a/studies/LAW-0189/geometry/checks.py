import z3 as z
def test(label,*args,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=5000);s.add(*args)
    r=s.check()
    print(label,r)
    assert r==expect
a,b,x,y,k,m,h,u,v,N=z.Reals('a b x y k m h u v N')
# Rank-one probabilities for the two spectator channels.
test('proper positive lapse weights',N>=z.Q(9,10),3*N*N*x==2,z.Or(x<=0,x>=1))
test('derivative of temporal inclusion',x==z.Q(2,3),u==-2*x,z.Or(x+u!=-x,1-x-u!=5*(1-x)))
test('static density response',u==a-6*b,v==b,5*a-2*u!=3*a+12*v)
test('three-axis recoil',
     (6-2*x)*(6-2*y)*(6-2*k)-2*(6-x)*(6-y)*(6-k)+216!=
     12*(x*y+x*k+y*k)-6*x*y*k)
test('curvature is uniform-null',k==0,a!=b,a*k!=b*k)
test('Bragg separation',k>0,a!=b,m+2*a*k==m+2*b*k)
test('on-shell reversal positivity',m>0,h>0,x>=0,y>=0,2*m*m+h*x*y/3<=0)
# At equal sharing ±P/2 have no common spectator for the tested nonzero P.
for L in (16,32):
    t=z.Int('t')
    s=z.Solver()
    s.add(t>=0,t<L,(t-L//16)%L==0,(t+L//16)%L==0)
    print('common spectator at L',L,s.check());assert s.check()==z.unsat
test('stationary spectator is possible at odd mode',a==0,a*(a-1)==0,a*(a+1)==0,expect=z.sat)
test('normalized central response quotient',a>0,(a+b)+(a-b)!=2*a)
test('uniform clock cannot remove a slope ratio',a>0,b>0,k>0,u*k==a,v*k==b,u==v,a!=b)
