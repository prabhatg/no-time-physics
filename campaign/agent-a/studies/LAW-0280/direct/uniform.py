"""Independent rational check on the finite periodic holonomy."""
from fractions import Fraction as F
from itertools import product
from determinant import matrix, np, fsum

total = F(0)
for c, *others in product([1, 0, -1, 0], repeat=4):
    x = F(17, 4) - sum(others)
    norm = x*x+1-2*x*c+sum(1-j*j for j in others)
    total += -2*(2*x*c/norm-4*x*x*(1-c*c)/norm**2)
total /= 256
print("uniform link rational", total)
f = np.ones(4)
D = matrix("A1", f, 0)
inv = np.linalg.inv(D)
def val(x):
    return -fsum(np.linalg.slogdet(np.eye(16)+inv@(matrix("A1", f, x)-D))[1])/256
def second(x):
    return (val(x)+val(-x))/x**2
for a in (.005, .0025, .00125):
    ans = (4*second(a)-second(2*a))/3
    print("uniform A1", a, f"{ans:.11f}", f"absolute error {abs(ans-float(total)):.2e}")
    if a <= .0025:
        assert abs(ans-float(total)) < 1.e-7
