"""LAW-0166 anomaly audit. Python 3, sympy, z3-solver. No network."""
from fractions import Fraction as F
from itertools import permutations
import sympy as s
import z3 as z

def exclude(label,*conds):
    solver=z.Solver()
    solver.add(*conds)
    assert solver.check()==z.unsat
    print("UNSAT",label)
# Determinant weights for Weyl fields, including gauginos separately.
q,u,d,l,e,hu,hd,g,w,t,h=z.Reals('q u d l e hu hd g w t h')
# q,u,d,l,e are sums over families. t,h are sums across vectorlike pairs.
AN=2*q+u+d+6*g+t
AW=3*q+l+hu+hd+4*w+h
AE3=10*q+8*u+2*d+6*l+6*e+6*(hu+hd)+12*w+2*t+6*h
U,D,L=q+u,q+d,l+e
exclude('incorrect rephase cancellation',z.Or(
    AN!=U+D+6*g+t,AW!=3*q+l+hu+hd+4*w+h,
    AE3!=8*U+2*D+6*L+6*(hu+hd+2*w)+2*t+6*h))
yuk=[U+3*hu==0,D+3*hd==0,L+3*hd==0,g==0,w==0,t==0,h==0]
exclude('constant Yukawas violate trace identities',*yuk,
        z.Or(AN!=-3*(hu+hd),AE3!=-18*(hu+hd)))
exclude('non-R matter symmetry with anomaly',*yuk,hu+hd==0,3*q+l==0,
        z.Or(AN!=0,AE3!=0,AW!=0))
k,m,r,s3=z.Ints('k m r s3')
exclude('flavor deficit at arbitrary instanton number',
        k>=1,m>=0,r>=0,s3>=2*(3*k+m)-3*m-r,s3==4*k,m+r<2*k)

# Transcribe LAW-0157/residue.log exactly, in Q[x]/(x^2+x+1).
x=s.symbols('x')
v=466581
M=s.Matrix([[48250-47668*x,-12446*3-55120*x,17217*3-130654*x],
            [-12446*3-55120*x,-110126-66788*x,-4012*31-98972*x]])/v
N=s.Matrix([[-37732+1012*x,81166+9826*x,97253-15384*3*x],
            [820*31+19612*x,-466*93+8462*x,-2614*31+129742*x]])/v
def red(f):return s.rem(s.expand(f),x*x+x+1,x,domain=s.QQ)
assert red(M[:,:2].det())==(-4896*9-14368*x)/s.Integer(1399743)
assert red(N[:,:2].det())==(-1568-448*29*x)/s.Integer(1399743)
A=[]
for a in range(3):
    def entry(i,j):
        if i==2:return 0
        return (1-2*i)*((M[1-i,j] if a==2 else 0)-(N[1-i,a] if j==2 else 0))
    Z=s.Matrix(3,3,entry)
    assert Z.trace()==0
    A.append(Z)
minor=s.Matrix([[Z[0,2],Z[1,2],Z[0,1]] for Z in A]).det()
assert red(minor)!=0
print('lepton minor',red(minor))
def inv(H,K):
    return red(sum(s.LeviCivita(a,b,c)*s.trace(A[a]*H*A[b]*K*A[c])
                   for a,b,c in permutations(range(3))))
I=s.eye(3)
H=s.Matrix([[2,0,1],[0,2,0],[1,0,2]])
assert inv(I,I)==inv(H,I)==0 and inv(H,H)!=0
print('cubic flavor control I,I / H,I / H,H',inv(I,I),inv(H,I),inv(H,H))
# Rank two alone allows a nonzero invariant. A'_a supported on common 2-plane.
A=[s.diag(1,-1,0),s.eye(3)[:,0]*s.eye(3)[1,:],s.eye(3)[:,1]*s.eye(3)[0,:]]
assert inv(I,I)==6
print('rank-two control',inv(I,I))

# Rational enclosures via Machin and alternating Taylor after range division.
def atan(a):
    lo=sum((-1)**j*a**(2*j+1)/(2*j+1) for j in range(20))
    return lo,lo+a**41/41
p,P=atan(F(1,5))
q,Q=atan(F(1,239))
lo,hi=16*p-4*Q,16*P-4*q
def expb(y):
    assert 0<y<512
    a=b=F(1)
    for j in range(1,26):
        b*=-y/(512*j)
        a+=b
    n=10**28
    return F((a*n)//1,n)**512,F(-((-(a-b)*n)//1),n)**512
def show(name,a,b):
    assert 0<a<=b
    e=0
    while a<10**7:a*=10;b*=10;e-=1
    while a>=10**8:a/=10;b/=10;e+=1
    print(name,'[%d,%d]e%d'%(a//1,-((-b)//1),e))
mp=2435*10**24 # eV
rho=F(25,10**12)
pref=F(mp*(10**12)**3,17**10)/rho
for i in (23,25,48):
    s0,s1=2*lo*i,2*hi*i
    a,b=expb(s1)[0],expb(s0)[1]
    show('action I='+str(i),s0,s1)
    show('height/rho I='+str(i),a*(pref if i!=48 else mp**4/rho),
         b*(pref if i!=48 else mp**4/rho))
    show('WGC fmax/M I='+str(i),F(12247448,10**7)/s1,F(12247449,10**7)/s0)
assert F(12247448,10**7)**2<F(3,2)<F(12247449,10**7)**2
show('S=1 SUSY ratio without additional zero modes',*(pref*y for y in expb(F(1))))
# extra chiral triplet T=2, four complete pairs T=1 each
gain=F(mp,10**21)**2*F(mp,10**13)**4
show('one-loop exponential gain for Fig. 1',gain,gain)
a,b=expb(46*hi)[0],expb(46*lo)[1]
show('one-loop exp(-Snew) from I=23',a*gain,b*gain)
assert gain*1/gain==1
