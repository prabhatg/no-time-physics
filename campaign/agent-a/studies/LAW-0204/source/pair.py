from sea import *
import sys

def at(M,i):return M[i,0]
def inner(a,b):return (a.transpose()*b)[0,0]
def diag(M):return [M[j,j] for j in range(M.nrows())]
def near(a,b):
    assert abs(a-b)<A('1e-23') and (a-b).contains(0),(a,b)
def momentum(x):return tuple(A(i)/4 for i in x)
def support(h,nterms):
    # Separated threshold grid is fixed even when the loop spacing changes.
    from itertools import combinations_with_replacement
    def energy(x):
        p=momentum(x)
        return (1+norm(p)).sqrt()+sum(shift(h,p)[:nterms])
    planes=[]
    for P in range(4):
        u=A(P)/2
        v=u/(1+u*u).sqrt()
        planes.append((energy((0,0,2*P))-v*u,v,P))
    count=0
    margin=A(1)
    for x in combinations_with_replacement(range(17),3):
        if norm(x)>256:continue
        E=energy(x)
        for c,v,P in planes:
            d=E-c-v*A(x[2])/4
            if x==(0,0,2*P):
                near(d,A(0)); continue
            assert d>0 and v<1
            count+=1
            margin=min(margin,d)
    print('support',h,nterms,count,*tick(margin),flush=True)

def linear(D,V,f,E):
    b=d=j=l=u=A(0)
    for sign in (1,-1):
        den=[x-sign*E for x in diag(D)]
        y=arb_mat([[at(f,i)/x] for i,x in enumerate(den)])
        w=arb_mat([[at(y,i)/x] for i,x in enumerate(den)])
        b+=inner(f,y)
        d+=sign*inner(y,y)/(2*E)
        l-=inner(y,V*y)
        u-=sign*inner(w,V*y)/E
    j=sum(4*x*at(f,i)**2/(x*x-E*E)**3 for i,x in enumerate(diag(D)))
    assert d>0 and j>0
    return b,d,j,l,u
def solution(H,f,E):
    b=d=A(0)
    for sign in (1,-1):
        M=arb_mat(H)
        for i in range(M.nrows()):M[i,i]-=sign*E
        spd(M)
        y=M.solve(f)
        b+=inner(f,y)
        d+=sign*inner(y,y)/(2*E)
    assert d>0
    return b,d
def test(n,N,h,Ps):
    refs={}
    for P in [0,*Ps]:
        D,C,T,f=get(n,N,P,0,2)
        z=lines(n,N,P,h)
        sep=edge(P,h)
        for terms in ([0,1,3] if h==4 and n==10 else [3]):
            V=C+T
            for i,row in enumerate(z): V[i,i]+=sum(row[:terms],A(0))
            H=D+V
            U=(4+A(P)**2).sqrt()
            W=sum(sep[:terms],A(0))
            edge_ward=2*U*W/(P**2) if P else A(0)
            for tag in [150,199]:
                m=A(tag)/100
                E=(m*m+P**2).sqrt()
                b,d,j,l,u=linear(D,V,f,E)
                if not P:
                    c,r=solution(H,f,m)
                    refs[terms,tag]=(b,d,j,l,u,c,r)
                    print('rest',n,h,terms,tag,*ticks(b,d,j,l,u,c,r))
                    continue
                br,dr,jr,lr,ur,c,r=refs[terms,tag]
                for a,a0 in [(b,br),(d,dr),(j,jr)]:near(a,a0)
                gap=U-E
                x=(lr-l)/d
                dx=-2*P**2*b/d
                S=(W-x/(2*E))/gap
                R=(ur-u-x*j)/d
                dS=-dx/(2*E*gap)
                dR=-2*P**2-dx*j/d
                if n==10 and terms==0 and tag==199 and P==2:assert abs(S-A('.025717'))<A('1e-6')
                q=pole_energy(H,f,c,True)
                bq,rq=solution(H,f,q)
                assert bq.contains(c) and q<U+W
                fs=(U+W-q)/gap-1
                fr=r/rq-1
                fw=(q*q-E*E)/P**2
                we=((U+W)**2-U**2)/P**2
                a=[S,R,x/P**2,edge_ward,fs,fr,fw,we]
                for v in a:assert abs(v)>A('.01') or abs(v)<A('.01')
                print('score',n,h,terms,P,tag,*ticks(*a,W,q,dS,dR,-S/dS,-R/dR),flush=True)
                if n==10 and h==4 and terms==3:
                    for label,z0,slope in [('S',S,dS),('R',R,dR)]:
                        low,high=sorted([(v-z0)/slope for v in (-A('.01'),A('.01'))])
                        assert high>low
                        print('band',P,tag,label,*ticks(low,high))
def ticks(*vals):return [b for x in vals for b in tick(x)]
if __name__=='__main__':
    if 'support' in sys.argv:
        for h,t in [(4,1),(4,3),(8,3)]:support(h,t)
    else:
        test(10,26,4,[1,2,3])
        test(6,14,4,[1,2,3])
        test(10,26,8,[2])
