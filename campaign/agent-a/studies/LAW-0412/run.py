"""Neutral diagnostics for inherited points, not model predictions or fits."""
from mpmath import mp as m
m.dps=86
mi=m.mpf('513974356.2636227')
mu=m.mpf('2.679619152712922e16')
pl=m.mpf('2.435e18')
g=m.mpf('.57')
z=m.zeros(3)
I=m.eye(3)
def mass(*blocks):
    n=3*len(blocks)
    M=m.zeros(n)
    for i,row in enumerate(blocks):
        for j,mat in enumerate(row):
            M[3*i:3*i+3,3*j:3*j+3]=mat
    assert m.norm(M-M.T)<1e-60
    return M
def sv(M):
    return m.svd_c(M,compute_uv=False)
def op(Ys,A):
    return sum(((a.H*b).T*A*(b.H*a) for a in Ys for b in Ys),m.zeros(3))
def show(what,items):
    print(what,*[m.nstr(r,11) if abs(r)>m.mpf('1e-55') else '0' for r in items])
def flow(Ys,J,s):
    Q=m.zeros(9)
    for j in range(9):
        E=m.zeros(3)
        E[j//3,j%3]=1
        Q[:,j]=m.matrix(list(op(Ys,E)))
    a=m.expm(-s*Q)*m.matrix(list(J))
    h=m.matrix([[a[3*i+j] for j in range(3)] for i in range(3)])
    assert m.norm(h-h.T)<1e-60
    e=term=J
    for k in range(1,23):
        term=-s/k*op(Ys,term)
        e=e+term
    assert m.norm(e-h)<1e-60
    return h
s=4*m.log(mu/mi)/(16*m.pi**2)**2
show('L, crossed coefficient times L',[m.log(mu/mi),s])
for digits in (72,100):
  m.dps=digits
  print('working digits',digits)
  outputs=[]
  for j in [4,8]:
    t=list(map(m.mpf,open('repair.txt').read().splitlines()[j-1].split()))
    H=m.diag([m.exp(a) for a in t[:3]])
    Y=m.matrix([m.mpf('.04')*(t[9+i]+1j*t[12+i]) for i in range(3)])
    J=Y*Y.T/m.norm(Y)**2
    A=m.zeros(3)
    for k,(a,b) in enumerate(((0,1),(0,2),(1,2))):
        A[a,b]=m.exp(t[k+3]+1j*t[k+6])
        A[b,a]=-A[a,b]
    x=mu/pl
    K=-3*(A+Y*Y.T)
    N=(H+x*K)/m.sqrt(1+x*x)
    D=m.mpf('174.1')*N
    v=mi/g
    show('row '+str(j)+' d GeV',sv(D))
    show('vertex norms, v',[sv(H)[0],sv(K)[0],v])
    assert m.norm(op([H,K],J)-op([N,(K-x*H)/m.sqrt(1+x*x)],J))<1e-60
    # V spans ker J, so V^T dJ V is the first variation in the massless plane
    V=m.svd_c(J)[2].H[:,1:]
    assert m.norm(J*V)<1e-60
    for label,yset in [('one',[H]),('both',[H,K])]:
        B=op(yset,J)
        projected=sv(s*v*V.T*B*V)
        assert projected[0]>0
        if label=='one':assert projected[1]<1e-55
        show(label+' projected r2,r3 GeV',projected)
        for name,f in [('linear',J-s*B),('cross-only',flow(yset,J,s))]:
            R=v*f/sv(f)[0]
            masses=sv(R)
            M=mass([z,D],[D.T,R])
            w=sv(M)
            assert abs(m.det(M)/(-m.det(D)**2)-1)<1e-45
            assert abs(m.fprod(w)/abs(m.det(D))**2-1)<1e-42
            assert m.norm(R-R.T)<1e-50
            show('  '+name+' r2 r3 GeV',[masses[1],masses[2]])
            show('  smallest three eV',[1e9*w[k] for k in [5,4,3]])
            outputs+=list(masses)+list(w)
    print('complete')
  if digits==72:old=outputs
  else:
    assert all(abs(q-p)<m.mpf('1e-38')*max(abs(q),m.mpf('1e-15')) for p,q in zip(old,outputs))
print('precision check passed')
# Null and known positive controls
J=m.diag([1,0,0])
assert m.norm(flow([J],J,s)-m.exp(-s)*J)<1e-60
C=m.matrix([[0,0,1],[1,0,0],[0,1,0]])
u=sv(flow([I/m.sqrt(2),C/m.sqrt(2)],J,s))
assert max(abs(u[k]-(m.exp(-s/4)-m.exp(-s))/3) for k in (1,2))<1e-60
show('cyclic singulars',u)
