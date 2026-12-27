"""LAW-0489 finite cases as SMT-LIB through the Z3 C API. SAT cases pin their witness."""
import ctypes as c
import sys
from fractions import Fraction as F
from itertools import product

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


def case(label, names, body, expected='unsat'):
    q = '(reset) (set-option :timeout 120000) '
    q += ''.join(f'(declare-const {n} Real)' for n in names.split())
    q += f'(assert (and {body})) (check-sat)'
    if SHOW:
        print('; ' + label + '\n' + q)
    r = run(ctx, q.encode()).decode().strip()
    assert r == expected, (label, r)
    counts[r] += 1
    if not SHOW:
        print(label, r)


def num(x):
    x = F(x)
    return f'(/ {x.numerator} {x.denominator})' if x >= 0 else f'(- (/ {-x.numerator} {x.denominator}))'


def pin(**kv):
    return ' '.join(f'(= {k} {num(v)})' for k, v in kv.items())


# 1. Count algebra. s is the count ratio, i its inverse, g the rate factor, b the radar speed.
BASE = '(> s 0) (= (* s i) 1) (= (* 2 g) (+ s i)) (= (* b (+ (* s s) 1)) (- (* s s) 1))'
case('rate-factor-and-speed', 's i g b', BASE + ' (distinct (* g g (- 1 (* b b))) 1)')
case('radar-speed-from-two-counts', 's i g b T',
     BASE + ' (distinct (/ (- (* s s T) T) 2) (* b (/ (+ T (* s s T)) 2)))')
case('moving-counter-rate', 's i g b T', BASE + ' (distinct (* g s T) (/ (+ T (* s s T)) 2))')
case('radar-time-of-second-probe', 's i g b p q',
     BASE + ' (distinct (/ (+ (* s p) (* i q)) 2) (- (* g (/ (+ p q) 2)) (* g b (/ (- q p) 2))))')
case('radar-distance-of-second-probe', 's i g b p q',
     BASE + ' (distinct (/ (- (* i q) (* s p)) 2) (- (* g (/ (- q p) 2)) (* g b (/ (+ p q) 2))))')
case('lost-ticks', 's i g b T',
     BASE + ' (distinct (* (- (+ (* s T) (* i T)) (* 2 T)) (+ s 1)) (* (- (* s T) (* i T)) (- s 1)))')
case('lost-ticks-in-rate-factor', 's i g b', BASE + ' (distinct (* (- s 1) (+ g 1)) (* g b (+ s 1)))')
case('loop-offset', 'g h t x a',
     '(= (- (* g g) (* h h)) 1) (= (- (* g t) (* h x)) 0) (= (- (* g x) (* h t)) a) (distinct t (* h a))')
case('example-s-2', 's i g b T', BASE + ' ' + pin(s=2, T=12) + ' (= g (/ 5 4)) (= b (/ 3 5))', 'sat')
case('composition-of-speeds', 's t b c d',
     '(> s 0) (> t 0) (= (* b (+ (* s s) 1)) (- (* s s) 1)) (= (* c (+ (* t t) 1)) (- (* t t) 1)) '
     '(= (* d (+ (* s s t t) 1)) (- (* s s t t) 1)) (distinct (* d (+ 1 (* b c))) (+ b c))')

# 2. Without exchange symmetry. r is the scale.
SC = BASE + ' (> r 0) (= (* r j) 1)'
case('scaled-radar-time', 's i g b r j p q',
     SC + ' (distinct (/ (+ (* r s p) (* r i q)) 2) (* r (- (* g (/ (+ p q) 2)) (* g b (/ (- q p) 2)))))')
case('scaled-rate', 's i g b r j T', SC + ' (distinct (* g r s T) (* r (/ (+ T (* s i r j s s T)) 2)))')
case('two-beam-product', 's i g b r j n', SC + ' (distinct (* n r s n r i) (* n n r r))')
case('self-inverse-scale', 'r', '(> r 0) (= (* r r) 1) (distinct r 1)')
case('scale-two-with-relay-only', 'ab ba bc cb ac ca',
     '(> ab 0) (> bc 0) (= (* ab ba) 1) (= (* bc cb) 1) (= (* ac ca) 1) (= ac (* ab bc)) '
     + pin(ab=2, bc=F(3, 2), ac=3), 'sat')
case('symmetric-scale-is-one', 'ab ba bc cb ac ca',
     '(> ab 0) (> bc 0) (> ac 0) (= (* ab ba) 1) (= (* bc cb) 1) (= (* ac ca) 1) (= ac (* ab bc)) '
     '(= ab ba) (= bc cb) (= ac ca) (or (distinct ab 1) (distinct bc 1) (distinct ac 1))')
case('scale-is-a-quotient-of-rates', 'oa ob ab', '(distinct oa 0) (= ob (* oa ab)) (distinct (* ab oa) ob)')

# 3. Clocks in a medium and carriers that keep their emitter's motion.
MED = '(> e 0) (= (* 2 e g) (+ (* e e) 1)) (= (* b (+ (* e e) 1)) (- (* e e) 1))'
case('carrier-clock-toward', 'e g b k', MED + ' (= (* k g (- 1 b)) 1) (distinct k e)')
case('carrier-clock-from', 'e g b', MED + ' (distinct (* g (+ 1 b)) e)')
case('absolute-counter-quotient', 'b p m g',
     '(< -1 b 1) (= (* p (- 1 b)) 1) (= m (+ 1 b)) (= (* g g (- 1 (* b b))) 1) (distinct p (* m g g))')
case('absolute-counter-breaks-symmetry', 'b p m', '(< -1 b 1) (distinct b 0) (= (* p (- 1 b)) 1) (= m (+ 1 b)) (= p m)')
case('emission-times-equal', 'b t T U',
     '(< 0 b 1) (= (- T t) (* b T)) (= (+ (* b t) (* (+ -1 b) (- U t))) 0) (distinct T U)')
EM = '(< 0 x 1) (< 0 y 1) (< (+ x y) 1) (= (* p (- 1 x)) 1) (= (* q (- 1 y)) 1) (= (* w (- 1 x y)) 1)'
case('emission-relay-defect', 'x y p q w',
     EM + ' (distinct (* (- (* p q) w) (- 1 x) (- 1 y) (- 1 x y)) (- (* x y)))')
case('emission-relay-never-holds', 'x y p q w', EM + ' (= (* p q) w)')
case('emission-defect-example', 'x y p q w', EM + ' ' + pin(x=F(1, 5), y=F(1, 4)) + ' (= (- (* p q) w) (- (/ 5 33)))', 'sat')

# 4. One constant. Structure constants of the ten generators in three space dimensions.
NAMES = ['H'] + [f'{a}{i}' for a in 'PJK' for i in range(3)]


def poly_add(u, v, f=1):
    out = dict(u)
    for k, val in v.items():
        out[k] = out.get(k, 0) + f * val
    return {k: val for k, val in out.items() if val != 0}


def poly_mul(u, v):
    out = {}
    for (a1, a2), x in u.items():
        for (b1, b2), y in v.items():
            out[(a1 + b1, a2 + b2)] = out.get((a1 + b1, a2 + b2), 0) + x * y
    return {k: val for k, val in out.items() if val != 0}


ONE, MU, NU = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
table = {}


def put(a, b, target, coeff):
    table.setdefault((a, b), {})[target] = coeff
    table.setdefault((b, a), {})[target] = {k: -v for k, v in coeff.items()}


def eps(i, j):
    k = 3 - i - j
    return k, (1 if (j - i) % 3 == 1 else -1)


for i, j in product(range(3), repeat=2):
    if i != j:
        k, sgn = eps(i, j)
        if i < j:
            put(f'J{i}', f'J{j}', f'J{k}', {(0, 0): sgn})
            put(f'K{i}', f'K{j}', f'J{k}', {key: -sgn * v for key, v in MU.items()})
        put(f'J{i}', f'P{j}', f'P{k}', {(0, 0): sgn})
        put(f'J{i}', f'K{j}', f'K{k}', {(0, 0): sgn})
for i in range(3):
    put(f'K{i}', 'H', f'P{i}', ONE)
    put(f'K{i}', f'P{i}', 'H', NU)


def lie(u, v):
    out = {}
    for a, ca in u.items():
        for b, cb in v.items():
            for t, ct in table.get((a, b), {}).items():
                out[t] = poly_add(out.get(t, {}), poly_mul(poly_mul(ca, cb), ct))
    return {k: val for k, val in out.items() if val}


residues = set()
for x, y, w in product(NAMES, repeat=3):
    tot = {}
    for p_, q_, r_ in ((x, y, w), (y, w, x), (w, x, y)):
        for t, coeff in lie({p_: ONE}, lie({q_: ONE}, {r_: ONE})).items():
            tot[t] = poly_add(tot.get(t, {}), coeff)
    for coeff in tot.values():
        if coeff:
            residues.add(tuple(sorted(coeff.items())))


def smt_poly(items):
    terms = []
    for (a, b), coeff in items:
        terms.append('(* ' + ' '.join([num(coeff)] + ['mu'] * a + ['nu'] * b) + ')')
    return '(+ 0 ' + ' '.join(terms) + ')'


assert residues, 'Jacobi must constrain the two coefficients'
ALL = ' '.join(f'(= {smt_poly(r)} 0)' for r in sorted(residues))
if not SHOW:
    print(f'ten generators, 1000 triples: {len(residues)} distinct nonzero Jacobi residues in the two coefficients')
case('jacobi-forces-one-constant', 'mu nu', ALL + ' (distinct mu nu)')
case('jacobi-allows-any-common-value', 'mu nu', ALL + ' ' + pin(mu=F(3, 4), nu=F(3, 4)), 'sat')
case('jacobi-allows-zero', 'mu nu', ALL + ' ' + pin(mu=0, nu=0), 'sat')
case('jacobi-allows-negative', 'mu nu', ALL + ' ' + pin(mu=-1, nu=-1), 'sat')
case('clock-lag-with-commuting-boosts', 'mu nu', ALL + ' ' + pin(mu=0, nu=1))
case('tie-of-four-coefficients', 'p q e r x', '(= (* (+ (* p e) (* q r)) x) 0) (distinct x 0) (= e 1) (= r -1) (distinct q p)')

# 5. The carried gyroscope. u then w, rate factors a and d, cosine k and sine n of the turn.
GY = ('(> a 0) (> d 0) (= (* a a (- 1 (* u u))) 1) (= (* d d (- 1 (* w w))) 1) '
      '(= (* k (+ 1 (* a d))) (+ a d)) (= (* n (+ 1 (* a d))) (* a d u w))')
case('turn-makes-time-row-symmetric-1', 'u w a d k n', GY + ' (distinct (+ (* k u) (* n d w)) (* d u))')
case('turn-makes-time-row-symmetric-2', 'u w a d k n', GY + ' (distinct (- (* k d a w) (* n a u)) (* d w))')
case('turn-makes-space-block-symmetric', 'u w a d k n', GY + ' (distinct (* n d) (- (* k d a u w) (* n a)))')
case('turn-is-an-angle', 'u w a d k n', GY + ' (distinct (+ (* k k) (* n n)) 1)')
case('turn-example', 'u w a d k n', GY + ' ' + pin(u=F(3, 5), w=F(3, 5)) + ' (= n (/ 9 41)) (= k (/ 40 41))', 'sat')
case('precession-readout', 'a l g i',
     '(distinct g 0) (= (* g i) 1) (distinct (- (+ 1 a) (* l (- g 1) i) i) (+ a (* (- 1 l) (- g 1) i)))')
case('commuting-boosts-readout', 'a l g i m',
     '(= (* g i) 1) (= m (- (+ 1 a) (* l (- g 1) i) i)) ' + pin(l=0, g=F(6, 5)) + ' (= (- m a) (/ 1 6))', 'sat')
case('commuting-boosts-cannot-read-zero', 'a l g i m',
     '(= (* g i) 1) (= m (- (+ 1 a) (* l (- g 1) i) i)) ' + pin(l=0, g=F(6, 5)) + ' (= m a)')

# 6. Rod and clock with different carriers. Clock carrier speed 1, rod carrier speed v.
ROD = '(distinct b 1) (distinct b -1) (= (* g g (- 1 (* b b))) 1)'
case('two-carrier-round-trip', 'L q b g x y',
     ROD + ' (= (* x (- 1 b)) (* L q)) (= (* y (+ 1 b)) (* L q)) (distinct (+ x y) (* 2 L g q g))')
case('equal-ticks-force-equal-carriers', 'b v q g',
     ROD + ' (distinct b 0) (distinct v 0) (= (* q q v v) (- (* v v) (* b b))) (= (* q g q g) 1) (distinct (* v v) 1)')
case('unequal-carriers-example', 'b v q g',
     ROD + ' (= (* q q v v) (- (* v v) (* b b))) ' + pin(b=F(3, 5), v=F(5, 4)) + ' (= (* q g q g) (/ 481 400))', 'sat')

# 7. Energy and inertia.
case('carrier-energy', 's i e', '(= (* s i) 1) (distinct (+ (* (/ e 2) s) (* (/ e 2) i)) (* (/ (+ s i) 2) e))')
case('inertia-of-emitted-energy', 'g M e', '(distinct (- (- (* g M) M) (- (* g (- M e)) (- M e))) (* (- g 1) e))')

# 8. Radar, routes and delays.
case('one-carrier-degenerate', 'd t x', '(distinct (+ (* 2 d) t) (+ (* 2 (+ d x)) (- t (* 2 x))))')
case('one-carrier-two-readings-example', 'd t e f', pin(d=5, t=0, e=3, f=4) + ' (= (+ (* 2 d) t) (+ (* 2 e) f))', 'sat')
TWO = ('(> r 0) (distinct r 1) (distinct u v) (= (* r a) u) (= (* r c) v) '
       '(> R 0) (distinct R 1) (distinct U V) (= (* R A) U) (= (* R C) V) ')
case('two-carriers-fix-ratio-and-common-delay', 'r u v a c t R U V A C T',
     TWO + '(= (+ u t) (+ U T)) (= (+ a t) (+ A T)) (= (+ v t) (+ V T)) (= (+ c t) (+ C T)) '
     '(or (distinct r R) (distinct t T) (distinct u U))')
case('carrier-specific-delays-stay-hidden', 'r u v a c t s R U V A C T W',
     TWO + '(= (+ u t) (+ U T)) (= (+ a s) (+ A W)) (= (+ v t) (+ V T)) (= (+ c s) (+ C W)) '
     + pin(r=F(5, 2), R=F(5, 2), u=12, U=10, t=3, s=3, T=5, W=F(19, 5)), 'sat')
if not SHOW:
    print(counts)
