"""Independent deterministic SJ quadrature for concentric 1+1 diamonds."""
import numpy as np
from scipy.linalg import eigh, helmert, null_space, solve_triangular
from scipy.special import xlogy

PI = np.pi


def host(m, L, even):
    M = round(m*L)
    assert M == m*L and (M-m) % 2 == 0
    H = helmert(M, full=True).T
    U = helmert(m, full=True).T
    S = np.sign(np.arange(M)[None, :] - np.arange(M)[:, None])
    T = H.T @ S @ H * (M/4)
    start = (M-m)//2
    R = U.T @ H[start:start+m] * np.sqrt(m/M)
    if even:
        T[0, :] *= np.sqrt(2)
        T[:, 0] *= np.sqrt(2)
        R[0, 1:] *= np.sqrt(2)
    else:
        T, R = T[1:, 1:], R[1:, 1:]
    T = (T-T.T)/2
    vals, B = eigh(-T @ T, driver='evd')
    return T, R, np.sqrt(vals.clip(0)), B


def cut(data, m, L, n, z):
    T, R, s, B = data
    wt = n/m**2
    keep = wt*s >= z*L*np.sqrt(n)/(4*PI)
    h = int(keep.sum())
    assert h > 0 and h % 2 == 0
    B = B[:, keep]
    A = R @ B
    C = wt/2 * (A*s[keep]) @ A.T
    D = wt * A @ (B.T @ T @ B) @ A.T
    D = (D-D.T)/2
    vals, P = eigh(-D @ D, driver='evd')
    P = P[:, vals >= n*(z/(4*PI))**2]
    assert P.shape[1] > 0 and P.shape[1] % 2 == 0
    return h, C, D, P


def flow(data, shift):
    h, C, D, P = data
    rank = P.shape[1]
    if shift:
        # Only the even sector contains the constant.
        P = P @ null_space(P[:1, :])
        assert np.linalg.norm(P[0]) < 1e-10
    V, J = P.T @ C @ P, P.T @ D @ P
    L = np.linalg.cholesky(V)
    Li = solve_triangular(L, np.eye(len(L)), lower=True)
    Y = Li @ J @ Li.T
    d, A = eigh(0.5j*(Y-Y.T), driver='evd')
    good = np.abs(d) >= 1e-8
    assert (~good).sum() == shift and np.abs(d).max() <= 2+1e-9
    b = np.maximum(0, 1/d[d >= 1e-8] - .5)
    entropy = (xlogy(b+1, b+1)-xlogy(b, b)).sum()
    freq = np.zeros_like(d)
    freq[good] = np.sign(d[good])*np.log1p(
        1/np.maximum(1e-10, 1/np.abs(d[good])-.5))
    G = L @ ((-1j*A*freq) @ A.conj().T).real @ Li
    assert np.linalg.norm(G @ V + V @ G.T) < 1e-8*np.linalg.norm(V)
    return P @ G @ P.T, np.array([
        h, rank, len(b), int((b < 1e-10).sum()), entropy])


def grid(m):
    a = (2*np.arange(m)+1)/m-1
    u, v = np.meshgrid(a, a, indexing='ij')
    t, x = (u+v)/2, (u-v)/2
    U = helmert(m, full=True).T
    W = np.column_stack([a/2, a*a/2, a**3/2])
    even = np.sqrt(2*m)*(U.T @ W)
    even[0, :] *= np.sqrt(2)
    odd = np.sqrt(2*m)*(U[:, 1:].T @ (a*a/4))
    mask = (np.abs(t)+np.abs(x)) < .8
    t, x = t[mask], x[mask]
    f1 = np.column_stack([np.ones(len(t)), x*x, t*t])
    f2 = np.column_stack([np.ones(len(t)), x, x**3, x*t*t])
    f3 = np.column_stack([np.ones(len(t)), t, t**3, t*x*x])
    targets = np.array([1-x*x-t*t, x*(1-x*x-3*t*t), t*(1-t*t-3*x*x)])
    y4goal = (3*PI/2)*((1-u**2)*u**2+(1-v**2)*v**2)[mask]
    def relative(pred, centered):
        def mag(a):
            a = a - a.mean(axis=1, keepdims=True) if centered else a
            return np.linalg.norm(a, axis=1)
        return mag(pred-targets) / mag(targets)
    def fit(E, O):
        w = E @ even
        w[0, :] /= np.sqrt(2)
        e = U @ w / np.sqrt(2*m)
        o = U[:, 1:] @ (O @ odd) / np.sqrt(2*m)
        y1, y3, y4 = (e[:, None]+e[None, :])[mask].T
        y2 = (o[:, None]-o[None, :])[mask]
        pred = np.array([y1, y2, y3/2])/PI
        coef = [np.linalg.lstsq(X, y, rcond=None)[0]
                for X, y in zip([f1, f2, f3], pred)]
        err = y4-y4goal
        cubic = np.linalg.norm(err-err.mean())/np.linalg.norm(y4goal-y4goal.mean())
        return np.concatenate([*coef, relative(pred, True), relative(pred, False), [cubic]])
    return fit


def self_test():
    # Explicit tensor action and restriction for a small diamond.
    m, M = 8, 12
    def basis(k):
        U = helmert(k, full=True).T
        y = np.repeat(U[:, 1:]/np.sqrt(2*k), k, axis=0)
        w = np.tile(U[:, 1:]/np.sqrt(2*k), (k, 1))
        return np.column_stack([np.ones(k*k)/k, y+w, y-w])
    B, b = basis(M), basis(m)
    S = np.sign(np.arange(M)[None, :] - np.arange(M)[:, None])
    J = np.ones_like(S)
    D = (np.kron(S, J)+np.kron(J, S))/4
    A = B.reshape(M, M, -1)[2:-2, 2:-2].reshape(m*m, -1)
    for even, subh, subi in [(True, slice(M), slice(m)),
                             (False, slice(M, None), slice(m, None))]:
        T, R, _, _ = host(m, M/m, even)
        assert np.max(np.abs(B[:, subh] @ T - D @ B[:, subh])) < 1e-12
        assert np.max(np.abs(b[:, subi] @ R - A[:, subh])) < 1e-12


if __name__ == '__main__':
    self_test()
    for m in [64, 128, 256]:
        fit = grid(m)
        for L in [1.5, 2, 3]:
            even, odd = host(m, L, True), host(m, L, False)
            for n in [512, 1024]:
                for z in [1, 1.4]:
                    O, so = flow(cut(odd, m, L, n, z), False)
                    ev = cut(even, m, L, n, z)
                    for shift in [0, 1]:
                        E, se = flow(ev, shift)
                        result = [m, L, n, z, shift, *(se+so), *fit(E, O)]
                        print(' '.join('%.12g'%x for x in result))
