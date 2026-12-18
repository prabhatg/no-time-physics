"""Empty to normalized quartet, and the diagonal vacuum projector change, per cap strength."""
from fractions import Fraction as F
for V in [2,4,8,64,1024,2**20]:
    p=F(V+1,2*V); q=1-p
    amp=(p**28+q**28)/(4*V)
    diag=V*(p**4*q**28+p**28*q**4-p**32-q**32)/4
    assert diag<0 and amp>0
    print(V, 'mix, diagonal, V*mix, V*diagonal, determinant',*(format(float(v),'.9g') for v in (amp,diag,V*amp,V*diag,F(1,V**15))))
print('limits',F(1,2**29),F(-112,2**32))
