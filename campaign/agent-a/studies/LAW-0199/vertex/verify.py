"""Direct real-space curl and a positive difference evaluator. No imports from proposal."""
from flint import arb as A, arb_series as Series, ctx
from sympy import Matrix,eye
import csv
ctx.prec=144;ctx.cap=3
rows=list(csv.reader(open('responses.csv')))
mass=[list(map(int,s.split())) for s in open('mass.log')]
count=0
def stencil(W,q):
    global count
    n=W//q
    C=Matrix(n,n,lambda i,j:int(i==j)-int((i+1)%n==j))
    I=eye(n)
    d=C*C.T
    for label in ['N','U','L','R','H']:
        # Action on links by curl + filter + adjoint curl.
        b=(I-d/2 if label=='H' else I)/16
        r=d*b
        h=[]
        for sign in [1,-1]:
            if label=='N':op=0*I
            elif label=='U':op=b
            elif label=='L':op=sign*b
            else:op=2*b*(sign*I-r)*(I+r*r).inv()
            h.append(I+C.T*op*C)
        def sample(m):
            return sum((A(int(c.p))/int(c.q))*(2*A.pi()*j/n).cos() for j,c in enumerate(m[0,:]))
        p,m=h
        s=(p.T*p+m.T*m)/2
        if label in ['N','R','H']:assert s==I
        if label=='U':assert p*s.inv()*m.T==I
        for op in h:assert op*Matrix.ones(n,1)==Matrix.ones(n,1)
        data=list(map(sample,[p,m,s,s.inv(),p*s.inv()*m.T,p*s.inv()*p.T,m*s.inv()*m.T]))
        line=rows.pop(0)
        assert line[:3]==[str(W),str(q),label] and len(line)==10
        for val,tick in zip(data,line[3:]):
            x=val*10**12-int(tick)
            assert abs(x)<1 and abs(x+2)>1 and abs(x-2)>1
            count+=1
        if q==2 and label=='R':
            assert (data[4]<A('.99') if W<=16 else data[4]>A('.99'))
        if label=='H' and W==8:
            assert (data[4].contains(1) if q==2 else data[4]<A('.6'))
def checkmass(W):
    global count
    L=4*W;n=L//2
    a=2*A.pi()/W;V=(a*L)**3
    def axial(i):
        p=Series([A(i)/4,1])
        u=(2+a.cosh())/(1-((a*p/2).sin()**2)*2/3)-2
        return ((u+(u*u-1).sqrt()).log()/a)**2-1
    jets=[axial(i) for i in range(n+1)]
    g=[s[0] for s in jets];gp=[s[1] for s in jets]
    mult=[1]+[2]*(n-1)+[1]
    def ind(i):return min(i%L,(-i)%L)
    # Sum x and z by reflection and interchange, keep y unfolded.
    M0=A(0);M=[A(0),A(0)];E=M[:]
    qs=(2,W//2)
    for i in range(n+1):
        for j in range(i,n+1):
            u=1+g[i]+g[j]
            x=[(u+v).sqrt() for v in g]
            d=mult[i]*mult[j]*(2 if j!=i else 1)
            d2=(jets[i][2]+jets[j][2])/2
            p2=(gp[i]*gp[i]+gp[j]*gp[j])/2
            M0+=d*sum(b*(d2/v-p2/(4*v**3)) for b,v in zip(mult,x))
            for b,q in enumerate(qs):
                for k in range(L):
                    v,w=x[ind(k)],x[ind(k+4*q)]
                    h=d*(v-w)*(v-w)/(2*v*w*(v+w))
                    E[b]+=h
                    M[b]+=h*p2*(1/(v*v)+3/(v*w)+1/(w*w))/4
    for b,q in enumerate(qs):
        # The factor kernel divided by the density term is
        # p²(x²+3xy+y²)/(4x²y²).
        J=gp[4]/(2*(1+g[4]+g[2*q]).sqrt())
        K=(M0+M[b])/V
        assert K>0 and M[b]>0 and J>0
        row=mass.pop(0)
        assert row[:2]==[W,q] and len(row)==12
        for u,l,h in zip([E[b]/V,K,M0/V,J,J*J/2/K],row[2::2],row[3::2]):
            assert l<u*10**11<h and h-l==2
            count+=1
        print(W,q,'verified',flush=True)
for W in [8,12,16,24,32]:
    for q in (2,W//2):stencil(W,q)
    checkmass(W)
assert not rows and not mass and count==400
print(count,'interval checks')
