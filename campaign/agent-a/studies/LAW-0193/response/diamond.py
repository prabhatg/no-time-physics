"""Independent real Gaussian jets from a four-event interval with one phased arm."""
from sympy import I,eye,zeros,Rational as Q
for e in [Q(1,10),Q(3,100)]:
    b=-eye(4);p=zeros(4)
    b[0,1]=b[0,2]=b[1,3]=b[2,3]=e
    p[2,3]=e
    b[0,3]=e*((1-e)**2-18*e*(1-e)+16*e**2)
    p[0,3]=b[0,3]/2
    G=b.inv()
    X=-I*G*p*G
    Z=G*p*G-2*I*X*p*G
    K,U,V=[I*(t-t.H) for t in (G,X,Z)]
    for j in [0,1]:
        F=K*K+eye(4)-2*I*(G+G.H+2*j*eye(4))
        T=U*K+K*U-2*I*(X+X.H)
        S=V*K+K*V+2*U*U-2*I*(Z+Z.H)
        q=F.inv()
        print(e,j,((q*S-q*T*q*T).trace().expand()).as_real_imag()[1])
