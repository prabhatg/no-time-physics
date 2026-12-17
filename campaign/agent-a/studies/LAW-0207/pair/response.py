from box import *
from pauli import shell
def independent(H,g,E):
    # Resolve via squared-mass block directly, independent of frequency expansion.
    X=H*H
    for i in range(H.nrows()):X[i,i]-=E*E
    y=X.solve(g)
    return 2*inner(y,H*y)
def work(n,N,M,Ps):
    params=[n,N,M]
    ref={};data={}
    for P in [0]+Ps:
        D,V,W,f=build(n,N,M,P)
        B=shell(n,N,M)
        for i in range(D.nrows()):
            scale=(1-A(P*P)/D[i,i]**2).sqrt()
            for j in range(D.nrows()):
                W[i,j]+=B[i,j]*scale
        X=kernel(D,f,M,n,0)
        for method in ['off','contact','soft']:
            U=W if method=='off' else W+(X if method=='contact' else kernel(D,f,M,n,1))
            rest,rad,g,h,delta,Y,step=decomposition(D,V,U,f,n,M,ref.get(method))
            if P==0:ref[method]=rest
            print('trace',*params,P,method,*ticks(tr(Y)),flush=True)
            for i in range(n):
                r=range(i*step,(i+1)*step)
                print('block',*params,P,method,i,*ticks(sum(Y[j,j] for j in r)))
            for kind,df,dt,extra in [('rad',rad,f*0,V*0),('ward',g,h,delta)]:
                if method!='contact' and kind=='ward':continue
                for tag in (150,199):
                    idx=method,kind,tag
                    m=A(tag)/100
                    e=(m*m+P*P).sqrt()
                    b,d,j,l,u,c2,v=linear(D,V,U+extra,f,df,dt,e)
                    if P==0:
                        data[idx]=(b,d,j,l,u,c2,v)
                        w0=width(M,tag)
                        print('coeff',*params,*idx,*ticks(d,u,v,w0/d,w0/(d+u),w0/(d+u+v)),flush=True)
                    else:
                        br,dr,jr,lr,ur,cr,vr=data[idx]
                        for a,b1 in [(b,br),(d,dr),(j,jr),(l,lr),(u,ur)]:ask(a,b1)
                        if kind=='ward':
                            ask(c2,cr);ask(v,vr)
                        x=(cr-c2)/d
                        print('motion',*params,P,*idx,*ticks(x,v+j*x-vr))
                    for s in ([1,2] if method=='contact' else [1]):
                        t=1/A(s)
                        H=D+V*t+(U+extra)*(t*t)
                        y=f+df*t+dt*(t*t)
                        key=(*idx,s)
                        if not P:
                            c,dress=solve(H,y,m)
                            ask(dress,independent(H,y,m))
                            data[key]=c,dress
                            w=w0*t*t/dress
                            assert w<A('.01') or w>A('.01')
                            print('rest',*params,*key,*ticks(c,dress,dress/d,w,100*w0*t*t-dress,(A('.01')/w).sqrt()-1),int(w<A('.01')),flush=True)
                            continue
                        c,r=data[key]
                        root=pole_energy(H,y,c,True)
                        cb,dress=solve(H,y,root)
                        assert cb.contains(c)
                        ask(independent(H,y,root.mid()),solve(H,y,root.mid())[1])
                        gap=((4+A(P)**2).sqrt()-root)/((4+A(P)**2).sqrt()-e)-1
                        res=r/dress-1
                        ward=(root*root-e*e)/P**2
                        for x0 in (gap,res):assert abs(x0)>A('.01') or abs(x0)<A('.01')
                        print('score',*params,P,*key,*ticks(root,dress,gap,res,ward),int(abs(gap)<A('.01')),int(abs(res)<A('.01')),flush=True)
if __name__=='__main__':
    import sys
    n=int(sys.argv[1])
    for M in ([int(sys.argv[2])] if len(sys.argv)>2 else [2,4] if n==10 else [2]):
        work(n,14 if n==6 else 26,M,[1,2,3,4,5,6,8] if n==10 else [8])
