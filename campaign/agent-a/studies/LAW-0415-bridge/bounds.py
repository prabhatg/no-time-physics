"""Outward enclosures of charged boxes. Raw inputs read as decimal strings."""
from flint import arb as A, acb as C,ctx
from data import raw,err
ctx.prec=180
M=A('513974356.2636227')
eps=100*M/A('2.435e18')
p=(M.log()/A(10).log()-7)/2
def val(i,r):
    def a(t):return (1-p)*A(str(t[i,0]))+p*A(str(t[i,1]))
    return (a(raw)+A(0,r)*a(err))*A(10)**[-6,-5,-4,-3,-2,0,0,-2,-3,0][i]
def out(n,x,y=None):
    if y is None:y=x
    assert x>0
    print('%s [%.8g, %.8g]'%(n,float(x.lower()),float(y.upper())))
def audit(r):
    u,d,s,c,b,t,X,Y,Z,P=[val(i,r) for i in range(10)]
    a,h,g=X.sin(),Y.sin(),Z.sin()
    A1,B,D=X.cos(),Y.cos(),Z.cos()
    o=C(P.cos(),P.sin())
    V=[[A1*D,a*D,g*o.conjugate()],[-a*B-A1*h*g*o,A1*B-a*h*g*o,h*D],
       [a*h-A1*B*g*o,-A1*h-a*B*g*o,B*D]]
    J=a*h*g*A1*B*D**2*P.sin()
    print('marginal half-width',r)
    out('J',J)
    for sign in (1,-1):
        L=[x**(2*sign) for x in [d,s,b]]
        # independent Jarlskog formula avoids interval loss from multiplying edges
        I=J*abs(L[2]-L[1])*abs(L[1]-L[0])*abs(L[2]-L[0])
        e=[abs(sum(V[i][k]*L[k]*C(V[(i+1)%3][k]).conjugate() for k in range(3))) for i in range(3)]
        assert all(q>0 for q in e)
        lo=[q.lower() for q in e]
        hi=[q.upper() for q in e]
        def den(v):return sum((v[i]*v[(i+1)%3])**2 for i in range(3)).sqrt()
        f=(2*I.lower()/den(hi)).sqrt()
        F=(2*I.upper()/den(lo)).sqrt()
        if sign==1:
            out('floor ||x||',f,F)
            if r==5: assert f>A('0.0000525') and J>A('0.000027')
            # Dominant b term, subtract or add each of the other two moduli.
            def tight(i):
                t=[abs(C(V[i][n])*C(V[2][n]))*L[n] for n in range(3)]
                t=[x/(L[2]*B*D) for x in t]
                t[2]=g if i==0 else h*D
                return (t[2]-t[0]-t[1]).lower(),sum(t).upper()
            m,n=tight(0)
            o1,o2=tight(1)
            assert m>0 and o1>0
            if r==5:assert (m/o2)**2>A(".00557") and (n/o1)**2<A(".01073")
            out('tight D1/D2',(m/o2)**2,(n/o1)**2)
            for k in (2,0,1):
                i,j=(k+1)%3,(k+2)%3
                out('D%d/D%d'%(i+1,j+1),(lo[k]/hi[j])**2,(hi[k]/lo[j])**2)
                out('single pair floor ||x||',*[(2*(v[k]**2+v[j]**2).sqrt()).sqrt() for v in [lo,hi]])
        else:
            out('floor ||b Y^-1||',f,F)
            out('floor unit slope',eps*f,eps*F)
            if r==5:assert f>437 and eps*f>A('9.22e-6')
            # Inverse cost q+D/q, q=K33-1/s, 0<q<K33.
            # D=|K31|²+|K32|². If D>K33² the infimum is at K33.
            top=sum(abs(C(V[2][n]))**2*L[n] for n in range(3)).upper()
            Dmin=lo[2]**2+lo[1]**2
            assert Dmin>top**2
            if r==5:assert (top+Dmin/top).sqrt()*eps>A(".00108") and sum(L).sqrt()*eps<A(".003")
            print('pair12 ||z|| exceeds %.8g'%float((top+Dmin/top).sqrt().lower()))
for r in (0,1,5):audit(r)

# Exploratory. Test the two-contact row of the accompanying LAW, ||b||=2.
def rowtest(r):
    _,d,s,_,b,_,X,Y,Z,P=[val(i,r) for i in range(10)]
    a,h,g=X.sin(),Y.sin(),Z.sin()
    x,y,z=X.cos(),Y.cos(),Z.cos()
    # use nonnegative pieces with explicit endpoint arithmetic
    def amin(w): return max(A(0),w.lower())
    vtd2=amin(a*h-x*y*g*P.cos())**2+(x*y*g*P.sin()).lower()**2
    vts2=(x*h+a*y*g*P.cos()).lower()**2+(a*y*g*P.sin()).lower()**2
    D=[d,s,b]
    u=[[(x*z).lower()**2,(a*z).lower()**2,g.lower()**2],
       [(a*y+x*h*g*P.cos()).lower()**2,amin(x*y-a*h*g*P.cos())**2,(h*z).lower()**2],
       [vtd2,vts2,(y*z).lower()**2]]
    for j,row in enumerate(u):
        # h*k-1 = sum pairwise products weighted by squared mass-ratio differences
        e=sum(row[i]*row[l]*(D[l].lower()/D[i].upper()-D[i].upper()/D[l].lower())**2
              for i in range(3) for l in range(i+1,3))
        t=(2*(e+(e*(1+e)).sqrt())).sqrt()
        print('half-width',r,'isolated row',j+1,'hk-1 and b norm lower', '%.8g %.8g'%(float(e.lower()),float(t.lower())))
        assert t>A(["9.77","18.87","14.36"][j]) and e>23
for radius in [0,5]:rowtest(radius)
