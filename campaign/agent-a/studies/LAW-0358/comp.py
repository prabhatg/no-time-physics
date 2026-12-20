"""Independent finite-moment dilation for LAW-0358. Only NumPy is needed."""
import numpy as np

a, b = 3/5, 15/17
c, r = (a+b)/2, (b-a)/2
tol = 1e-9

def sym(x):
    return (x+x.T)/2

def root(x, inverse=False):
    d, V = np.linalg.eigh(sym(x))
    assert min(d) > -1e-11
    keep = d > 1e-12
    return (V[:,keep]*d[keep]**(-.5 if inverse else .5)) @ V[:,keep].T

def completion(B, A, H):
    # Remove null channels and normalize the static moment to I.
    d, Q = np.linalg.eigh(B)
    assert min(d) > -1e-11
    keep = d > 1e-12
    L = Q[:,keep]*np.sqrt(d[keep])
    J = Q[:,keep].T/np.sqrt(d[keep,None])
    n = len(J)
    I = np.eye(n)
    P = L @ J
    for X in (A,H):
        assert np.max(np.abs(P@X@P-X)) < tol
    A, H = [sym(J@X@J.T) for X in (A,H)]
    assert min(np.linalg.eigvalsh((a+b)*I-A-a*b*H)) > -1e-11
    S, R = root(H), root(H,True)
    U = np.vstack((S,0*I))
    V = np.vstack((R,root(A-R@R)))
    W = ((V-c*U)@R)/r
    M, N = sym(W[:n]), W[n:]
    D = root(I-M@M)
    F = N@root(I-M@M,True)
    assert np.linalg.norm(F,2) < 1+tol
    T = np.block([[M,D@F.T],[F@D,-F@M@F.T]])
    Y = c*np.eye(2*n)+r*T
    assert np.max(abs(Y@U-V)) < tol
    # Compress to the Gram span to attain the least rank-one multiplicity.
    E, s, _ = np.linalg.svd(np.hstack((U,V)),full_matrices=False)
    E = E[:,s>1e-10]
    y, Z = np.linalg.eigh(sym(E.T@Y@E))
    Z = E@Z
    couplings = (L@U.T@Z)*np.sqrt(y)
    m = 2*np.sqrt((1+y)/(1-y))
    assert min(m) > 4-tol and max(m) < 8+tol
    live = np.linalg.norm(couplings,axis=0) > 1e-11
    return m[live], couplings[:,live]

def response(s,m,v):
    return (v/(1-s/m**2))@v.T

def report(label,B,A,H,show=False):
    m,v = completion(B,A,H)
    err = max(np.max(abs(response(s,m,v)-Y))
              for s,Y in [(0,B),(-4,(B+A)/2),(4,(B+H)/2)])
    rank = np.linalg.matrix_rank(np.block([[H,B],[B,A]]),tol=1e-10)
    assert len(m) == rank <= 2*np.linalg.matrix_rank(B) and err < tol
    print(label,len(m),'poles, all entries and masses within 1e-9')
    if show:
        print('mass and coupling vector')
        for x,w in zip(m,v.T):
            w = w*np.sign(w[np.argmax(abs(w))])
            print(*(format(t,'.9f') for t in (x,*w)))

G = np.array([[1,0,0],[.4,1,0],[-.2,.3,1]])
I = np.eye(3)
D = np.diag([.64,.74,.84])
L = np.linalg.inv(D)
U = ((a+b)*I-D)/(a*b)
Q = root(U-L)
u = np.array([1,2,-1])
K = .25*I+.5*np.outer(u,u)/(u@u)
H = L+Q@K@Q
comm = np.linalg.norm(D@H-H@D)
assert comm > 1e-6
print('whitened commutator norm',format(comm,'.9f'))
for tag,F in [('full',G),('singular',np.vstack((G,G[0]-G[2])))]:
    for mode,X in [('low',L),('high',U),('interior',H)]:
        report(tag+' '+mode,F@F.T,F@D@F.T,F@X@F.T,tag=='full' and mode=='interior')
bad = .5*I
bad[0,1] = bad[1,0] = .75
W = L+Q@bad@Q
assert np.all(np.diag(W-L)>0) and np.all(np.diag(U-W)>0)
assert min(np.linalg.eigvalsh(W-L)) < 0 and min(np.linalg.eigvalsh(U-W)) < 0
print('diagonal-only target rejected by both matrix tests')
# Scalar counterexamples.
for gap in [.1,.01,.001]:
    y = np.array([gap,b])
    p = (b-.74)/(b-gap)
    w = np.array([p,1-p])
    assert abs(sum(w)-1)<tol and abs(w@y-.74)<tol and min(w)>0
    print('shrinking gap, light mass and C(+4)',*(format(x,'.8f') for x in
        (2*np.sqrt((1+gap)/(1-gap)),(1+w@(1/y))/2)))
m = np.array([4.,8.])
v = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
for s in [0,-4,4]:
    X,Y = response(s,m,v),response(s,m[::-1],v)
    assert np.allclose(X.diagonal(),Y.diagonal())
    if s == 0: assert np.allclose(X,Y)
    else:
        assert X[0,1]*Y[0,1]<0
        print('swapped poles s and crossed entries',s,format(X[0,1],'.8f'),format(Y[0,1],'.8f'))
y = D.diagonal()
w = np.array([1.,-2.,1.])
assert sum(w)==0 and abs(w@y)<tol and w@(1/y) > 0
print('signed null direction C(+4)',format(w@(1/y)/2,'.8f'))
assert all(s*(s+4)==0 for s in (-4,0)) and 4*(4+4)==32
print('free local polynomial target shift per unit coefficient',32)

# Exploratory boundary case with one rank of excess over the minimum.
Yedge = np.diag([a,.74,b])
Hedge = (np.linalg.inv(Yedge)+((a+b)*I-Yedge)/(a*b))/2
report('endpoint eigenspaces',I,Yedge,Hedge)
