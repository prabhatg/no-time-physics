"""Laurent determinant independently differentiated by Fourier harmonics."""
from sympy import I,Rational as Q,eye,symbols,Poly
from pathlib import Path
z=symbols('z',real=True)
for row in Path('diamond.log').read_text().splitlines():
    e,j,second=map(Q,row.split())
    G=-(1-j)*eye(4)
    G[0,1]=G[0,2]=G[1,3]=-e
    G[2,3]=-e*z
    G[0,3]=-e*(1-18*e+35*e*e)*(1+z)/2
    H=G.H.subs(z,1/z)
    P=eye(4)-(G-H)**2-2*I*(G+H)
    coeff=Poly(((z*z*P).det(method='berkowitz')).expand(),z)
    assert coeff.degree()<=16
    a,b,c=[sum((I*(k-8))**n*coeff.nth(k) for k in range(17)) for n in range(3)]
    assert b==0 and second!=0 and ((c/a).expand()).as_real_imag()[1]==second
    print(e,j,'positive' if second>0 else 'negative')
