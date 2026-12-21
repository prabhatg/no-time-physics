"""Band-projected cubic forward discontinuity at S=36, g=1, and density enclosures."""
from mixture import R,pi,densities,bounds,repair,K,poles
width=R(1)/100
A,B=[R(i).union(R(i)+width) for i in (1,15)]
def fmt(v):
    return '%.8g..%.8g'%(float(v.lower()),float(v.upper()))
def at(s,u):
    return [v*u for v in densities(s*u)]
def models():
    out={}
    for name in ('point','ends','uniform','log','wide'):
        n=256 if name!='wide' else 2048
        cols=[]
        for x in [A,B]:
            if name=='point': cols.append(at(x,R(1))); continue
            if name=='ends':
                cols.append([(a+b)/2 for a,b in zip(at(x,R(1)),at(x,R('1.1')))]); continue
            if name=='wide':
                # Integrate in physical cut variable. Bound the two moving end cells.
                l=R(round(float(x.mid())))
                r=4*l
                z=[R(0)]*2
                for j in range(4096):
                    v=l+(r-l)*R(j).union(R(j+1))/4096
                    z=[p+q*(r-l)/4096 for p,q in zip(z,densities(v))]
                lo=densities(l.union(l+width))
                hi=densities(r.union(r+4*width))
                cols.append([(p+R(0).union(width)*(4*b-a))/(x*R(4).log()) for p,a,b in zip(z,lo,hi)])
                continue
            delta=R('.1')
            z=[R(0)]*2
            for j in range(n):
                u=1+delta*R(j).union(R(j+1))/n
                w=R(1)/n if name=='uniform' else delta/(n*u*(1+delta).log())
                z=[p+w*q for p,q in zip(z,at(x,u))]
            cols.append(z)
        for k in range(2):out[('BD','five')[k]+'-'+name]=[c[k] for c in cols]
    assert K(B)[1].imag<0
    out['repair']=[repair(A),R(0)]
    out.update(bounds())
    return out
def channel(a,b,m,n,ma,mb,N=256):
    # Ordered pair with both internal t,u exchanges. Use rationalized smaller transfer.
    D=36-a-b
    w=(D**2-4*a*b).sqrt()
    assert w>0
    def G(t):
        assert t>0
        return ma/(A+t)+mb/(B+t)
    total=R(0)
    for j in range(N):
        c=R(j).union(R(j+1))/N
        big=(D+w*c)/2
        small=(4*a*b+w*w*(1-c)*(1+c))/(4*big)
        total+=(G(small)+G(big))**2
    return m*n*w/36*total/(32*pi*N)
def forward(pair,N=256):
    a,b=pair
    ma,mb=a*width/10000,b*width
    aa=channel(A,A,ma,ma,ma,mb,N)
    ab=2*channel(A,B,ma,mb,ma,mb,N)
    assert 4*15>36 # BB closed
    return aa,ab,aa+ab
if __name__=='__main__':
    poles()
    data=models()
    for name,pair in data.items():
        aa,ab,total=forward(pair)
        print(name,'A',fmt(pair[0]),'B',fmt(pair[1]),'AA',fmt(aa),'AB',fmt(ab),'total',fmt(total))
        if name=='repair':assert total>0 and ab==0
        if name.split('-')[-1] in ['point','ends','uniform','log']:assert total<0
    # Fixed scale within each order. All lines share u before expectation.
    for k in range(2):
        sums=[R(0)]*2
        for i in range(64):
            u=1+R(i).union(R(i+1))/640
            pair=[at(x,u)[k] for x in (A,B)]
            _,_,z=forward(pair,64)
            assert z<0
            sums[0]+=z/64
            sums[1]+=z/(640*u*R('1.1').log())
        print('shared u',k,'uniform and log',*(fmt(y) for y in sums))
    # Real-axis witness for the broad log control.
    lo,hi=R(6),R(24)
    for k in (0,1):
        ans=sum(densities(lo+(hi-lo)*R(i).union(R(i+1))/2048)[k] for i in range(2048))*(hi-lo)/(2048*lo*R(4).log())
        print('wide at 6',k,fmt(ans))
        assert ans<0
    for t in (1,15,36):
        print('single-state Im at',t,*(fmt(v*pi) for v in densities(R(t))))
