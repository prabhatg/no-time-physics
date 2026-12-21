"""Independent rational check of a linear foliation completion. Python stdlib only."""
from fractions import Fraction as F
from itertools import product


def inverse_work(h, J):
    # 4 times stationary -J^T h^{-1}J/2 from the original real Fourier Hessian.
    w = [list(map(F, row)) + [y] for row, y in zip(h, J)]
    for i in range(len(w)):
        p = next(t for t in range(i, len(w)) if w[t][i])
        w[p], w[i] = w[i], w[p]
        w[i] = [a / w[i][i] for a in w[i]]
        for j in range(len(w)):
            if i != j:
                w[j] = [a - w[j][i] * b for a, b in zip(w[j], w[i])]
    return -2 * sum(x * row[-1] for row, x in zip(w, J))


def check(a, b, l):
    A, Q, L = 1-b, 2+b+3*l, b+l
    v2 = (2-a)*L/(a*A*Q)
    h = (a-2*b)/(a*A)
    assert a > 0 and A > 0 and v2 > 0
    n = 0
    for w in map(F, ('0', '1/7', '2/5', '5/3', '4')):
        z = w*w
        M = (2-a)/a - A*Q*z/L
        H = [[a,2,0],[2,2-3*Q*z,Q*w],[0,Q*w,-L]]
        # Direct lapse probe from the divergence of a polarization.
        assert inverse_work(H, [-F(1),0,0]) == -2/a+4/(a*a*M)
        # Independent components of a conserved symmetric stress at q=1.
        for r, tx, ty, sxx, sxy, syy in product(map(F,(-1,1)), repeat=6):
            j2 = tx*tx+ty*ty+z*r*r
            u2 = sxx*sxx+syy*syy+2*sxy*sxy+2*z*(tx*tx+ty*ty)+z*z*r*r
            s = sxx+syy+z*r
            tt = (sxx-syy)**2/2+2*sxy*sxy
            raw = inverse_work(H, [-r,s,-w*r])-4*(tx*tx+ty*ty)/A+2*tt/(1-A*z)
            X = u2-s*s/2-2*j2/A+r*s/A+r*r/(2*A*A)
            poles = 2*X/(1-A*z)+(s+h*r)**2/M
            assert raw-poles == -2*b*b*r*r/(a*A*A)
            n += 1
    # Co-moving dust coefficient via derivative of the constrained expression.
    iso = 4-2*(2-a)/A
    line = (2-a)/2*(2/L-4*Q/(L*(2-a))+4*A*Q/(L*(2-a)**2)+4/A)-1
    alpha1 = -4*(a-2*b)/A
    alpha2 = (a-2*b)*(h/v2-1)/(2*A)
    assert iso == -alpha1/2 and line == alpha2
    assert alpha2 == (a-2*b)*(-b*(3+b+3*l)-l+a*(1+b+2*l))/((a-2)*(b-1)*(b+l))
    ratio = (2-a)/Q
    if not b and v2 == 1:
        assert l == a/(1-2*a) and ratio == 1+alpha1/2
    print(a,b,l,n,1/A,v2,alpha1,alpha2,ratio,-2*b*b/(a*A*A),-2/a)


if __name__ == '__main__':
    print("a beta lambda cases tensor^2 scalar^2 alpha1 alpha2 Gcos/GN metric_instant direct_instant")
    for triple in (('1/8','0','1/6'),('1/8','0','1/30'),
                   ('1/8','1/16','1/8'),('1/8','-1/16','1/8'),
                   ('1/100000','0','1/99998'),('1/100000','0','1/399998')):
        check(*map(F,triple))
    print('1920 metric and 30 direct comparisons exact')
