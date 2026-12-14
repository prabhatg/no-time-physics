"""Adjunction in the ambient Chow ring. No Hodge tables as inputs."""
import sympy as s
from itertools import combinations_with_replacement
from math import prod,comb
import csv
def model(dims):
    n=len(dims); assert sum(dims)==4
    H=s.symbols('H1:'+str(n+1)); t=s.symbols('t1:'+str(n+1),positive=True)
    D=sum((d+1)*h for h,d in zip(H,dims))
    def integral(a):
        return s.Poly(D*a,*H).coeff_monomial(dims)
    # c1(ambient)=D. c2(X)=c2(amb), c3(X)=c3(amb)-D c2(amb)
    def ambient(k):
        return sum(prod(comb(d+1,J.count(i))*H[i]**J.count(i)
                  for i,d in enumerate(dims)) for J in combinations_with_replacement(range(n),k))
    c=s.Matrix([integral(h*ambient(2)) for h in H])
    chi=integral(ambient(3)-D*ambient(2))
    C={''.join(str(i+1) for i in J):integral(prod(H[i] for i in J))
       for J in combinations_with_replacement(range(n),3)}
    V=s.factor(integral(sum(h*x for h,x in zip(H,t))**3)/6)
    print('ambient',dims,'C', {j:jv for j,jv in C.items() if jv},'c2',list(c),'volume',V)
    hv=n-1; hh=1+n-chi/2; modes=8+4*(hv+hh)
    print('Euler',chi,'Hodge',n,hh-1,'vectors and hypers',hv,hh,'bosons',modes)
    G=-s.hessian(s.log(V),t)
    assert s.simplify((s.Matrix(t).T*G*s.Matrix(t))[0])==3
    def b(shape):
        sub=dict(zip(t,shape))
        g=G.subs(sub)
        assert all(s.factor(g[:k,:k].det()).is_positive for k in range(1,n+1))
        return s.factor((c.T*g.inv()*c)[0]/c.dot(s.Matrix(shape))**2-s.Rational(1,3))
    return modes,b
if __name__=='__main__':
    R=s.Symbol('r',positive=True)
    rows=[]
    for name,dims,shapes,expected in [
      ('quintic',[4],[(1,)],416),
      ('bicubic',[2,2],[(1,1),(2,1),(1,2),(3,1)],348),
      ('tetraquadric',[1]*4,[(1,)*4,(1,2,3,4)],296)]:
        m,b=model(dims); assert m==expected
        if name=='bicubic':
            # Compute inverse independently of SymPy's definiteness heuristic
            B=(R-1)**2/(6*(R**2+R+1))
            assert s.cancel(b([R,1])-B)==0
            print('b(r)',B)
        for shape in shapes:
            w=b(shape);assert 0<=w<s.Rational(2,3)
            if shape==(2,1):assert 42*w==1
            active=12 if w else 8
            print(shape,'b',w,'unshifted (generic)',m-active,'4D power',3*w,'5D invariant',s.factor(w**2/(1+3*w)**3))
            rows.append([name,':'.join(map(str,shape)),m,w,m-active,3*w,w**2/(1+3*w)**3])
    with open("vacua.csv","w") as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow(['model','shape','bosons','b','generic_zero','flux_ratio','branch_invariant']);wr.writerows(rows)
