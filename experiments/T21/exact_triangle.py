"""Post-score exact stationary calculation for T21's three rational AB triangles."""
import csv
from pathlib import Path

import sympy as sy
from sympy.polys.matrices import DomainMatrix


def exact_triangle(shortcut):
    # Use the internal frame (S,-i A,-i B), giving real rotation matrices.
    r=sy.Rational
    ua=sy.Matrix([[r(4,5),-r(3,5),0],[r(3,5),r(4,5),0],[0,0,1]])
    ub=sy.Matrix([[r(12,13),0,-r(5,13)],[0,1,0],[r(5,13),0,r(12,13)]])
    v={"consistent":ub*ua,"sign":-ub*ua,"identity":sy.eye(3)}[shortcut]
    h=sy.zeros(9)
    for a,b,gate,weight in [(0,1,ua,1),(1,2,ub,1),(0,2,v,r(3,2))]:
        h[3*b:3*b+3,3*a:3*a+3]=-weight*gate
        h[3*a:3*a+3,3*b:3*b+3]=-weight*gate.T
    # All entries of 130 H are integers.
    scaled=130*h
    assert all(x.is_Integer for x in scaled)
    detector=sy.diag(*([0]*6+[1]*3))
    sym=[(i,j) for i in range(9) for j in range(i,9)]
    skew=[(i,j) for i in range(9) for j in range(i+1,9)]
    cols=[]
    # X=A+iB with real symmetric A and real skew B. Each column is one independent
    # Hermitian unit entry sent through 260*(KX+XK†).
    for group,pairs in [("real",sym),("imag",skew)]:
        for i,j in pairs:
            basis=sy.zeros(9)
            basis[i,j]=1
            basis[j,i]=1 if group=="real" else -1
            comm=2*(scaled*basis-basis*scaled)
            loss=-130*(detector*basis+basis*detector)
            real,imag=(loss,-comm) if group=="real" else (comm,loss)
            cols.append([real[a,b] for a,b in sym]+[imag[a,b] for a,b in skew])
    mat=DomainMatrix.from_Matrix(sy.Matrix(cols).T)
    rhs=DomainMatrix.from_Matrix(sy.Matrix([-260]+[0]*80))
    numer,den=mat.solve_den(rhs)
    x=numer.to_Matrix()/sy.Integer(den)
    assert mat.to_Matrix()*x==rhs.to_Matrix()
    real=lambda a,b:x[sym.index((min(a,b),max(a,b)))]
    imag=lambda a,b:(x[len(sym)+skew.index((a,b))] if a<b else
                     -x[len(sym)+skew.index((b,a))] if a>b else sy.Integer(0))
    m=sum(real(i,i) for i in (6,7,8))
    qb=2*real(8,6)/m
    qa=2*real(7,6)/m
    purity=sum(real(i,j)**2+imag(i,j)**2 for i in (6,7,8) for j in (6,7,8))/m**2
    # Full observability on the nine-dimensional graph excludes every unmonitored mode.
    extract=sy.eye(9)[6:9,:]
    obs=sy.Matrix.vstack(*[extract*scaled**k for k in range(9)])
    rank=obs.rank()
    assert m==1 and rank==9
    return dict(shortcut=shortcut,observability_rank=rank,mass=m,Q_A=qa,Q_B=qb,purity=purity,
                Q_B_decimal=float(qb),purity_decimal=float(purity))


def run(out):
    rows=[exact_triangle(v) for v in ("consistent","sign","identity")]
    gap=rows[0]["Q_B"]-rows[2]["Q_B"]
    assert rows[0]["Q_B"]==rows[1]["Q_B"]==sy.Rational(384,845)
    assert rows[2]["Q_B"]<0 and gap>sy.Rational(1,20)
    for row in rows:
        row["consistent_minus_Q_B"]=rows[0]["Q_B"]-row["Q_B"]
    with out.open("w",newline="") as f:
        writer=csv.DictWriter(f,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Exactly verified three complete terminal masses and signed B values; signed gap {float(gap):.12f}.")


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
