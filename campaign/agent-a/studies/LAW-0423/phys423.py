"""Independent apparatus audit. No data or Monte Carlo. Exact SymPy and deterministic ladder checks."""
from math import pi, sin, cos, sqrt
from sympy import Matrix, Rational, I, eye, zeros, sqrt as root, kronecker_product as kron, simplify
c=Rational(999,1000)
d=root(1-c**2)
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=Matrix([[1,0],[0,-1]])
B=eye(3)
def zero(M):
    assert all(simplify(i)==0 for i in M)
def test(O):
    # A total-energy doublet times two degenerate qutrit latches.
    # Empty codeword |0,0>; recorded codewords |1,1>,|2,2>.
    rec={s:zeros(4) for s in [1,-1]}
    for b in [1,-1]:
        T=c*X+b*d*O
        V=zeros(18)
        for j,s in enumerate([1,-1]):
            Q=(eye(2)+s*T)/2
            z=Q[:,0]/root(Q[0,0])
            zero(z*z.H-Q)
            h=Matrix([1,s])/root(2)
            K=h*z.H
            # The superoperator after tracing one record copy.
            rec[s]+=kron(K.conjugate(),K)/2
            W=B[:,j+1]*B[:,0].T
            V+=kron(K,W,W)
        blank=kron(eye(2),B[:,0]*B[:,0].T,B[:,0]*B[:,0].T)
        zero(V.H*V-blank)
        zero(V*V)
        # On ran(blank)+ran(V) swap, leave complement fixed.
        # Explicit involution checked by moving blank back from the recorded state.
        U=V+V.H+eye(18)-blank-V*V.H
        zero(U*V-blank)
        zero(U*blank-V)
    return rec
A=test(Z);D=test(Y)
for s in [1,-1]:
    zero(A[s]-D[s])
print("doublets_isometry_reversal_and_averaged_instruments exact")
def fmt(*args):return ' '.join('%.11g'%i for i in args)
print("c sign_tilt p_guess_Z p_guess_Y work_ground_over_gap",fmt(c,d,(1+d)/2,.5,.5))
# Sine ladder with margin for one use left at each edge.
for N in (1,16,128,156,157,255):
    f=[0]+[sqrt(2/(N+1))*sin(pi*n/(N+1)) for n in range(1,N+1)]+[0]
    mean=sum(n*v*v for n,v in enumerate(f))
    v=sum(a*b for a,b in zip(f,f[1:]))
    assert abs(mean-(N+1)/2)<1e-10 and abs(v-cos(pi/(N+1)))<1e-13
    w=float(c)*v
    print('N battery_mean v w eig_error ground_bound',N,fmt(mean,v,w,(1-w)/2,.5*(1+sqrt(1-w*w))))
threshold=sqrt(1-.02**2)
assert cos(pi/157)<threshold<=cos(pi/158)
print('visibility_for_q51_min_N_ideal',fmt(threshold),157)
# Leakage control. Exterior can access a copy with probability l.
print('independent_flagged_leakage_2pct_ground_q',fmt(.02+.98/2))
