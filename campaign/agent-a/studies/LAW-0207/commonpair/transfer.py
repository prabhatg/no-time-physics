import sys
sys.path.insert(0,'../pair')
from box import *
from pauli import shell
qs=4*A.pi()/A('137.036')
s=qs/q
def width_at(m,line):
    tot=A(0)
    for i,(a,u) in enumerate(line):
        for j,(b,v) in enumerate(line):
            if j<i:continue
            if m<=a+b:continue
            assert m>a+b
            def L(x):return loop(x,a,b)
            c=L(m.lower()).union(L(m.upper()))
            phase=(m*m-(a+b)**2)*(m*m-(a-b)**2)
            tot+=(2 if i!=j else 1)*u*v*(qs*c/(2*A.pi()**2))**2*phase.sqrt()**3/(64*A.pi()*m**3)
    return tot/(2-m)
line=[(A('.5'),A(1)),(A(1),A(1)/16)]
def rigid():
    D=A(65)/16
    W=A(17)/16
    assert q>5*qs and qs*4*W<q*D*A('.99')
    print('strength',*ticks(q,qs,s,D*q,D*qs,4*W*qs))
    vals=[]
    for a in [A('.75'),A(1),A(2)]:
        w=(D-W/(a*a))/(4-1/(a*a))
        assert 0<w<W
        assert (4*w+(W-w)/(a*a)-D).contains(0)
        y=width_at(A('1.99'),[(A('.5'),w),(a,W-w)])
        vals.append(y)
        print('equal static',*ticks(a,w,W-w,y))
    for i in range(3):
        for j in range(i):assert not vals[i].overlaps(vals[j])
def bracket(H,g,c):
    E=pole_energy(H,g,c,True)
    y,r=solve(H,g,E)
    assert y.contains(c)
    return E,r
def run():
    refs={}
    shell0=shell(10,26,2)
    for P in [0,1,2,3,4,5,6,8]:
        D,V,W,f=build(10,26,2,P)
        A1,rad,_,_,_,_,_=decomposition(D,V,W,f,10,2,None)
        C=kernel(D,f,2,10,0)
        for i in range(D.nrows()):
            z=(1-A(P*P)/D[i,i]**2).sqrt()
            for j in range(D.nrows()):
                C[i,j]+=shell0[i,j]*z
        for case in ['prior','extended']:
            X=W if case=='prior' else W+C
            H=D+V*s+X*(s*s)
            g=f+rad*s
            for tag in [150,199]:
                target=A(tag)/100
                for mode in ['fixed','refit']:
                    key=case,tag,mode
                    if P==0:
                        cOld,oldR=solve(D+V+X,f+rad,target)
                        newCost,newR=solve(H,g,target)
                        c=cOld if mode=='fixed' else newCost
                        m,d=bracket(H,g,c) if mode=='fixed' else (target,newR)
                        if m>=2:
                            print('unbound',*key,*ticks(m))
                            continue
                        assert m<2
                        refs[key]=m,d,c
                        birth=width_at(m,line)
                        free=solve(D,f,m)[1]
                        gap=(2-m)/(2-target)
                        print('rest',*key,*ticks(cOld,newCost,m,gap,d,free,birth/d,birth/free),int(abs(gap-1)<A('.01')),int(birth/d<A('.01')),flush=True)
                    elif key in refs:
                        m,d,c=refs[key]
                        E,r=bracket(H,g,c)
                        T=(4+A(P*P)).sqrt()
                        gap=(T-E)/(T-(m*m+P*P).sqrt())
                        res=d/r
                        print('motion',P,*key,*ticks(E,gap,res),int(abs(gap-1)<A('.01')),int(abs(res-1)<A('.01')),flush=True)
if __name__=='__main__':
    rigid()
    run()
