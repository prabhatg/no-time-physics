"""Independent raw-record control for cyclic LAW-0472 term0. No study imports.

From a checkout, pass ../LAW-0472/term0.cert if the frozen input is not
beside this file. --solve additionally searches for a feasible split. The
published split is verified by exact integer arithmetic, independent of LP.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import numpy as np

BASE = Path(__file__).resolve().parent
DIGEST = "e8bd7c63fddfad29a2dca88e577a5bc9bba376fd278bcaf224da4a43e055f8ba"

def source(path):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == DIGEST
    den, *pairs = data.splitlines()[0].split()
    assert int(den) == 40
    flat = np.zeros(1056, dtype=np.int64)
    for pair in pairs:
        i, a = map(int, pair.split(b'='))
        assert 0 <= i < flat.size and flat[i] == 0 and 0 < a <= 40
        flat[i] = a
    raw = flat[:1024].reshape(8,8,4,4)
    q = flat[1024:].reshape(8,4)
    assert np.all(raw.sum((1,3)) == 8*q) and np.all(raw.sum((0,2)) == 8*q)
    # A right shift of the three input bits maps label A to B, B to C, C to A.
    U = np.array([0,4,1,5,2,6,3,7])
    A = np.array([0,2,3,1])
    W = np.zeros_like(raw)
    for _ in range(3):
        W += raw
        raw = raw[np.ix_(U,U,A,A)]
    assert np.all(W.sum((2,3)) == 120)
    assert np.array_equal(W, W.transpose(1,0,3,2))
    assert np.all(W.sum((1,3))[[1,2,4],[1,3,2]] == 8*84)
    return W

def parity(u,v):
    return (u.bit_count() & 1) | ((v.bit_count() & 1)<<1)

def group(j,u,v):
    # j=0,1,2 denotes C,B,A. The first slot is the low bit.
    return parity(u,v) ^ ((u>>j)&1) ^ (((v>>j)&1)<<1)

def solve(W):
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix
    ids = np.argwhere(W > 0)
    n = len(ids)
    H = lil_matrix((n+3*4*4*4*3,n*3), dtype=np.int64)
    for index, (u,v,a,b) in enumerate(ids.tolist()):
        for j in range(3):
            col = 3*index+j
            H[index, col] = 1
            base = n+3*(64*j+16*group(j,u,v)+4*a+b)
            t = parity(u,v)
            if t == 0:
                H[base:base+3,col] = -1
            else:
                H[base+t-1,col] = 1
    d = np.r_[W[W>0], np.zeros(H.shape[0]-n)]
    r = linprog(np.zeros(H.shape[1]), A_eq=H.tocsr(), b_eq=d, method='highs')
    assert r.success
    print('independent LP feasible')

def verify(W, certificate):
    # Three 1024-entry flattened splits, labels C,B,A. Store nonzero cells only.
    D = np.zeros(3072,dtype=np.int64)
    for token in certificate.read_text().split():
        i,t = map(int, token.split('='))
        assert 0 <= i < len(D) and D[i] == 0 and 0 < t <= 120
        D[i] = t
    D = D.reshape(3,8,8,4,4)
    assert np.array_equal(D.sum(0), W)
    h = np.zeros((3,4,4,4,4),dtype=np.int64)
    for j,u,v,a,b in np.argwhere(D>0).tolist():
        h[j,group(j,u,v),a,b,parity(u,v)] += D[j,u,v,a,b]
    assert np.all(h==h[...,0:1])
    assert h[...,0].sum()==16*120
    # Replay raw settings and all possible reference words. Other two
    # sites are i,l. r_i is a uniform two-bit word. At site l, output
    # r_l=r_i XOR x_i XOR x_l XOR c. Then site j draws a matching cell.
    # A seed (j,c,a,b) has prior weight h/(16*120), and the last draw
    # divides by h. Thus every successful path contributes D/(64*120).
    K = [0,6,5,3,3,5,6,0]
    for x,y in np.ndindex(8,8):
        tau = parity(x,y)
        for r,t in np.ndindex(8,8):
            u,v = x^K[r],y^K[t]
            actual = np.zeros((4,4),dtype=np.int64)
            for j in range(3):
                i,l = (j+1)%3,(j+2)%3
                X = [(x>>p&1)+2*(y>>p&1) for p in range(3)]
                R = [(r>>p&1)+2*(t>>p&1) for p in range(3)]
                c = R[i]^R[l]^X[i]^X[l]
                assert group(j,u,v)==c and parity(u,v)==tau
                assert R[j]==R[i]^X[l]^((u>>l&1)+2*(v>>l&1))
                assert np.all(D[j,u,v]<=h[j,c,:,:,tau])
                actual += D[j,u,v]
            assert np.array_equal(actual,W[u,v])
    print('cyclic 70% source cells',np.count_nonzero(W),'split entries',np.count_nonzero(D))
    print('seed weights / 1920 by last lab C B A',*h[...,0].sum((1,2,3)))
    print('raw settings x references x flags matched',64*64*16)

if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('source',nargs='?',type=Path,default=BASE/'term0.cert')
    p.add_argument('--solve',action='store_true')
    a = p.parse_args()
    W = source(a.source)
    if a.solve:
        solve(W)
    verify(W, BASE/'rawcontrol.cert')
