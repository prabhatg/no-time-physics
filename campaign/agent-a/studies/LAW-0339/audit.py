"""Independent Gaussian pivot audit. No imports from the main study."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'): os.environ[key]='1'
import itertools
from math import pi
import numpy as np
from scipy.linalg import eigvalsh
import sympy as s
I=s.I
pairs=[('025413','134052'),('410352','315024'),('50476213','46072513'),('56104732','52607413')]

def kernel(p):
    n=len(p)
    D=s.eye(n)
    for i in range(n):
        for j in range(i):
            if p[j]<p[i]:
                k=sum(p[j]<p[h]<p[i] for h in range(j+1,i))
                D[i,j]=-s.Rational(8,9*2**k)*(1-2*k+k*(k-1)//2)
    return D

def H(D):
    return D.T*D-I*(D+D.T)/2

def pivots(P,Q):
    # Integrate one real coordinate at a time, taking each sqrt on Re pivot > 0.
    A=(H(P).conjugate()+H(Q))/2
    assert A.T==A
    det=s.S.One
    overlap=1+0j
    while A.rows:
        a=A[0,0]
        assert s.re(a)>0
        det=s.expand(det*a)
        overlap/=complex(a)**.5
        A=(A[1:,1:]-A[1:,0]*A[0,1:]/a).applyfunc(s.expand)
    assert abs(overlap**-2-complex(det))<1e-10
    # Compare real congruence whitening on the original coordinates.
    Z=np.array((H(P).conjugate()+H(Q))/2,dtype=complex)
    w=eigvalsh(Z.imag,Z.real)
    alt=np.linalg.det(Z.real)**(-.5)*np.prod((1+1j*w)**(-.5))
    assert abs(alt-overlap)<1e-10
    return det,overlap

def show(z):
    return f'{z.real:.11f}{z.imag:+.11f}i'

def scan(P,Q):
    A=np.array(H(P),dtype=complex).conj()
    B=np.array(H(Q),dtype=complex)
    n=len(A)
    rows=np.array(list(itertools.permutations(range(n))))
    mags=abs(np.linalg.det((A+B[rows[:,:,None],rows[:,None,:]])/2))**(-.5)
    assert abs(mags[0]-abs(pivots(P,Q)[1]))<1e-10
    def exact(index):
        row=rows[index].tolist()
        R=Q.extract(row,row)
        mag=abs(pivots(P,R)[1])
        assert abs(mag-mags[index])<1e-10
        assert abs(pivots(P.extract(row,row),R)[1]-pivots(P,Q)[1])<1e-10
        return ''.join(str(k) for k in row),mag
    return exact(mags.argmin()),exact(mags.argmax())

def count(p):
    # Each event includes a scalar phase for each unordered pair in its strict past.
    return sum(k*(k-1)//2 for k in [sum(x<y for x in p[:i]) for i,y in enumerate(p)])

def phases(G):
    # Exploratory constructive decomposition of one three-arm coherence matrix.
    lam,U=np.linalg.eigh(G)
    assert lam[0]>-1e-10
    V=np.sqrt(lam[lam>1e-10])[:,None]*U[:,lam>1e-10].conj().T
    r=len(V)
    if r==1:
        d=V[0]/abs(V[0])
        return [(1.,d)]
    basis=[]
    for i in range(r):
        for j in range(i,r):
            f=np.zeros((r,r),complex)
            f[i,j]=1
            if i==j:
                basis.append(f)
            else:
                basis+=[f+f.T,1j*(f-f.T)]
    A=np.stack([np.diag(V.conj().T@x@V).real for x in basis],axis=1)
    h=np.linalg.svd(A,full_matrices=True)[2][-1]
    H=sum(t*x for t,x in zip(h,basis))
    e=np.linalg.eigvalsh(H)
    assert e[0]<0<e[-1]
    left=-1/e[-1];right=-1/e[0]
    out=[]
    for l,y in ((left,right/(right-left)),(right,-left/(right-left))):
        assert y>0
        out.extend((y*t,d) for t,d in phases(V.conj().T@(np.eye(r)+l*H)@V))
    return out

change=[]
for p,q in pairs:
    print('pair',p,q)
    P,Q=kernel(p),kernel(q)
    Z=s.eye(len(p))
    det,u=pivots(P,Q)
    print('inverse squared',det)
    print('P Q',show(u),'abs %.11f'%abs(u),'one-field dark %.11f'%((1-u.real)/2))
    (i,lo),(j,hi)=scan(P,Q)
    print('min',i,'%.11f'%lo,'max',j,'%.11f'%hi)
    change.append(hi-lo)
    dp,v=pivots(Z,P)
    dq,w=pivots(Q,Z)
    B=u*v*w
    T=s.expand(det*dp*dq)
    assert abs(B**-2-complex(T))<1e-8
    print('Z P',show(v),'Q Z',show(w))
    print('triple',show(B),'phase %.11f'%np.angle(B),'exact Im inverse-square nonzero',s.im(T)!=0)
    G=np.array([[1,v,w.conjugate()],[v.conjugate(),1,u],[w,u.conjugate(),1]])
    for S in (0,1,2,4,8):
        terms=phases(G**S)
        assert len(terms)<=4 and abs(sum(y for y,d in terms)-1)<1e-10
        assert np.allclose(G**S,sum(y*np.outer(d.conj(),d) for y,d in terms),atol=1e-10,rtol=0)
    print('classical phase reconstruction S=0,1,2,4,8 <=4 atoms passed')
    print('past pairs',count(p),count(q),'phase pi/2 per past pair dark %.11f'%((1-(u*1j**(count(q)-count(p))).real)/2))
    # Hidden markers. Three arms indexed Z,P,Q. Marker overlaps along tree Z-P and Z-Q are .5.
    for sgn in (1,-1):
        r=np.sqrt(3)/2
        M=np.array([[1.,0.],[.5,r],[.5,r*sgn]])
        G=M@M.T
        assert np.allclose(G[0],[1,.5,.5])
        assert abs(G[1,2]-(.25+.75*sgn))<1e-12
        print('marker',sgn,'P Q',show(G[1,2]*u),'dark %.11f'%((1-(G[1,2]*u).real)/2))
assert max(change)>.01

# Three alternative extensions of a two-point antichain.
print('antichain')
U,V,W=map(kernel,['210','201','102'])
assert U[:2,:2]==V[:2,:2]==W[:2,:2]==s.eye(2)
answers=[]
for P,Q in ((U,V),(V,W),(U,W)):
    x=-P[2,:2];y=-Q[2,:2]
    d=y-x;t=y+x
    v=d.dot(d)/2;c=d.dot(t)/2;w=t.dot(t)/2
    expected=1+5*v/8+I*c/2+(v*w-c**2)/16
    det,a=pivots(P,Q)
    assert s.expand(det-expected)==0
    print('d',list(d),'Var d',v,'Cov d,s',c,'Gram',v*w-c**2,'inverse squared',det,'visibility %.11f'%abs(a))
    answers.append((v,abs(a)))
assert answers[0][0]==answers[1][0] and abs(answers[0][1]-answers[1][1])>1e-5

# Added four-arm challenge, registered in phase-plan.md.
# Arms 0,1,2,3 are the isolated reference and the child rotated by 0,pi,pi/2.
from flint import acb,arb,ctx
ctx.prec=144
print('single-link and rotated child')
for b in (64,32,16,8,4,2):
    k=arb(16)/(9*b)
    J=acb(0,1)
    t=[1,-1,J]
    ref=1/(1+(5+4*J)*k*k/16).sqrt()
    G=[[acb(1),ref,ref,ref]]
    for i in t:
        G.append([ref.conjugate()]+[1/acb(1+5*k*k*(1-j/i)/8).sqrt() for j in t])
    def norm(d):
        v=sum(acb(d[i]).conjugate()*G[i][j]*d[j] for i in range(4) for j in range(4))
        assert v.imag.contains(0)
        return v.real
    a=norm([-1,1,0,0]);c=norm([-2,1,1,0]);h=norm([-1+J,-J,0,1])
    margin=a-3*c-8*h
    print('eps 1/'+str(b),'a c h margin',*(z.str(12) for z in (a,c,h,margin)))
    if b==64:assert margin>0
    P=s.eye(2)
    P[1,0]=-s.Rational(16,9*b)
    assert abs(complex(ref)-pivots(s.eye(2),P)[1])<1e-10
