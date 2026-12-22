"""Isolated-row secular and covariance obstructions. Inputs from data.py only."""
from flint import arb as T,ctx
from data import raw,err
ctx.prec=160
w=(T('513974356.2636227').log()/T(10).log()-7)/2
def inputs(node,width,corner=None):
    def datum(i,e):
        def val(v):
            if node==3:return (1-w)*T(str(v[i,0]))+w*T(str(v[i,1]))
            return T(str(v[i,node]))
        z=T(0,width) if corner is None else T(corner.get(i,0)*width)
        return (val(raw)+z*val(err))*T(10)**e
    d,s,b,el,m,t=[datum(i,e)**2*T(10)**4 for i,e in [(1,-5),(2,-4),(4,-2),(10,-6),(11,-4),(12,-2)]]
    assert 0<el<d<s<m<b
    X,Y,Z,F=[datum(i,e) for i,e in [(6,0),(7,-2),(8,-3),(9,0)]]
    x,y,z=X.sin(),Y.sin(),Z.sin()
    c,a,g=X.cos(),Y.cos(),Z.cos()
    J=x*y*z*c*a*g*g*F.sin()
    assert J>0
    # Compute CKM moduli from elementary trigonometric factors.
    def cross(u,v):return u*u+v*v+2*u*v*F.cos()
    W=[[(c*g)**2,(x*g)**2,z*z],
       [cross(x*a,c*y*z),cross(c*a,-x*y*z),(y*g)**2],
       [cross(x*y,-c*a*z),cross(c*y,x*a*z),(a*g)**2]]
    return d,s,b,m,t,W,y*y+(a*z)**2

def span(x):
    return '[%.8g,%.8g]'%(float(x.lower()),float(x.upper()))
def test(node,width):
    d,s,b,m,t,W,ps=inputs(node,width)
    assert b<t and b<2
    assert sum(l*v for l,v in zip((d,s,b),W[1])) < m
    lam=d,s,b
    # Actual normalized squared light weights may differ by 0.1 percent each.
    # 1/L <= 4e-6 and b<2, so the normalized reweighting (1-lambda/L)
    # stays within 0.00101 of unity, including that relative uncertainty.
    fn=T(1,'.00101')
    print('node',node,'width',width)
    for k,row in enumerate(W,1):
        p,q,r=[v*fn for v in row]
        def sec(z,y):
            return p*(y-d)/(z-d)+q*(y-s)/(z-s)+r*(y-b)/(z-b)
        K=(p*q*(s-d)**2*(t-b)*(m-b) + p*r*(b-d)**2*(t-s)*(m-s)+q*r*(b-s)**2*(t-d)*(m-d))
        assert K>0
        f,g=sec(t,m),sec(m,t)
        if k==2 or k==3:
            # Bound each term with the tau interval subdivided into 64 pieces.
            # (m-l)/(t-l) decreases with l and increases with m.
            # (t-l)/(m-l) increases with l on each side of m.
            # Eliminate the largest weight by normalization.
            bounds=[]
            for j in range(64):
                u=(t.upper()-t.lower())/64
                v=t.lower()+j*u
                lo,hi=v,v+u
                for upper in (False, True):
                    left=(k==2)==upper
                    D,S,B=[z.lower() if left else z.upper() for z in lam]
                    M=m.upper() if left else m.lower()
                    X,Y=(lo,hi) if left else (hi,lo)
                    if k==2:
                        a1=(M-D)/(X-D)
                        a2=(M-S)/(X-S)
                        a3=(M-B)/(Y-B)
                        assert a1>a2>a3
                        z=a2+p*(a1-a2)+r*(a3-a2)
                    else:
                        a1=(X-D)/(M-D)
                        a2=(X-S)/(M-S)
                        a3=(Y-B)/(M-B)
                        assert a2>a1>a3
                        z=a3+ps*fn*(a1-a3)+q*(a2-a1)
                    bounds.append(z)
            z=min(x.lower() for x in bounds).union(max(x.upper() for x in bounds))
            if k==2:f=z
            else:g=z
        if k!=2 or width==0 or node!=1: assert not f.contains(0)
        if k!=3 or width==0 or node not in (1,2): assert not g.contains(0)
        if node==3:
            assert K>T('1.24e-8')
            if k==2: assert f<T('-4.88e-5')
            if k==3: assert g>T('.01269')
        if node==2 and k==2:assert f>T('8.16e-6')
        print('row',k,'f',span(f),'g',span(g),'K',span(K))
def crossing(node,k,sgn):
    # Leading convention only. The segment from center to this signed corner
    # has h<r and no eigenvalue poles by the full-box checks above.
    corner=dict(zip([1,2,4,6,7,8,9,11,12],[-1,-1,-1,1,-1,-1,1,1,1]))
    out=[]
    for shift in [0,5*sgn]:
        d,s,b,m,t,W,_=inputs(node,shift,corner)
        z,y=(t,m) if k==2 else (m,t)
        out.append(sum(v*(y-l)/(z-l) for v,l in zip(W[k-1],(d,s,b))))
    assert out[0]*out[1]<0
    print('node',node,'row',k,'signed corner',sgn,'center and corner',*[span(o) for o in out])
if __name__=='__main__':
    for node in (3,0,1,2):
        for width in (0,5):
            test(node,width)
    crossing(1,2,1)
    crossing(1,3,1)
    crossing(2,3,-1)
