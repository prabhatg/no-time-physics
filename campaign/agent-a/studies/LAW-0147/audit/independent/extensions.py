"""Exact charged cohomology for a whole family of square-zero extensions."""
from collections import defaultdict

from sympy import Matrix, symbols, zeros

from second import Calculation, blocks, character, initial, linear_basis, matrix


# P or Q normal, four coordinates, and the matching Euler node.
X = {2, 3, 4, 5, 6, 11}
Y = {1, 7, 8, 9, 10, 12}


def restrict(entries, domain, target):
    return {j: [c for c in basis if c.source in domain and c.dest in target]
            for j, basis in entries.items()}


def extension(diagonal, domain, codomain):
    calc = Calculation(tuple(map(int, diagonal)))
    # Pass to the associated graded. Only arrows from domain into F disappear.
    calc.arrows = [a for a in calc.arrows if not (a[0] in domain and a[1] in codomain)]
    operators = []
    for phase, basis in blocks(True).items():
        if character(phase):
            continue
        entries = restrict(basis, domain, codomain)
        reps, _ = linear_basis(calc, entries, True)
        for v in reps:
            operators.append({c:z for c,z in zip(entries[1],v) if z})
    # The source is the pulled-back cubic-surface tangent bundle. The target
    # is the cone of the other cubic-surface tangent mapping to the F normal.
    source = defaultdict(list)
    target = defaultdict(list)
    dual = {}
    dimensions = defaultdict(lambda: [0,0,0,0])
    for phase, basis in blocks(False).items():
        k = character(phase)
        for name, part in [('A', domain), ('B', codomain)]:
            entries = restrict(basis, {13}, part)
            inputs, d = linear_basis(calc, entries, False)
            incoming = matrix(calc, entries.get(-1, []), entries.get(0, []))
            outgoing = matrix(calc, entries.get(0, []), entries.get(1, []))
            assert incoming.rank() == incoming.cols
            assert (outgoing*incoming).is_zero_matrix
            assert max(entries) <= 2
            dim = dimensions[name,k]
            dim[0] += incoming.rows-incoming.rank()-outgoing.rank()
            dim[1] += len(inputs)
            dim[2] += d.rows-d.rank()
            if name == 'A':
                for v in inputs:
                    source[k].append(entries[1][list(v).index(1)])
            else:
                for v in d.T.nullspace():
                    row = len(target[k])
                    target[k].append(v)
                    for c, z in zip(entries[2], v):
                        if z:
                            dual.setdefault(c, []).append((row, z))

    label = 'X to (Y,F)' if domain == X else 'Y to (X,F)'
    print(diagonal, label, 'invariant extension space', len(operators))
    coefficients = symbols('u1:' + str(len(operators)+1))
    print('  phases', [''.join(map(str, next(iter(op)).phase())) for op in operators])
    for k in (0, 2, 1):
        left, right = dimensions['A',k], dimensions['B',k]
        assert left[0] == right[0] == 0
        assert left[1] + right[1] == (9 if k == 0 else 7)
        assert left[2] + right[2] == (6 if k == 0 else 4)
        nrow, ncol = len(target[k]), len(source[k])
        family = []
        for v in operators:
            m = zeros(nrow, ncol)
            for j, section in enumerate(source[k]):
                for cell, z in v.items():
                    for out, c in calc.paths(cell, initial(cell), section).items():
                        assert character(out.phase()) == k
                        for row, val in dual.get(out, []):
                            m[row,j] += c * val * z
            family.append(m)
        max_rank = min(Matrix.hstack(*family).rank(), Matrix.vstack(*family).rank())
        combined = sum(((j+1)*m for j,m in enumerate(family)), zeros(nrow,ncol))
        assert combined.rank() == max_rank
        symbolic = sum((z*m for z, m in zip(coefficients, family)), zeros(nrow, ncol))
        print('   k', k, 'h(A)', left, 'h(B)', right, 'max', max_rank,
              'individual', [m.rank() for m in family],
              'light', (left[1]+right[1]-max_rank, left[2]+right[2]-max_rank))
        print('    connecting block', symbolic.tolist())


if __name__ == '__main__':
    for diagonal in ('1111', '2211', '0111', '1110'):
        extension(diagonal, X, Y | {0})
        extension(diagonal, Y, X | {0})
