"""PROBE-0033 · small linear algebra and quantiles, pure Python.  No physics here; shared by predictor and evaluator."""
import math, statistics


def eigh(M):
    """Eigenvalues (descending) and eigenvectors (columns as lists) of a symmetric matrix, by cyclic Jacobi rotations."""
    n = len(M); A = [list(map(float, r)) for r in M]; V = [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(60):
        off = sum(A[i][j] ** 2 for i in range(n) for j in range(i + 1, n))
        if off < 1e-22 * (1e-300 + sum(A[i][i] ** 2 for i in range(n))): break
        for p in range(n):
            for q in range(p + 1, n):
                if A[p][q] == 0.0: continue
                th = 0.5 * math.atan2(2 * A[p][q], A[q][q] - A[p][p]); c, s = math.cos(th), math.sin(th)
                for k in range(n): A[k][p], A[k][q] = c * A[k][p] - s * A[k][q], s * A[k][p] + c * A[k][q]
                for k in range(n): A[p][k], A[q][k] = c * A[p][k] - s * A[q][k], s * A[p][k] + c * A[q][k]
                for k in range(n): V[k][p], V[k][q] = c * V[k][p] - s * V[k][q], s * V[k][p] + c * V[k][q]
    order = sorted(range(n), key=lambda i: -A[i][i]); return [A[i][i] for i in order], [[V[k][i] for k in range(n)] for i in order]


def solve(A, b):
    """Solve A x = b for square A (list of rows) by Gaussian elimination with partial pivoting; b may be a list of vectors (matrix)."""
    n = len(A); multi = isinstance(b[0], list); B = [list(r) for r in b] if multi else [[v] for v in b]; M = [list(map(float, A[i])) + list(map(float, B[i])) for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        if abs(M[p][i]) < 1e-300: raise ZeroDivisionError("singular")
        M[i], M[p] = M[p], M[i]; piv = M[i][i]; M[i] = [v / piv for v in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0.0:
                f = M[r][i]; M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    X = [row[n:] for row in M]; return X if multi else [r[0] for r in X]


def matmul(A, B): return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]
def transpose(A): return [list(r) for r in zip(*A)]


def helmert(n):
    """(n-1) x n matrix with orthonormal rows, each orthogonal to the vector of ones."""
    H = []
    for i in range(1, n):
        f = 1.0 / math.sqrt(i * (i + 1)); H.append([f] * i + [-i * f] + [0.0] * (n - i - 1))
    return H


def inv_sqrt_sym(M, floor=1e-14):
    """Inverse square root of a symmetric positive matrix; also returns its condition number."""
    w, V = eigh(M); wmax = max(w); n = len(M); w = [max(x, floor * wmax) for x in w]
    R = [[sum(V[k][i] * V[k][j] / math.sqrt(w[k]) for k in range(n)) for j in range(n)] for i in range(n)]; return R, wmax / min(w)


def chi2_quantile(p, dof):
    """Wilson-Hilferty approximation to the chi-square quantile."""
    z = statistics.NormalDist().inv_cdf(p); a = 2.0 / (9.0 * dof); return dof * max(0.0, 1 - a + z * math.sqrt(a)) ** 3


def z_two_sided(alpha): return statistics.NormalDist().inv_cdf(1 - alpha / 2)


def f_quantile(p, d1, d2):
    """Paulson's normal approximation to the quantile of the F distribution with (d1, d2) degrees of freedom."""
    z = statistics.NormalDist().inv_cdf(p); a = 2.0 / (9.0 * d1); b = 2.0 / (9.0 * max(d2, 1.0)); den = (1 - b) ** 2 - z * z * b
    if den <= 0: return float("inf")
    num = (1 - a) * (1 - b) + z * math.sqrt(max(0.0, (1 - b) ** 2 * a + (1 - a) ** 2 * b - z * z * a * b)); return max(0.0, num / den) ** 3
