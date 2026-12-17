"""Build all flags and scatter in real space, then test the Bloch predictions."""
from itertools import product
import numpy as np

tol = 1e-9

def compare(x, y):
    error = np.max(np.abs(x-y))
    assert error < tol, error
    return error

def build(L):
    cells = list(product(*map(range, L)))
    idx = {x: 3*i for i,x in enumerate(cells)}
    n = len(cells)
    A, B = (np.zeros((12*n, 3*n)) for _ in range(2))
    roots = []
    for x in cells:
        for i,j in [(0,1),(0,2),(1,2)]:
            f = idx[x] + [(0,1),(0,2),(1,2)].index((i,j))
            for axis,move,sign in [(i,None,1),(j,i,1),(i,j,-1),(j,None,-1)]:
                y = tuple((a+(k==move))%L[k] for k,a in enumerate(x))
                row = len(roots)
                A[row,idx[y]+axis] = .5
                B[row,f] = sign*.5
                roots.append(x)
    E = 2*A@A.T - np.eye(len(roots))
    F = np.eye(len(roots)) - 2*B@B.T
    U = E@F
    compare(U.T@U, np.eye(len(roots)))
    return np.array(cells), A,B,E,U

def spectrum(L):
    cells,A,B,_,U = build(L)
    n = len(cells)
    print("torus",L,"m  cos  static  plus  minus  dark  edge+  edge-  max_error")
    for m in cells:
        k = 2*np.pi*m/L
        phase = np.exp(1j*(cells@k))[:,None]/np.sqrt(n)
        W = np.kron(phase,np.eye(12))
        V = np.kron(phase,np.eye(3))
        T = W.conj().T@(U@W)
        a,b = (W.conj().T@(X@V) for X in (A,B))
        errors = [compare(U@W,W@T),compare(T.conj().T@T,np.eye(12))]
        angles = np.angle(np.linalg.eigvals(T))
        errors.append(compare(np.abs(np.linalg.eigvals(T)),1))
        omega = 2*np.arcsin(np.linalg.norm(2*np.sin(k/2))/4)
        d = np.expm1(1j*k)
        moving = bool(m.any())
        trans = np.eye(3)-np.outer(d,d.conj())/np.vdot(d,d) if moving else np.zeros((3,3))
        mult = []
        mass = []
        for label,angle,count in [('static',0,2 if moving else 6),
                ('plus',omega,2 if moving else 0),('minus',-omega,2 if moving else 0),
                ('dark',np.pi,6)]:
            if count == 0:
                mult.append(0)
                mass.append(0.)
                continue
            z = np.exp(1j*angle)
            close = abs(np.exp(1j*angles)-z)<tol
            mult.append(int(close.sum()))
            assert mult[-1] == count
            errors.append(compare(np.exp(1j*angles[close]),z))
            _,s,vt = np.linalg.svd(T-z*np.eye(12))
            rows = vt[s<tol]
            assert len(rows)==count
            H = rows@a
            D = H.conj().T@H
            if label=='dark':
                errors.extend([compare(rows@b,0), compare(H,0)])
            elif label=='static':
                errors.append(compare(D,np.eye(3)-trans))
            else:
                errors.append(compare(D,trans/2))
                mass.append(np.trace(D).real)
        print(''.join(map(str,m)),f'{np.cos(omega)+0.:.8f}' if abs(np.cos(omega))>1e-12 else '0.00000000',
              *mult,*(f'{v:.6f}' for v in mass),'<1e-12' if max(errors)<1e-12 else f'{max(errors):.2g}')

def rivals():
    cells,A,B,E,U = build((3,3,3))
    C = B.copy()
    C[0,0]*=-1
    R = B.copy()
    R[:,0]*=-1
    def walk(M):
        return E@(np.eye(E.shape[0])-2*M@M.T)
    D = walk(C)
    compare(walk(R),U)
    compare(D.T@D,np.eye(len(U)))
    compare((A.T@U@A)**2,(A.T@D@A)**2)
    print("full reorientation invariant, defect all-edge probability calibration max error <1e-9")
    for t in range(5):
        Y = np.linalg.matrix_power(U,t)
        for port in (A,B):
            compare(port.T@Y@port, port.T@Y.T@port)
        print("count",t,"two same-type transfer errors <1e-9")
    star = np.zeros(A.shape[1])
    star[:3] = 1
    for j in range(3):
        near = np.array([0,0,0])
        near[j] = 2
        star[3*np.where((cells==near).all(1))[0][0]+j] = -1
    x = A@star/np.sqrt(6)
    compare(x@x,1)
    for name,V in [('ordered',U),('reverse',U.T),('defect',D)]:
        p = (A[:,0]@V@B[:,0])**2
        g = (x@V@x)**2
        print(name,f'face-edge {p:.10f} other {1-p:.10f} star {g:.10f} other {abs(1-g):.10f}')
        if name=='defect':
            assert g<.99
        else:
            compare(p,1/16 if name=='ordered' else 25/256)
            compare(g,1.)

for lengths in [(3,3,3),(4,4,4),(3,4,5)]:
    spectrum(lengths)
rivals()
