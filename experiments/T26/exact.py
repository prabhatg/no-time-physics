"""Exact elementary C0 fringes, rational Gram witnesses and perturbation lower bounds."""
import argparse
import csv
from pathlib import Path
import sympy as s

R=s.Rational
I=s.I

def canon(z):
    return s.expand_complex(s.cancel(z)).simplify()

def harmonic(g):
    x=R(g,4)
    return {"pooled":canon((1-x**2)/(1+I*x)**2),
            "T":canon((1-I*x)/(1+I*x)), "P_T":1/(1+x**2)}

def gram(f,h):
    return s.Matrix([[1,s.conjugate(f),s.conjugate(h)],
                     [f,1,s.conjugate(f)],[h,f,1]])

def run(out):
    out.mkdir(parents=True,exist_ok=True)
    qs=(0,R(1,4),R(1,2),1,2,4,8,16)
    exact=[]
    for q in qs:
        obs=harmonic(q)
        for key in ("pooled","T"):
            z=obs[key]
            exact.append(dict(g=q,ensemble=key,real=s.re(z),imag=s.im(z),P_T=obs["P_T"]))
    def save(name,rows):
        with (out/name).open("w",newline="") as f:
            w=csv.DictWriter(f,rows[0],lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    save("exact_forecast.csv",exact)
    rows=[]
    for which in ("pooled","T"):
        f,h=harmonic(8)[which],harmonic(16)[which]
        t=gram(f,h)
        block=t[:2,:2]
        b=t[:2,2]
        if which=="pooled":
            c=(-block.inv()*b).col_join(s.Matrix([1]))
        else:
            w=s.Matrix([-s.conjugate(f),1])
            assert (block*w).applyfunc(canon)==s.zeros(2,1)
            cross=canon((w.H*b)[0])
            c=w.col_join(s.Matrix([-s.conjugate(cross)]))
        c=c.applyfunc(canon)
        val=canon((c.H*t*c)[0])
        norm=canon((c.H*c)[0])
        det=canon(t.det())
        margin=canon(-val/(2*norm))
        assert val<0 and det<0 and margin>0
        assert t==t.H
        # A perturbation of at most δ in each complex harmonic has operator norm
        # at most 2δ: each Hermitian row has just two off-diagonal entries.
        row=dict(ensemble=which,q=8,F1_re=s.re(f),F1_im=s.im(f),F2_re=s.re(h),F2_im=s.im(h))
        for i,z in enumerate(c): row.update({f"c{i}_re":s.re(z),f"c{i}_im":s.im(z)})
        row.update(det=det,quadratic_form=val,norm_squared=norm,
                   max_pair_error_lower_bound=margin,bound_decimal=float(margin))
        rows.append(row)
    save("exact_witness.csv",rows)
    print("Verified rational forecasts and two strictly negative Hermitian quadratic forms.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
