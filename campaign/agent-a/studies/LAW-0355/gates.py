"""Exact real linear search on compact supports with no periodic wrap."""
from z3 import Real,Reals,Solver,Or,sat,unsat
N={sat.r:0,unsat.r:0}
def check(label,expected,*args):
    s=Solver();s.add(*args)
    ans=s.check()
    print(label,ans)
    assert ans==expected
    N[ans.r]+=1
a,b,c,d,e,t,q,r,h,w,x,y,l,z=Reals('a b c d e t q r h w x y l z')
loop=[a+c==0,b-a==0,d-c==0,-b-d==0]
check('closed-loop',sat,*loop,a==1)
check('tree',unsat,*loop,a!=0,d==0)
check('interior-exterior-flux',sat,b==a,d==c,a+c==1)
check('on-shell-tip',unsat,*loop,a+c!=0)
check('off-shell',sat,a+c==-r,r!=0)
check('phase-transport',unsat,(a+q-r)+(b+r-t)-(c+q-w)-(d+w-t)!=a+b-c-d)
check('pure-frame',unsat,a==q-r,b==r-t,c==q-w,d==w-t,a+b!=c+d)
check('single-mode',sat,4*e==4*w+h,12*t==12*w-h,h!=0,e!=t)
check('scalar-mode',unsat,4*e==4*w+h,12*t==12*w-h,h!=0,e==t)
check('mean-only',sat,a+b==0,c+d==0,a!=c,a!=0,c==0)
check('trace-blind',sat,e+3*t==4*w,e!=t,w==0)
check('no-mean-noise-fix',sat,a+b==c+d,a==1,b==0,c==2,d==-1)
check('record-contrast-rigidity',unsat,a+b==c+d,b==d,a!=c)
check('shared-zero',unsat,x-y==a-b,x==y,a!=b)
check('independent-volume',sat,x==a,y==b,z!=3*(x+y),x-y==1)
check('equal-charge-unequal-energy',sat,a==b,w!=h)
# Compact modifications in a 2D marginal. Integrated transverse divergences telescope.
# T components a=T^0_0,b=T^1_0,c=T^0_1,d=T^1_1, backward divergence.
def lattice(n):
    cells=[(i,j) for i in range(n) for j in range(n)]
    ext=[(i,j) for i in range(n+2) for j in range(n+2)]
    def field(label):
        m={(i,j):Real('%s%d_%d'%(label,i,j)) for i,j in cells}
        return lambda i,j:m.get((i,j),0)
    A,B,C,D=[field(k) for k in 'ABCD']
    def Q0(i,j):return A(i,j)-A(i-1,j)+B(i,j)-B(i,j-1)
    def Q1(i,j):return C(i,j)-C(i-1,j)+D(i,j)-D(i,j-1)
    def curl(i,j):return Q0(i,j)-Q0(i,j-1)-Q1(i,j)+Q1(i-1,j)
    closed=[curl(*p)==0 for p in ext]
    conserved=[f(*p)==0 for p in ext for f in [Q0,Q1]]
    total=lambda f:sum(f(*p) for p in cells)
    at=total(A);dt=total(D)
    label=lambda s:s+'-'+str(n)
    check(label('moment'),unsat,sum(i*j*curl(i,j) for i,j in ext)!=at-dt)
    check(label('arbitrary-shear-repair'),unsat,*closed,at-dt==1)
    check(label('isotropic'),sat,*closed,at==1,dt==1)
    check(label('conservation-cost'),unsat,*conserved,at!=0)
    check(label('improvement'),sat,*conserved,A(0,0)==1,B(0,0)==C(0,0))
    check(label('integrated-converse-fails'),sat,at==dt,curl(1,1)!=0)
    check(label('missed-boundary'),sat,*[curl(*p)==0 for p in cells],at-dt==1)
    check(label('compensating-cost'),unsat,*closed,at==3+x,dt==1+y,x-y!=-2)
    # Fixed link phase or its opposite. Each unit activates the same cost,
    # either orientation, so sign changes cannot cancel a one-sign shape.
    bits=[Real('spin%d_%d'%p) for p in cells]
    check(label('fixed-angle-net'),unsat,*closed,*[Or(v==0,v==1) for v in bits],
          sum(bits)>0,at-dt==-sum(bits))
for n in [2,3,5]:lattice(n)
print('totals',N[-1],'UNSAT',N[1],'SAT')
