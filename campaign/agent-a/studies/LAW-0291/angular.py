"""LAW-0291. Exact kinematic thresholds, all directions in three space dimensions.

Free infinite-volume dispersion, units m=1. The reference waves and photon
are luminal. The tests concern opening of phase space, not a lifetime or
a statement about how far the EFT can be trusted.

Data below are rational inputs. Convenient trial values came from solving
the axial collinear equations numerically: daughter's determinant zero,
common tangent slope u, and equality to parent energy. Global certification
does not assume collinearity, convex bands, or success of that optimizer.
"""
from math import comb
from sympy import Poly, Rational as R, symbols

p, Y = symbols('p Y')
g2 = R(4, 27)                   # g^2 = h^2
models = {
    'original': (R(931, 432), R(1, 12)),
    'corrected': (R(169, 81), R(1, 9)),
}
# Each row gives u, c_+, c_-, p_+, p_-, E_+, E_- near a tangency.
# Multiplicity r=1 for photon -> (+,-), r=2 for + -> (+,+,-).
trials = {
    ('original', 1): """
 0.9032969834100286666537904195010113532226827011582
 0.5117439911712274744472363663190678837728819557196
 0.02075037735884555682465733254256207860167788350281
 3.02274814359071109152779910541978254193216289877
 2.483743663049535972207717363086363221801080829479
 3.242183270884980981195653654569478078437183789536
 2.264308535755266082539862813936667685296059938713""",
    ('original', 2): """
 0.9445576264703452143241496344393495151656796025216
 0.3679262044831533832494722749150784724656368704421
 -0.09933350510237383504033879224956386565657051938398
 4.089294349055643569092601153559123343438634149226
 3.470303139202156221554744322982640391377910389868
 4.230500368765747441814857235459613341955799298213
 3.178567791195002853450347985758599805857811051364""",
    ('corrected', 1): """
 0.9050784878968851807741812105480635776131025344345
 0.5166360544185882324131754294553271757991579293722
 0.009958359302249132754533529748382391696504371551978
 3.009297261368932862899298275893604752901593073069
 2.538385261311374681288311171216106707444593018346
 3.240286269370619655036774540217744917955177894199
 2.307396253309687889150834906891966542391008197217""",
    ('corrected', 2): """
 0.945473063405845589902079369481267469204344991184
 0.3765808166520626988609996088570811195368939770861
 -0.1099558776469188931515746202346974015843995545877
 4.063925175903956374217719843516017727095146763207
 3.531571709485976401364406435521985811327526386398
 4.218912602166116236143654260605235968765554735723
 3.229050045158206174309979072358015946183460408156""",
}


def pencil(model, q, P, E):
    mass2, mu = models[model]
    x = 1 + P**2 - (E - R(q, 3))**2
    b = mass2 + P**2 - (E - q*mu)**2
    z = x+1
    t = g2*P**2
    f = x*b*z - t*(x+z)          # axial 3x3 determinant
    return x, b, z, t, f


def positive(expr, left=0, right=None):
    """Bernstein in Y on [0,1], univariate exact real-root counts in p."""
    poly = Poly(expr, Y)
    n = poly.degree()
    for i in range(n+1):
        # Coefficients in the Bernstein basis of degree n.
        B = Poly(sum(poly.nth(j)*R(comb(i, j), comb(n, j))
                     for j in range(i+1)), p)
        assert B(left) > 0
        assert B.count_roots(left, right) == 0, (i, B)
    return n+1


def certify(model, r):
    U, C, D, P, N, A, B = map(R, trials[model, r].split())
    # Small inward shifts leave strict inequalities for exact root counts.
    margin = R('1e-34')
    u, cp, cm = U-margin, C-margin, D-margin
    lo = r*P+N-R('1e-28')
    assert cp+cm > 0
    # At E=0, z>=1, x>p^2, b>=2+p^2. At rest energy w=q/3+1,
    # z=1+p^2, x=p^2, b>=16/27+p^2. At either energy the bath
    # denominators b-t*w_i/z exceed g^2 for all w_i=n_i^2, so the
    # Schur complement is positive away from k=0. Concavity of the
    # matrix in E then proves both global rest minima.
    mass2, mu = models[model]
    assert mass2-mu**2 >= 2 and 0 < g2 < R(16, 27) < 1
    for q in (1, -1):
        assert mass2 - (1+q*(R(1, 3)-mu))**2 >= R(16, 27)

    # theta=1-sum n_i^4 in [0,2/3] for unit n. H(k)=p(u+a theta)
    # is convex and positively homogeneous. At p=1, for v perpendicular
    # to n its Hessian is (u+a+3a sum n_i^4)|v|^2-12a sum n_i^2 v_i^2.
    # Radial second derivatives vanish. H is even and H(k)<=|k|.
    theta = R(2, 3)*Y
    a = R('0.0057') if r == 2 else R(0)
    assert u > 12*a >= 0 and u+a < 1
    H = p*(u+a*theta)
    tests = 0
    for q, intercept in [(1, cp), (-1, cm)]:
        x, b, z, t, f = pencil(model, q, p, H+intercept)
        # w_i=n_i^2, y=t/(b*z). The exact Schur complement is
        # x-(t/b)*sum_i w_i/(1-y*w_i). The convex chord bound
        # sum_i w_i/(1-y*w_i) <= (1-y*theta)/(1-y) gives a lower
        # bound (b*f+t^2*theta)/(b*(b*z-t)). The following tests
        # prove positivity, hence E_q(k)>H(k)+intercept for all k.
        # A negative trial energy is already below the positive branch.
        for expr in (b, z, b*z-t, b*f+t*t*theta):
            tests += positive(expr)

    # Subadditivity of H puts the daughter sum above H(total)+r*cp+cm.
    # Extra pairs only raise this bound. Likewise,
    # any extra physical massless waves cost at least H of their momentum.
    c = r*cp+cm
    if r == 1:
        assert (1-u)*lo < c
    else:
        # Below 2.8 the central trial E <= 1/3+sqrt(1+p^2) is
        # strictly less than the three-particle rest threshold 10/3.
        start = R('2.8')
        assert 1+start**2 < 9 and c > 0
        # Compress onto (central, B along n, D along normalized n_i^2).
        # The second coupling is h*p*sqrt(1-theta). Negative compressed
        # determinant at H+c implies an earlier crossing of the full pencil.
        x, b, z, t, f = pencil(model, 1, p, H+c)
        tests += positive(-f-t*x*theta, start, lo)

    # At an axial trial just above the candidate threshold, give all
    # daughters slightly larger momenta and trial energies. A negative
    # determinant implies that their true lowest roots are smaller.
    delta = R('1e-27')
    P, N = P+delta, N+delta
    A, B = A+R('0.96')*delta, B+R('0.96')*delta
    for q, k, energy in [(1, P, A), (-1, N, B)]:
        assert energy > 0 and pencil(model, q, k, energy)[-1] < 0
    hi, budget = r*P+N, r*A+B
    if r == 1:
        assert budget < hi
    else:
        x, b, z, t, f = pencil(model, 1, hi, budget)
        assert min(b, z, b*z-t, f) > 0   # parent true root above budget
    # A continuous deformation at fixed total momentum (add opposite
    # transverse momenta to two daughters) eventually exceeds the budget.
    # This proves phase-space opening, without a matrix element assertion.
    assert 0 < hi-lo < R('4e-27')
    # Outward decimal rounding of the reported bounds.
    scale = 10**26
    lower, upper = int(lo*scale), int(hi*scale)+1
    def dec(j):
        return f'{j//scale}.{j%scale:026d}'
    print(model, 'photon -> +-' if r == 1 else 'positive -> ++-',
          'root counts', tests, 'threshold in', dec(lower), dec(upper))


if __name__ == '__main__':
    for parameters in trials:
        certify(*parameters)
