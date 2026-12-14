"""Independent rational calculation of linear bundle directions and charged ranks.

Run with python second.py. Only SymPy and the standard library are needed.
Coordinates comprise four x followed by four y. The chart factors are ordered
y before x. The differential on the free resolution precedes the chart degree.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from typing import NamedTuple

from sympy import Matrix, zeros

ZERO = (0,) * 8
FULL = (0, 1, 2, 3)
SUPPORTS = [s for n in range(4) for s in combinations(range(3), n)]


def variable(i, power=1):
    return ZERO[:i] + (power,) + ZERO[i+1:]


def plus(a, b):
    return tuple(map(int.__add__, a, b))


def parity(n):
    return -1 if n % 2 else 1


# Node order: normals F, Q, P, eight middle columns, Euler x and Euler y.
# Entry 13 is a source with zero differential to represent ordinary sections.
DEGREES = (1, 1, 1) + (0,) * 8 + (-1, -1, 0)
TWISTS = ((1, 1), (0, 3), (3, 0)) + ((1, 0),)*4 + ((0, 1),)*4 + ((0, 0),)*3
WEIGHTS = (ZERO,)*3 + tuple(variable(i) for i in range(8)) + (ZERO,)*3


class Cell(NamedTuple):
    dest: int
    source: int
    wedge: tuple
    power: tuple

    def degree(self):
        return DEGREES[self.dest] - DEGREES[self.source] - len(self.wedge)

    def phase(self):
        e = tuple(z - d + s for z, d, s in zip(
            self.power, WEIGHTS[self.dest], WEIGHTS[self.source]))
        return tuple((i - j) % 3 for i, j in zip(e[:4], e[4:]))

    def total(self):
        return self.degree() + 3 * (int(self.power[0] < 0) + int(self.power[4] < 0))


def character(phase):
    return (phase[2] - phase[3]) % 3


def homogeneous(amount, length=4):
    if length == 1:
        yield (amount,)
    else:
        for head in range(amount+1):
            for tail in homogeneous(amount-head, length-1):
                yield (head,) + tail


@lru_cache(None)
def survivors(d):
    if d >= 0:
        return list(homogeneous(d))
    return [tuple(-1-v for v in x) for x in homogeneous(-4-d)]


def blocks(end):
    table = defaultdict(lambda: defaultdict(list))
    for target, source, form in product(range(13), range(13) if end else [13], SUPPORTS):
        dx, dy = (TWISTS[target][i] - TWISTS[source][i] -
                  sum(TWISTS[g][i] for g in form) for i in range(2))
        for x, y in product(survivors(dx), survivors(dy)):
            cell = Cell(target, source, form, x+y)
            table[cell.phase()][cell.total()].append(cell)
    return table


@lru_cache(None)
def exterior(left, right):
    if set(left).intersection(right):
        return (), 0
    swaps = sum(i > j for i in left for j in right)
    return tuple(sorted(left+right)), parity(swaps)


def equations(f):
    polynomials = [[], [], []]
    arrows = []
    for i, weight in enumerate(f):
        if weight:
            polynomials[0].append((plus(variable(i), variable(i+4)), weight))
            arrows.extend([(i+3, 0, (), variable(i+4), weight),
                           (i+7, 0, (), variable(i), weight)])
    for i in range(8):
        block = i // 4
        cubic = 2 - block
        polynomials[cubic].append((variable(i, 3), 1))
        arrows.append((11+block, 3+i, (), variable(i), 1))
        arrows.append((3+i, cubic, (), variable(i, 2), 3))
    # Euler's identity gives the terms cancelled by the Koszul homotopies.
    for block in range(2):
        arrows.append((11+block, 0, (0,), ZERO, -1))
        arrows.append((11+block, 2-block, (2-block,), ZERO, -3))
    return polynomials, arrows


@lru_cache(None)
def simplex(face, powers):
    """Return projection to a survivor, contracting face and contraction sign.

    An empty tuple represents the sum of the four vertices (constant section).
    """
    if not face:
        return True, (), 0
    if max(powers) < 0:
        assert face == FULL
        return True, (), 0
    pivot = max(j for j in FULL if powers[j] >= 0)
    if pivot not in face:
        return False, (), 0
    if len(face) == 1:
        return min(powers) >= 0, (), 0
    pos = face.index(pivot)
    return False, face[:pos]+face[pos+1:], parity(pos)


def initial(cell):
    return (FULL if cell.power[4] < 0 else (), FULL if cell.power[0] < 0 else ())


def accumulate(total, key, scalar):
    if scalar:
        total[key] = total.get(key, 0) + scalar
        if not total[key]:
            del total[key]


class Calculation:
    def __init__(self, f):
        self.polynomials, self.arrows = equations(f)
        self.template = lru_cache(None)(self.template)
        self.paths = lru_cache(None)(self.paths)

    def template(self, dest, source, wedge):
        """Differential computed on a unit matrix over the exterior algebra."""
        terms = []
        grade = DEGREES[dest] - DEGREES[source] - len(wedge)
        for position, equation in enumerate(wedge):
            rest = wedge[:position]+wedge[position+1:]
            for x, c in self.polynomials[equation]:
                terms.append((dest, source, rest, x, c * parity(position)))
        for a, b, form, monomial, coefficient in self.arrows:
            if a == dest:
                w, sign = exterior(wedge, form)
                if sign:
                    terms.append((b, source, w, monomial, coefficient * sign * parity(len(wedge))))
            if b == source:
                w, sign = exterior(form, wedge)
                if sign:
                    dual = -parity(grade * (1 + len(form)))
                    terms.append((dest, a, w, monomial, coefficient * sign * dual))
        return terms

    def steps(self, cell, section):
        for a, b, w, p, coeff in self.template(*cell[:3]):
            yield Cell(a, b, w, plus(p, cell.power)), coeff
        if section is not None and section.dest == cell.source:
            # Off-diagonal block of the cone. This sign anti-commutes with d.
            yield Cell(cell.dest, 13, cell.wedge, plus(section.power, cell.power)), parity(cell.degree())

    def paths(self, cell, faces, section=None):
        """Sum elimination paths. For a section keep only paths crossing the cone."""
        if section is not None and cell.source != section.dest:
            return {}
        answer = {}
        yface, xface = faces
        for nxt, value in self.steps(cell, section):
            cross = None if nxt.source == 13 else section
            py, reduced_y, sy = simplex(yface, nxt.power[4:])
            px, reduced_x, sx = simplex(xface, nxt.power[:4])
            if py and px and cross is None:
                accumulate(answer, nxt, value)
            if sy:
                faces2 = (reduced_y, xface)
                factor = sy
            elif py and sx:
                faces2 = (FULL if max(nxt.power[4:]) < 0 else (), reduced_x)
                factor = sx * parity(max(0, len(yface)-1))
            else:
                continue
            step = -value * parity(nxt.degree()) * factor
            for end, count in self.paths(nxt, faces2, cross).items():
                accumulate(answer, end, step * count)
        return answer


def matrix(calc, domain, codomain, section=None):
    location = {c: j for j, c in enumerate(codomain)}
    mat = zeros(len(codomain), len(domain))
    for column, cell in enumerate(domain):
        for target, value in calc.paths(cell, initial(cell), section).items():
            mat[location[target], column] = value
    return mat


def linear_basis(calc, by_degree, neutral):
    """Dense exact homogeneous phase blocks, reduced with SymPy over Q."""
    before, middle, after = (by_degree.get(k, []) for k in (0, 1, 2))
    first = matrix(calc, before, middle)
    second = matrix(calc, middle, after)
    assert (second * first).is_zero_matrix
    if neutral:
        candidates = second.nullspace()
    else:
        # Polynomial normal sections are global cycles and suffice here.
        candidates = [Matrix.eye(len(middle))[:, j] for j, cell in enumerate(middle)
                      if cell.dest < 3 and not cell.wedge]
        assert all((second * v).is_zero_matrix for v in candidates)
    combined = first.row_join(Matrix.hstack(*candidates)) if candidates else first
    _, pivots = combined.rref()
    chosen = [candidates[j-first.cols] for j in pivots if j >= first.cols]
    assert len(chosen) == first.rows - first.rank() - second.rank()
    return chosen, second


def test(diagonal):
    calc = Calculation(tuple(map(int, diagonal)))
    end, sections = blocks(True), blocks(False)
    neutral = []
    counts = [0, 0, 0]
    diagnostic = {}
    for phase, entries in end.items():
        reps, d = linear_basis(calc, entries, True)
        counts[character(phase)] += len(reps)
        if phase in [(1,1,2,2), (2,2,1,1)]:
            diagnostic[''.join(map(str, phase))] = (d.cols, d.rank(), len(reps))
        if not character(phase):
            for v in reps:
                neutral.append({c:z for c,z in zip(entries[1],v) if z})
    print(diagonal, 'H1 End by character', counts, 'phase (columns, outgoing rank, H1)', diagnostic, flush=True)
    # Rows of a left nullspace provide coordinates on H2 since H3(T)=0
    # already on the list of surviving cells.
    charged = defaultdict(list)
    outputs = defaultdict(list)
    project = {}
    for phase, entries in sections.items():
        assert max(entries) <= 2
        inputs, d = linear_basis(calc, entries, False)
        for vec in inputs:
            charged[character(phase)].append(entries[1][list(vec).index(1)])
        for dual in d.T.nullspace():
            row = len(outputs[character(phase)])
            outputs[character(phase)].append(dual)
            for key, value in zip(entries[2], dual):
                if value:
                    project.setdefault(key, []).append((row, value))

    for k in (0, 2, 1):
        nrow, ncol = len(outputs[k]), len(charged[k])
        family = []
        for v in neutral:
            m = zeros(nrow, ncol)
            for j, section in enumerate(charged[k]):
                for cell, z in v.items():
                    for out, c in calc.paths(cell, initial(cell), section).items():
                        assert character(out.phase()) == k
                        for row, val in project.get(out, []):
                            m[row, j] += c * val * z
            family.append(m)
        horizontal = Matrix.hstack(*family).rank()
        vertical = Matrix.vstack(*family).rank()
        bound = min(horizontal, vertical)
        witness = sum(((j+1)*m for j,m in enumerate(family)), zeros(nrow,ncol))
        assert witness.rank() == bound
        print('  character', k, 'copies', ncol, 'conjugates', nrow,
              'max rank', bound, 'row/column span', vertical, horizontal, flush=True)


if __name__ == '__main__':
    for f in ('1111', '2211', '0111', '1110'):
        test(f)
