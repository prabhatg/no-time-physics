"""LAW-0488 finite cases as SMT-LIB through the Z3 C API. SAT cases pin their witness."""
import ctypes as c
import sys
from itertools import product
from math import comb

z = c.CDLL('libz3.so.4')


def api(name, ret, *arg):
    f = getattr(z, 'Z3_' + name)
    f.restype, f.argtypes = ret, arg
    return f


P, S = c.c_void_p, c.c_char_p
if '--version' in sys.argv:
    print(api('get_full_version', S)().decode())
    raise SystemExit
ctx = api('mk_context', P, P)(api('mk_config', P)())
run = api('eval_smtlib2_string', S, P, S)
SHOW = '--queries' in sys.argv
counts = {'sat': 0, 'unsat': 0}


def case(label, names, body, expected='unsat', sort='Real'):
    q = '(reset) (set-option :timeout 60000) '
    q += ''.join(f'(declare-const {n} {sort})' for n in names.split())
    q += f'(assert (and {body})) (check-sat)'
    if SHOW:
        print('; ' + label + '\n' + q)
    r = run(ctx, q.encode()).decode().strip()
    assert r == expected, (label, r)
    counts[r] += 1
    if not SHOW:
        print(label, r)


def add(*t):
    return '(+ ' + ' '.join(t) + ')' if len(t) > 1 else t[0]


def mul(*t):
    return '(* ' + ' '.join(t) + ')'


def neg(t):
    return f'(- {t})'


def matmul(x, y):
    n = len(x)
    return [[add(*[mul(x[i][k], y[k][j]) for k in range(n)]) for j in range(n)] for i in range(n)]


def differ(x, y):
    return '(or ' + ' '.join(f'(distinct {a} {b})' for r, s in zip(x, y) for a, b in zip(r, s)) + ')'


def same(x, y):
    return ' '.join(f'(= {a} {b})' for r, s in zip(x, y) for a, b in zip(r, s))


ONE2 = [['1', '0'], ['0', '1']]

# 1. One-qubit record. h is 1/sqrt(2). A is Z, B is the Hadamard reflection.
H = '(> h 0) (= (* 2 h h) 1)'
TA = [['1', '0'], ['0', '(- 1)']]
TB = [['h', 'h'], ['h', '(- h)']]


def apply(m, v):
    return [add(mul(m[0][0], v[0]), mul(m[0][1], v[1])), add(mul(m[1][0], v[0]), mul(m[1][1], v[1]))]


def step(s, e):
    x, y, m = s
    return (x ^ 1, y, m ^ y) if e == 'A' else (x, y ^ 1, m)


# Register ray attached to each controller state: it depends on the B parity and the order bit.
RAY = {(0, 0): ['1', '0'], (0, 1): ['0', '1'], (1, 0): ['h', 'h'], (1, 1): ['h', '(- h)']}
for s in product(range(2), repeat=3):
    for e, m in (('A', TA), ('B', TB)):
        t = step(s, e)
        out, want = apply(m, RAY[s[1:]]), RAY[t[1:]]
        plus = f'(and (= {out[0]} {want[0]}) (= {out[1]} {want[1]}))'
        minus = f'(and (= {out[0]} {neg(want[0])}) (= {out[1]} {neg(want[1])}))'
        case(f'register-step-{"".join(map(str, s))}-{e}', 'h', f'{H} (not (or {plus} {minus}))')
case('register-A-involution', 'h', f'{H} {differ(matmul(TA, TA), ONE2)}')
case('register-B-involution', 'h', f'{H} {differ(matmul(TB, TB), ONE2)}')
BA = matmul(TB, TA)
BA2 = matmul(BA, BA)
BA4 = matmul(BA2, BA2)
case('register-quarter-turn', 'h', f'{H} {differ(BA2, [["0", "(- 1)"], ["1", "0"]])}')
case('register-full-word-minus-one', 'h', f'{H} {differ(BA4, [["(- 1)", "0"], ["0", "(- 1)"]])}')
case('register-updates-do-not-commute', 'h', f'{H} {same(matmul(TA, TB), matmul(TB, TA))}')
case('register-commutator-not-central', 'h', f'{H} {same(matmul(BA2, TA), matmul(TA, BA2))}')
abab = apply(TB, apply(TA, apply(TB, apply(TA, ['1', '0']))))
aabb = apply(TB, apply(TB, apply(TA, apply(TA, ['1', '0']))))
case('register-ABAB-reads-one', 'h', f'{H} (= {abab[0]} 0) (= {abab[1]} 1) (= {aabb[0]} 1) (= {aabb[1]} 0) (= (* 4 h h h h) 1)', 'sat')
case('register-ABAB-never-zero', 'h', f'{H} (or (distinct {abab[0]} 0) (distinct {abab[1]} 1))')
case('register-AABB-never-one', 'h', f'{H} (or (distinct {aabb[0]} 1) (distinct {aabb[1]} 0))')

# 2. A two-level system that obeys the interaction algebra cannot hold a visible sign.
# Complex entries as pairs. s = diag(1, -1) is the only non-scalar involution up to basis.
names = ' '.join(f'{m}{i}{j}{p}' for m in 'ab' for i in '01' for j in '01' for p in 'ri')


def cm(m):
    return [[(f'{m}{i}{j}r', f'{m}{i}{j}i') for j in '01'] for i in '01']


def cmul(x, y):
    return (add(mul(x[0], y[0]), neg(mul(x[1], y[1]))), add(mul(x[0], y[1]), mul(x[1], y[0])))


def cadd(x, y):
    return (add(x[0], y[0]), add(x[1], y[1]))


def cmat(x, y):
    return [[cadd(cmul(x[i][0], y[0][j]), cmul(x[i][1], y[1][j])) for j in range(2)] for i in range(2)]


def ceq(x, y):
    return ' '.join(f'(= {a[0]} {b[0]}) (= {a[1]} {b[1]})' for r, s in zip(x, y) for a, b in zip(r, s))


CA, CB = cm('a'), cm('b')
SG = [[('1', '0'), ('0', '0')], [('0', '0'), ('(- 1)', '0')]]
CI = [[('1', '0'), ('0', '0')], [('0', '0'), ('1', '0')]]
algebra = ' '.join([ceq(cmat(CA, SG), cmat(SG, CA)), ceq(cmat(CB, SG), cmat(SG, CB)),
                    ceq(cmat(CA, CA), CI), ceq(cmat(CB, CB), CI),
                    ceq(cmat(CB, CA), cmat(SG, cmat(CA, CB)))])
case('two-level-algebra-with-visible-sign', names, algebra)
# Three levels suffice inside the algebra: a doublet plus a reference level.
A3 = [['0', '1', '0'], ['1', '0', '0'], ['0', '0', '1']]
B3 = [['1', '0', '0'], ['0', '(- 1)', '0'], ['0', '0', '1']]
S3 = [['(- 1)', '0', '0'], ['0', '(- 1)', '0'], ['0', '0', '1']]
ONE3 = [['1', '0', '0'], ['0', '1', '0'], ['0', '0', '1']]
case('three-level-algebra-witness', 'h',
     f'{same(matmul(A3, A3), ONE3)} {same(matmul(B3, B3), ONE3)} {same(matmul(B3, A3), matmul(S3, matmul(A3, B3)))} '
     f'{same(matmul(S3, A3), matmul(A3, S3))} {same(matmul(S3, B3), matmul(B3, S3))} (= h 0)', 'sat')

# 3. Classical records. Functions on k states as integer tables.
def table(prefix, k):
    f = f'{prefix}{k - 1}'
    for i in range(k - 2, -1, -1):
        f = f'(ite (= x {i}) {prefix}{i} {f})'
    return f'(define-fun {prefix} ((x Int)) Int {f})'


def classical(label, k, pins, expected, maxlen):
    q = '(reset) (set-option :timeout 60000) '
    vs = [f'{p}{i}' for p in 'ab' for i in range(k)] + ['s', 'm']
    q += ''.join(f'(declare-const {v} Int)' for v in vs)
    q += table('a', k) + table('b', k)
    terms = [f'(<= 0 {v} {k - 1})' for v in vs] + ['(distinct s m)'] + pins
    for n in range(2, maxlen + 1, 2):
        for w in product('AB', repeat=n):
            if w.count('A') % 2 or w.count('B') % 2:
                continue
            st, r = (0, 0, 0), 's'
            for e in w:
                st, r = step(st, e), f'({e.lower()} {r})'
            terms.append(f'(= {r} {"m" if st[2] else "s"})')
    q += '(assert (and ' + ' '.join(terms) + ')) (check-sat)'
    if SHOW:
        print('; ' + label + '\n' + q)
    r = run(ctx, q.encode()).decode().strip()
    assert r == expected, (label, r)
    counts[r] += 1
    if not SHOW:
        print(label, r)


classical('classical-two-states', 2, [], 'unsat', 4)
classical('classical-three-states', 3, [], 'unsat', 4)
pin = [f'(= a{i} {v})' for i, v in enumerate((0, 1, 3, 2))] + [f'(= b{i} {v})' for i, v in enumerate((2, 3, 0, 1))] + ['(= s 0)', '(= m 1)']
classical('classical-four-states-witness', 4, pin, 'sat', 8)

# 4. Commuting updates cannot separate ABAB from the even words with the same counts.
aff = '(= (+ (* p v) q) (+ (* u q) v))'


def affine(w, r='r'):
    for e in w:
        r = f'(+ (* p {r}) q)' if e == 'A' else f'(+ (* u {r}) v)'
    return r


for w in ('AABB', 'ABBA', 'BAAB', 'BBAA', 'BABA'):
    case(f'commuting-affine-ABAB-{w}', 'p q u v r', f'{aff} (distinct {affine("ABAB")} {affine(w)})')
case('noncommuting-affine-separates', 'p q u v r',
     f'(= p 2) (= q 0) (= u 1) (= v 1) (= r 5) (distinct {affine("ABAB")} {affine("AABB")})', 'sat')
M, N = [['a', 'b'], ['c', 'd']], [['e', 'f'], ['g', 'i']]
MN = matmul(M, N)
case('commuting-matrices-ABAB-AABB', 'a b c d e f g i',
     f'{same(MN, matmul(N, M))} {differ(matmul(MN, MN), matmul(matmul(M, M), matmul(N, N)))}')

# 5. Two-branch emission ceiling.
eff = '(<= 0 a 1) (<= 0 b 1) (<= (* x x) (* a b)) (<= (* x x) (* (- 1 a) (- 1 b)))'
case('effect-corner', 'a b x', f'{eff} (> (* 4 x x) 1)')
case('effect-corner-attained', 'a b x', f'{eff} (= a (/ 1 2)) (= b (/ 1 2)) (= x (/ 1 2)) (= (* 4 x x) 1)', 'sat')
case('emission-ceiling', 'a b x p u w',
     f'{eff} (<= 0 p 1) (>= u 0) (>= w 0) (= (* u u) (- 1 p)) (= (* w w) p) '
     '(> (* 16 u u w w x x) (* 4 p (- 1 p)))')
case('emission-ceiling-plus-plus', 'a b x p u w',
     f'{eff} (= p (/ 1 4)) (>= u 0) (>= w 0) (= (* u u) (- 1 p)) (= (* w w) p) (> (* 16 u u w w x x) (/ 3 4))')
case('emission-ceiling-plus-plus-attained', 'a b x p u w',
     f'{eff} (= p (/ 1 4)) (= a (/ 1 2)) (= b (/ 1 2)) (= x (/ 1 2)) (>= u 0) (>= w 0) '
     '(= (* u u) (- 1 p)) (= (* w w) p) (= (* 16 u u w w x x) (/ 3 4))', 'sat')
case('no-gap-when-effect-commutes', 'a b x u w', '(= x 0) (distinct (* 4 u w x) 0)')

# 6. Boost and translation. w stands for v / c^2.
G = '(= (* g g (- 1 (* v w))) 1)'
time = '(* g (+ (* g (- t (* w (+ x a)))) (* w (- (* g (- (+ x a) (* v t))) a))))'
space = '(* g (+ (- (* g (- (+ x a) (* v t))) a) (* v (* g (- t (* w (+ x a)))))))'
case('boost-loop-time', 't x a v w g', f'{G} (distinct {time} (- t (* g w a)))')
case('boost-loop-space', 't x a v w g', f'{G} (distinct {space} (- x (* (- g 1) a)))')
case('boost-loop-example', 't x a v w g',
     f'{G} (= v (/ 3 5)) (= w (/ 3 5)) (= g (/ 5 4)) (= a 1) (= t 0) (= x 0) (= {time} (- (/ 3 4))) (= {space} (- (/ 1 4)))', 'sat')
case('galilei-loop', 't x a v', '(distinct (+ (- (- (+ x a) (* v t)) a) (* v t)) x)')
case('mass-phase', 'm v x a', '(distinct (- (* m v (+ x a)) (* m v x)) (* m v a))')
case('galilei-is-the-limit', 't x a v w g', f'{G} (= w 0) (> g 0) (or (distinct {time} t) (distinct {space} x))')

# 7. Mark formulas used on data.
case('gate-fidelity-with-marks', 'm f', '(= f (/ (+ 8 (* 8 (- 1 m))) 16)) (distinct f (- 1 (/ m 2)))')
case('two-point-ratio-with-marks', 'm r', '(<= 0 m 1) (= (* r (- 2 m)) m) (distinct (* m (+ 1 r)) (* 2 r))')
case('clock-deficit-coefficient', 'y k', '(> y 0) (= (* y y) (/ 885756 1000000)) (= (* k 2 (- 1 y)) y) (or (< k (/ 7995 1000)) (> k (/ 7997 1000)))')

# 8. Odd fraction among words with fixed even counts, from an independent recurrence.
def parity_counts(a, b, memo={}):
    if (a, b) in memo:
        return memo[(a, b)]
    if a == 0 or b == 0:
        r = (1, 0)
    else:
        e1, o1 = parity_counts(a, b - 1)      # last letter B: no new B-before-A pair
        e2, o2 = parity_counts(a - 1, b)      # last letter A: b new pairs
        r = (e1 + (e2 if b % 2 == 0 else o2), o1 + (o2 if b % 2 == 0 else e2))
    memo[(a, b)] = r
    return r


for a, b in [(2, 2), (2, 4), (4, 4), (6, 6), (10, 10), (20, 20)]:
    e, o = parity_counts(a, b)
    case(f'odd-fraction-{a}-{b}', 'n',
         f'(= n {o}) (or (distinct (* 2 n) {comb(a + b, a) - comb((a + b) // 2, a // 2)}) (distinct {e + o} {comb(a + b, a)}))', sort='Int')
# 9. An emitter on one edge of the controller square. For closed words the crossing
# parity is the same on an A edge and on a B edge, so any single edge marks order parity.
for n in range(1, 11):
    q = '(reset) (set-option :timeout 60000) '
    x, y, ka, kb = '0', '0', '0', '0'
    terms = []
    for i in range(n):
        e = f'e{i}'
        q += f'(declare-const {e} Int)'
        terms.append(f'(<= 0 {e} 1)')
        vals = [f'(ite (= {e} 1) (- 1 {x}) {x})', f'(ite (= {e} 0) (- 1 {y}) {y})',
                f'(ite (and (= {e} 1) (= {y} 1)) (- 1 {ka}) {ka})',
                f'(ite (and (= {e} 0) (= {x} 1)) (- 1 {kb}) {kb})']
        x, y, ka, kb = names = [f'{l}{i}' for l in ('x', 'y', 'ka', 'kb')]
        for name, val in zip(names, vals):
            q += f'(define-fun {name} () Int {val})'
    terms += [f'(= {x} 0)', f'(= {y} 0)', f'(distinct {ka} {kb})']
    q += '(assert (and ' + ' '.join(terms) + ')) (check-sat)'
    if SHOW:
        print(f'; edge-parity-{n}\n' + q)
    r = run(ctx, q.encode()).decode().strip()
    assert r == 'unsat', (n, r)
    counts[r] += 1
    if not SHOW:
        print(f'edge-parity-{n}', r)
if not SHOW:
    print(counts)
