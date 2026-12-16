# Agent B new result for LAW-0232: what linear lensing + dynamics can and cannot see.
# Linear exchange between conserved sources has only two invariants, T.T' and T T', so every probe reads
#   a(q) T.T' + b(q) T T'.  A probe of speed v in the field of static dust, per unit gamma^2 m, gets a + b(1-v^2)... up to sign conventions:
#   massless spin-2: T.T' - TT'/2,  Fierz-Pauli massive spin-2: T.T' - TT'/3,  scalar coupled to the trace: TT'.
import sympy as sp
v = sp.symbols('v', real=True)
n0 = 1 - (1-v**2)/2; nm = 1 - (1-v**2)/3; ns = 1 - v**2
print("== 1. Probe speed adds nothing: the three shapes span only two dimensions ==")
M = sp.Matrix([[sp.simplify(x.subs(v, vv)) for x in (n0, nm, ns)] for vv in (0, sp.Rational(1,3), sp.Rational(1,2), sp.Rational(9,10), 1)])
print(" rank of [massless, massive, scalar] shapes over five probe speeds:", M.rank())
print(" identity: massive = massless + scalar/6 ->", sp.simplify(nm - (n0 + ns/6)))
print("== 2. In terms of a and b, normalised by massless (a0, b0=-a0/2): L = a/a0, D = 2(a+b)/a0 ==")
a, b, a0 = sp.symbols('a b a0')
L = a/a0; D = 2*(a+b)/a0
print(" 4L - 3D =", sp.factor(4*L - 3*D), " -> zero exactly when b/a = -1/3 (Fierz-Pauli); a scalar (a=0) gives -6b/a0")
print("== 3. Pole-by-pole spin test from the scale dependence of L(q) and D(q) ==")
q = sp.symbols('q', positive=True)
cases = {'massless': (1, sp.Rational(-1,2)), 'massive spin-2': (1, sp.Rational(-1,3)), 'scalar': (0, 1)}
for name, (ra, rb) in cases.items():
    print(f"  {name:15s}: residue in L {ra}, residue in D {2*(ra+rb)}, ratio D/L residue {'inf' if ra == 0 else 2*(ra+rb)/ra}")
print("  So each pole's D/L residue ratio is 1 (massless, only at q=0), 4/3 (massive spin-2) or infinite (scalar).")
print("== 4. Example: LAW-0230 tree plus a 10% scalar at mass 4; slow probes see the scalar, light does not ==")
s, t = sp.Float('13.1779289617', 20), sp.Float('13.1779289617', 20)/(1-2*sp.Float('0.0086543123993', 20))
A, B = t/(t-s), s/(t-s)
for qq in (sp.Float('0.01'), sp.Float('1'), sp.Float('10')):
    uu = 1 + A*qq/(qq+s) + B*qq/(qq+t)          # same-leaf lensing, from the tree
    Ls = uu; Ds = (4*uu-1)/3 + 2*sp.Float('0.1')*qq/(qq+4)*0 + 2*sp.Float('0.1')*4/(qq+4)  # add scalar Yukawa of range 1/2 to D only
    print(f"  q={float(qq):5.2f}: L={float(Ls):.5f}  D={float(Ds):.5f}  4L-3D={float(4*Ls-3*Ds):.5f}  (1 without the scalar)")
