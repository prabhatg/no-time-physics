"""Agent B: count (1,0)- and (0,1)-lines on the LAW-0159 bicubic X directly, over GF(32003),
after a random linear change of coordinates (so one affine chart sees every line).
A (1,0)-line is {u.x=0} x {y}; parametrize x = s*a(u) + t*b(u) and require P == 0 in (s,t)."""
import random, subprocess, sympy as sp
from higgs159_b import P
q=32003
rng=random.Random(349)
x=sp.symbols('x0:3'); y=sp.symbols('y0:3')
Pexpr=sum(c*sp.prod([x[i]**e[i] for i in range(3)])*sp.prod([y[i]**e[3+i] for i in range(3)]) for e,c in P.items())
def randGL():
    while True:
        M=sp.Matrix(3,3,lambda i,j:rng.randrange(q))
        if M.det()%q: return M
u0,u1,c,d,S,T=sp.symbols('u0 u1 c d S T')
results=[]
for which in 'xy':
    A=randGL(); B=randGL()
    # line in the 'which' factor: coords z with u.z=0, u=(u0,u1,1): z = S*(1,0,-u0)+T*(0,1,-u1)
    zl=list(A*sp.Matrix([S,T,-u0*S-u1*T]))
    pt=list(B*sp.Matrix([1,c,d]))
    sub={**{x[i]:(zl if which=='x' else pt)[i] for i in range(3)},**{y[i]:(pt if which=='x' else zl)[i] for i in range(3)}}
    G=sp.Poly(sp.expand(Pexpr.subs(sub,simultaneous=True)),S,T)
    eqs=[G.coeff_monomial(S**i*T**(3-i)) for i in range(4)]
    tostr=lambda e:str(sp.Poly(e,u0,u1,c,d,modulus=q).as_expr()).replace('**','^')
    script=f"LIB \"primdec.lib\"; ring R={q},(u0,u1,c,d),dp; ideal I={','.join(tostr(e) for e in eqs)}; I=std(I); print(dim(I)); print(vdim(I)); ideal J=radical(I); J=std(J); print(vdim(J)); quit;"
    out=subprocess.run(['Singular','-q'],input=script,capture_output=True,text=True,check=True).stdout.split()
    print(which,'-lines: dim',out[0],' length',out[1],' reduced points',out[2])
