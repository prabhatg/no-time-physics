"""Exact mixed cubic checks in the LAW-0146 basis.

Run at the parent LAW-0146 checkout with PYTHONPATH=. python physics/fterms.py.
The only shared computations are the original ambient and cup modules.
"""
from fractions import Fraction
from ambient import Model, compute, char, add, sign, G
from cup import closed
from sympy import Matrix


def varying_differential(row, powers):
    """Derivative in one equation coefficient, including its Euler-compatible Jacobian."""
    result = Model((0, 0, 0, 0))
    result.D = []
    result.eq = {1 << (row - 10): [(powers, 1)]}
    divisor = 1 if row == 12 else 3
    for index, power in enumerate(powers):
        if power:
            exponent = list(powers)
            exponent[index] -= 1
            result.D.append((index + 2, row, 0, tuple(exponent), Fraction(power, divisor)))
    return result


def dual_vector(cochain):
    """Precompute the complementary exterior, chart and Laurent entries of the residue."""
    result = {}
    for (src, dst, mask, x, a, b), value in cochain.items():
        if a & (a + 1) or b & (b + 1):
            continue
        right_a = 16 - (1 << (a.bit_length() - 1))
        right_b = 16 - (1 << (b.bit_length() - 1))
        other = mask ^ 7
        degree = G[dst][0] - G[src][0] - mask.bit_count()
        total = G[dst][0] + (b.bit_count() - 1) * (right_a.bit_count() - 1)
        total += degree * (right_a.bit_count() + right_b.bit_count() - 2 + other.bit_count())
        total += sum((mask & (bit - 1)).bit_count() for bit in (1, 2, 4) if other & bit)
        key = dst, src, other, tuple(-1 - n for n in x), right_a, right_b
        result[key] = sign(total) * value
    return result


def evaluate(f, supports):
    model = Model(f)
    shape, _ = compute(model, False)
    end, _ = compute(model, True)
    reps = []
    for u, cohomology in end[1].items():
        if char(u) == 0:
            rep = {}
            for term, coeff in cohomology.items():
                add(rep, model.transfer(term, True), coeff)
            closed(model, rep)
            reps.append(rep)
    duals = [dual_vector(x) for x in reps]
    matrices = []
    for (_, row, _, powers), cohomology in shape[1].items():
        if char((-1, row, 0, powers)):
            continue
        assert cohomology == {(-1, row, 0, powers): 1}
        derivative = varying_differential(row, powers)
        columns = []
        for rep in reps:
            image = derivative.delta(rep)
            closed(model, image)
            columns.append([sum(val * image.get(k, 0) for k, val in dual.items())
                            for dual in duals])
        pairing = Matrix(columns).T
        assert pairing == pairing.T
        i = len(matrices)
        print('shape', i, 'row', row, powers, 'rank', pairing.rank(),
              'entries', [(a,b,v) for (a,b),v in pairing.todok().items() if a<=b])
        matrices.append(pairing)
    assert len(matrices) == 9
    for branch in supports:
        coeff = Matrix([int(i in branch) for i in range(len(reps))])
        hessian = Matrix.hstack(*(p * coeff for p in matrices))
        gradients = (coeff.T * hessian) / 2
        print('branch', branch, 'F_z / t^2', list(gradients), 'mixed rank', hessian.rank(),
              'active columns', [j for j in range(9) if hessian[:,j].norm() != 0],
              'restriction ranks', [p.extract(branch,branch).rank() for p in matrices])
    print('common radical', len(reps) - Matrix.vstack(*matrices).rank())


if __name__ == '__main__':
    evaluate((0,1,1,1), [[16], [12,13,16,17], [18,19,22,23]])
    evaluate((1,1,1,0), [[12,13,15,16], [17,18,20,21]])
