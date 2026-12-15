from math import pi,sqrt
import itertools,cmath, numpy as np
import sympy as s
c=4/sqrt(6)
w=[1,-9,16,-8]
def catalogue(n):
    pairs=list(itertools.combinations(range(n),2))
    for bits in range(1<<len(pairs)):
        r=np.zeros((n,n),dtype=np.int64)
        for i,(a,b) in enumerate(pairs):r[b,a]=(bits>>i)&1
        # Closed subsets already contain every transitive closure once.
        z=r@r
        if np.any((z>0)&(r==0)):continue
        yield bits,r,z
def block(n,i,j,t):
    d=np.eye(n)[i]-np.eye(n)[j]
    return np.eye(n)+(cmath.exp(-1j*t)-1)*np.outer(d,d)/2
print("N forward-orders noncommuting-product (>1e-8) max singular difference")
with open('orders.tsv','w') as f:
    print("n bits S W shift c-norm-reversal",file=f)
    for n in range(1,6):
        errors=[]
        for bits,r,z in catalogue(n):
            W=0
            L=r*(z==0)
            A=np.eye(n)
            U=A.copy()
            for i,j in zip(*np.nonzero(r)):
                q=w[z[i,j]]
                A[i,j]=-q
                W+=q
                if z[i,j]==0:assert q==1
                U=block(n,i,j,c*q)@U
            # U.T reverses the order because all factors are symmetric.
            err=np.linalg.norm(U-U.T,2)
            errors.append(err)
            assert abs(np.linalg.det(A)-1)<1.e-10
            assert np.linalg.norm(U.conj().T@U-np.eye(n))<1.e-10
            assert abs(np.linalg.det(U)-cmath.exp(-1j*c*W))<1.e-10
            # det(I+tD), t² coefficient over all transpositions.
            D=L-L.T
            assert -np.trace(D@D)==2*L.sum()
            print(n,bits,n-W,W,n,'%.9f'%(0 if err<1e-11 else err),file=f)
        print(n,len(errors),sum(e>1e-8 for e in errors),'%.9f'%max(errors))
print("V from first tip, reversed vs forward readout at second tip")
u=block(3,2,0,c)@block(3,1,0,c)
print('%.12f %.12f'%(abs(u[2,1])**2,abs(u[1,2])**2))
print("controlled chain vs V vacuum phase, real, imaginary and plus probability")
z=cmath.exp(9j*c)
print('%.12f %.12f %.12f'%(z.real,z.imag,(1+z.real)/2))
a,b,d=s.symbols('a b d')
q=s.symbols('q')
moment=1+a*q+b*q*(q+1)/2+d*q*(q+1)*(q+2)/6
sol=s.solve([moment.subs(q,h/2) for h in map(s.Integer,(1,2,3))],[a,b,d])
print(sol,s.factor(moment.subs(sol)))
assert [sol[x] for x in (a,b,d)]==w[1:]
# coefficient of logs in I0 and I2 determines surviving flat term
F=s.factor(moment.subs(sol))
# J_r=∫ y^r log(y) K(π y²/24) dy via Mellin derivative
def J(r):
    h=s.Rational(r+1,2)
    return s.simplify((24/s.pi)**h*s.gamma(h)*s.diff(F,q).subs(q,h)/4)
print("log moments",J(1),J(2))
coeff=4/s.sqrt(6)
assert s.simplify(2*s.pi*J(1)/4)==1
assert s.simplify(coeff*2*s.pi*J(2)/16)==-2
# ∫ y^r log y v K' = -(r+1)/2 J_r after moment cancellation
assert s.simplify(coeff*2*s.pi*J(2)*(s.Rational(4,16)-(s.Rational(18,16)-s.Rational(2,4))/10))==-6
