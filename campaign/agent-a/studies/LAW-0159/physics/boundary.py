"""Mixed graph boundary test. Shares the primary study axis.py line ideals."""
import os,sys,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import axis
from flint import fmpz_mod_poly_ctx,fq_default_poly_ctx,fq_default_ctx,nmod_poly

def lex(side,p):
    equations,_=axis.chart(side)
    result=axis.singular(f'ring R={p},(a,b,c,d),dp;option(redSB);ideal I='+','.join(map(axis.fmt,equations))+';ideal J=std(I);ring S='+str(p)+',(a,b,c,d),lp;ideal K=fglm(R,J);print(K);')
    def extract(expr):
        expr=expr.rstrip(',')
        ts=expr.replace('-','+-').split('+')
        z=[0]*190
        for term in ts:
            if not term: continue
            if 'd' in term:
                coeff,exp=term.split('d')
                v=int(coeff+'1' if coeff in ('','-') else coeff)
                z[int(exp or 1)]+=v
            else: z[0]+=int(term)
        return nmod_poly(z,p)
    h,c,b,a=result
    assert [v[0] for v in [a,b,c]]==['a','b','c']
    U=extract(h)
    assert U.degree()==189 and U.gcd(U.derivative()).degree()==0
    return (U,)+tuple(-extract(i[1:]) for i in [a,b,c])
def test(p):
    U,A,B,C=lex('x',p)
    V,D,E,F=lex('y',p)
    # x=(u,t,A(z)u+B(z)t), y=(1,C(z),z)
    # y=(u,t,D(w)u+E(w)t), x=(1,F(w),w)
    incidence=joint=0
    factors=U.factor()[1]
    for g,_ in factors:
        k=fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)([int(i) for i in g.coeffs()]),fq_type='FQ_NMOD')
        R=fq_default_poly_ctx(k)
        val=lambda f:k([int(i) for i in (f%g).coeffs()])
        poly=lambda f:R([int(i) for i in f.coeffs()])
        first=poly(V).gcd(R.gen()-R([val(A)])-poly(F)*val(B))
        both=first.gcd(poly(D)+poly(E)*val(C)-R([k.gen()]))
        incidence+=first.degree()*g.degree()
        joint+=both.degree()*g.degree()
    print(p,'factors',sorted(g.degree() for g,_ in factors),'pairs',189**2,'first incidence',incidence,'meeting pairs',joint)
    assert joint==0
for p in (10009,10039):test(p)
