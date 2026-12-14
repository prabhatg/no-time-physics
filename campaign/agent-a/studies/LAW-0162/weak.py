"""Independent weak-pair differential. Only SymPy required."""
from sympy import symbols, Matrix, Poly, zeros, eye, prod
from itertools import combinations_with_replacement as words

x=symbols("x0:3")
y=symbols("y0:3")
xy=x+y
f=symbols("a b c1:7 d1:7")
a,b,c1,c2,c3,c4,c5,c6,d1,d2,d3,d4,d5,d6=f
w=symbols("w0:12")
base=[1,1,0,0,0,1,2,1,0,1,1,1,2,2]
shape=[-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931]
normal=[150133,-43394,12368,-33412,36910,51424,24608,13784,-16066,2426,-61374,-17390]
point=dict(zip(f+w,base+shape))
G=c1*x[0]*y[0]**2+c2*x[1]*y[0]*y[1]+c3*x[2]*y[0]*y[2]+c4*x[2]*y[1]**2+c5*x[1]*y[2]**2+c6*x[0]*y[1]*y[2]
D=d1*x[0]**2*y[0]+d2*x[0]*x[1]*y[1]+d3*x[0]*x[2]*y[2]+d4*x[1]*x[2]*y[0]+d5*x[2]**2*y[1]+d6*x[1]**2*y[2]
def phase(e):
    return (e[1]+2*e[2]-e[4]-2*e[5])%3
def orbit(e):
    return sorted({e[t:3]+e[:t]+e[3+t:]+e[3:3+t] for t in range(3)})
def mon(e):
    return prod(z**p for z,p in zip(xy,e))
def powers(i,j,k,reduce=False):
    for I in words(x,i):
        for J in words(y,j):
            e=tuple((I+J).count(z) for z in xy)
            if phase(e)==k and (not reduce or e==max(orbit(e))):
                yield e
terms=list(powers(3,3,0,True))
assert len(terms)==len(w)
P=sum(c*mon(u) for c,e in zip(w,terms) for u in orbit(e))
# Four independent basis transformations (a fifth is the common scalar)
shear=[0,0,1,1,1,0,0,0,1,1,1,0,0,0]
gauges=Matrix([[1,0]+base[2:8]+[0]*6,[0,1]+[0]*6+base[8:],[0,0]+base[2:],shear])
assert gauges.rank()==4
def weak(k,pencils=False):
    # Integrate a rotation-invariant column by identifying the three monomials.
    target=[(i,e) for i in (2,3,4) for e in powers(i,i,k,True)]
    def col(terms):
        z=zeros(len(target),1)
        for i,p in terms:
            for e,t in Poly(p,*xy).terms():
                z[target.index((i,max(orbit(e))))]+=t
        return z
    cols=[]
    for i in (1,2):
        for first,second,m,n in [(a*y[0],G,i+1,i),(b*x[0],D,i,i+1)]:
            for e in powers(m,n,k):
                cols.append(col([(i+1,mon(e)*first),(i+2,mon(e)*second)]))
    H=Matrix.hstack(*cols)
    u,=powers(1,1,k,True)
    U=col([(4,P*mon(u))])
    if pencils: return H,U
    H0=H.xreplace(point)
    U0=U.xreplace(point)
    l,=H0.T.nullspace()
    assert (l.T*U0)[0]==0
    # H z + U=0 at the witness. A lift may be nonunique.
    z,pars=H0.gauss_jordan_solve(-U0)
    s=(l.T*(H*z+U))[0].expand()
    ds=Matrix([s]).jacobian(f+w)
    assert not ds.free_symbols
    ds=ds*normal[0]/ds[14]
    assert list(ds[0,14:])==normal and ds[:,:14]*gauges.T==zeros(1,4)
    delta=Matrix([b*c1-a*d1]).jacobian(f+w).xreplace(point)
    assert delta[:,:14]*gauges.T==zeros(1,4)
    print('phase',k,'shape',H0.shape,'rank',H0.rank(),'constraint ranks on map and combined',
          Matrix.vstack(delta,ds)[:,:14].rank(),Matrix.vstack(delta,ds).rank())
    print('map normal',list(ds[:,:14]))
    print('shape normal',list(ds[:,14:]))
    assert Matrix.vstack(delta,ds)[:,:14].rank()==2
    return ds
if __name__=="__main__":
    assert weak(1)==weak(2)
    # The map (c1,d1)=(1,1), other entries fixed, is NOT a pure shear.
    q=Matrix([[0,0,1]+[0]*5+[1]+[0]*5])
    assert gauges.col_join(q).rank()==5
    print("diagonal-only variation is non-gauge, shear is gauge")
