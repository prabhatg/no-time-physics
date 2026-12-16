from untagged import A,Q,ctx,report,knots,coefficient,inverse
from flint import arb_series as S
from itertools import product, combinations
ctx.cap=3
def free(l):
    c=S([1,-l*l/2,l**4/24]); s=S([l,-l**3/6,l**5/120])
    return c,s,S([0,-l,l**3/6]),c
def box(w,k):
    if not w:
        return S([1]),S([0]),S([-k]),S([1])
    K=S([k/w,1]).sqrt()
    c=(K*w).cos(); s=(K*w).sin()
    return c,s/K,-s*K,c
def mm(m,n):
    a,b,c,d=m;e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def cell(alpha,w,k):
    l=alpha-w/2;r=1-alpha-w/2
    f,D,g,h=mm(free(r),mm(box(w,k),free(l)))
    assert D[0]>0
    vol=-6*D[1]/D[0]
    c=12*D[2]/(vol**2*D[0])
    L,R=f[0]/D[0],h[0]/D[0]
    b,bb=vol.sqrt()*L,vol.sqrt()*R
    return b,bb,c,vol,L,R,D[0],l,r
def maximum(w,k,L,R,D,l,r):
    if 1-2*L*l<0: return 1/(4*L)
    if 1-2*R*r<0: return 1/(4*R)
    assert 1-2*L*l>0 and 1-2*R*r>0
    K=(k/w).sqrt()
    x=(K*w+(K*r).atan()-(K*l).atan())/(2*K)
    assert 0<x<w
    f=lambda l,x:l*(K*x).cos()+(K*x).sin()/K
    return f(l,x)*f(r,w-x)/D
def check():
    assert abs(cell(A('.4'),0,A(0))[2]-A('.1'))<A('1e-50')
    seen=[];gaps=[]
    print('center width strength b b_rev c W Dmax/T minimum_Xwing c_gap_impulse matching_events')
    for x,y,z in list(product(['.4','.5','.6'],['.01','.1','.25'],['1','2']))+[('.45','.05','.8')]:
        alpha,w,k=map(A,[x,y,z])
        b,bb,c,W,L,R,D,l,r=cell(alpha,w,k)
        assert k>0 and (w*k).sqrt()<A.pi()/2
        j=maximum(w,k,L,R,D,l,r)
        wing=min(l,r)/W.sqrt()
        seen.append((b,bb,wing))
        ri,ai,ui=inverse(b,bb)
        kk=ui/((1+ui)*ai*(1-ai))
        bi,bbi,ci,vi,*_=cell(ai,0,kk)
        assert abs(bi-b)<A('1e-25') and abs(bbi-bb)<A('1e-25')
        assert min(ai,1-ai)/ri>A('.192')
        gap=abs(c-ci)
        assert gap>0
        # P(|U-c|>=gap/2) <= 2 exp(-floor(M/2)*gap²/2)
        required=2*(2*A(40).log()/(gap*gap)).ceil()
        gaps.append(gap)
        report(alpha,w,k,b,bb,c,W,2*j.sqrt(),wing,gap,required)
    s=min(w for _,_,w in seen)
    factor=Q(1) if s>A('.24') else Q(4,5)
    q=min(max(abs(b-y),abs(bb-yy)) for (b,bb,_),(y,yy,_) in combinations(seen,2))
    assert q>0 and s>A('.24')*A(factor)
    print('scale',factor)
    report('minimum wing, separation, c gap',s,q,min(gaps))
    for power in range(6,22,3):
        m=A(10**power)/2
        delta=((A(400)*m).log()/(m-1)).sqrt()
        eps=(A(2400).log()/(2*m)).sqrt()
        rad=sum(A(abs(coefficient(i))/factor**3)*(eps+delta/(2*(A(i*factor)-delta))) for i in knots)
        report('log10 N, coefficient radius, unique template',power,rad,2*rad<q)
if __name__=='__main__':check()
