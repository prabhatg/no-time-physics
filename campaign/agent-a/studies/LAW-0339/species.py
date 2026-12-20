from fractions import Fraction as Q
for n in [1,100,120]:
    f=n**(-4/11)
    assert abs(f**11*n**4-1)<1e-12
    print(n,'multiplier %.9g'%f,'GeV energy then power',*['%.5g'%(m*f) for m in (17.67144,29.16,8.208032,9.727712)])
