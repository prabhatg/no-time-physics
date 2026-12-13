"""Frozen slabs. Independent ODE exponentials versus closed-form SU(2) products."""
import csv,itertools,math,cmath
import numpy as np
from scipy.linalg import expm
def step(g,L,a):
    d=a*g*g/2
    z=math.hypot(g,d)
    C=math.cos(z*L)
    R=math.sin(z*L)/z if z else L
    p=d*R
    return cmath.exp(1j*d*L)*np.array([[C+1j*p,g*R],[-g*R,C-1j*p]])
def direct(seq,a):
    U=np.eye(2,dtype=complex)
    J=np.eye(2)
    for g in seq:
        U=expm(np.array([[1j*a*g*g,g],[-g,0]])/len(seq))@U
        J=expm(np.array([[0.,1.],[-g*g,0.]])/len(seq))@J
    return U,J
def product(seq,a):
    U=np.eye(2)
    for g in seq:U=step(g,1/len(seq),a)@U
    return U
def overlap(U,K,b):
    # Two distinguishable rails. Antisymmetric channel returned coherently.
    E=np.array([0,1,-1,0],dtype=complex)/math.sqrt(2)
    out=np.kron(U,U)@E
    return np.vdot(E,out)*cmath.exp(-2j*b*K)
def norm(A):return np.max(abs(A))
Z=np.diag([1,-1])
a,b=5.,1.
mx=0.
rows=[]
for G,n in itertools.product((0.,.3,.8),(1,2,4,8)):
    vals=[]
    for bits in itertools.product((-1,1),repeat=n):
        seq=[G*j for j in bits]
        U,J=direct(seq,a)
        K=G*G
        ref=cmath.exp(1j*(a-2*b)*K)
        err=max(norm(U-product(seq,a)),norm(U.conj().T@U-np.eye(2)),
            abs(overlap(U,K,b)-ref),abs(J[0,0]-math.cos(G)),abs(J[1,0]+G*math.sin(G)),
            norm(product(seq[::-1],a)-Z@U.T@Z),norm(product([-g for g in seq],a)-Z@U@Z),
            abs(product(seq,0)[0,0]-math.cos(sum(seq)/n)))
        mx=max(mx,err)
        P=abs(U[1,0])**2
        # With no tensor transducer, bound the amplitude return error by K/2.
        assert abs(U[0,0]-cmath.exp(1j*a*K))<=K/2+1e-12
        word=''.join('P' if j>0 else 'M' for j in bits)
        vals.append(P)
        rows.append([G,n,word,sum(bits),J[0,0],-J[1,0],P,overlap(U,K,b).real,overlap(U,K,b).imag,err])
        if G==.8 and word in ('PPMM','PMPM','PMMP'):print(word,P)
    print('magnitude cells range',G,n,min(vals),max(vals))
assert mx<1e-10
print('cases max residual',len(rows),mx)
with open('slabs.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['g_abs','cells','signs','sign_sum','width','convergence','conversion','relative_real','relative_imag','max_error'])
    for row in rows:w.writerow(row[:4]+['%.14g'%z for z in row[4:]])
# Fixed K and identical intensity do not protect a non-identical second rail.
U,_=direct([.8,.8,-.8,-.8],a)
V,_=direct([.8,-.8,.8,-.8],a)
E=np.array([0,1,-1,0])/math.sqrt(2)
survive=abs(E@np.kron(U,V)@E)**2
assert survive<.999
print('unequal rail singlet survival',survive)
