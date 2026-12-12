"""Small exact matrices for the reference and the standalone audit."""

from fractions import Fraction as F


def solve(matrix, rhs):
    """Gauss-Jordan with exact pivoting, for one or more right-hand sides."""
    rows = [[*map(F, row), *map(F, value)] for row, value in zip(matrix, rhs, strict=True)]
    n = len(rows)
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = rows[i][i]
        rows[i] = [v / scale for v in rows[i]]
        for j, row in enumerate(rows):
            if j != i and row[i]:
                factor = row[i]
                rows[j] = [a - factor*b for a, b in zip(row, rows[i], strict=True)]
    return [row[n:] for row in rows]


def solve_vector(matrix, rhs):
    return [value[0] for value in solve(matrix, [[v] for v in rhs])]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def diag(entries):
    return [[entry if i == j else F(0) for j in range(len(entries))]
            for i, entry in enumerate(entries)]


def transpose(matrix):
    return list(zip(*matrix, strict=True))


def multiply(a,b):
    columns = transpose(b)
    return [[sum(x*y for x,y in zip(row,col,strict=True) if x and y)
             for col in columns] for row in a]


def add(a,b,scale=1):
    return [[x+scale*y for x,y in zip(row,other,strict=True)]
            for row,other in zip(a,b,strict=True)]


def chain_laplacian(springs):
    n = len(springs)+1
    values = [[F(0) for _ in range(n)] for _ in range(n)]
    for i,k in enumerate(springs):
        values[i][i] += k
        values[i+1][i+1] += k
        values[i][i+1] -= k
        values[i+1][i] -= k
    return values
