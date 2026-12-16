from screen import *
import pair,sys
pair.q=q
pair.mixed=lambda M,n,i: (A(0),A(0))
def source(n,mode,f,g):
    if mode=='bare':return f
    size=f.nrows()//n
    if mode=='full':
        h=[]
        for i in range(n):
            r=2*(A(2*i+1)/(2*n))**2
            h.append(8*q*(vertex(2,r)[0]+vertex(1,r)[0]/16))
    else:
        U=36 if mode=='cut36' else 20
        line=int(mode!='tree20')
        h=[]
        for i,row in enumerate(open(f'h{n}-{U}-{line}.log')):
            a,b,c,j,l,r=map(int,row.split())
            assert (a,b,c,j)==(n,U,line,i)
            h.append(A(l).union(A(r))/10**13)
        assert len(h)==n
        if mode=='local':
            for i in range(n):h[i]+=(1+4*(A(2*i+1)/(2*n))**4)*4*q/(16*A.pi()**2)
    y=f+g
    for i in range(y.nrows()):y[i,0]+=f[i,0]*h[i//size]
    return y
def pole(H,g,c):
    from scipy.optimize import brentq
    val,v=np.linalg.eigh(midpoint(H))
    w=(v.T@midpoint(g).ravel())**2
    def eq(e):return sum(w*(1/(val-e)+1/(val+e)))-float(c)
    if eq(0)>0:
        assert solve(H,g,A(0)+A('1e-9'))[0]>c
        return None,None
    x=A(str(brentq(eq,0,val[0]-1e-14,xtol=1e-14)))
    eps=A('1e-10')
    for _ in range(5):
        if solve(H,g,x-eps)[0]<c<solve(H,g,x+eps)[0]:break
        eps*=10
    else:raise ArithmeticError('uncertain root')
    t=x+A(0,eps)
    return t,solve(H,g,t)[1]
def run(n,N,kind):
    if kind=='screen':
        def prop(Q,M,same):
            if same:return A(65)/16,A(0)
            assert Q>0
            d=screen(Q)
            assert d>A('3.25') and d<4.063
            return d,A(0)
        pair.prop=prop
    modes=(['cut20','cut36','local','bare'] if n==10 else ['cut20']) if kind=='screen' else ['full','tree20']
    refs={}
    known={}
    for row in open('prior.log'):
        a=row.split()
        if a[:2]==['rest','prior']:
            for label,j in [('high',4),('old',6)]:
                known[int(a[2]),label]=A(int(a[j])).union(A(int(a[j+1])))/10**9
    baseline=None
    for P in ([0,1,2,3,5,6,8] if n==10 else [0,8]):
        D,V,W,f=build(n,N,2,P)
        baseline,g,_,_,_,Y,width=decomposition(D,V,0*W,f,n,2,baseline)
        print('trace',P,*ticks(tr(Y)),flush=True)
        for i in range(n):
            print('shell',P,i,*ticks(sum(Y[j,j] for j in range(i*width,(i+1)*width))))
        for mode in modes:
            H=D+V+(W if mode=='full' else 0*W)
            y=source(n,mode,f,g)
            for tag in [150,199]:
                m=A(tag)/100
                b,d,j,l,u,c2,v=linear(D,V,0*W,f,y-f,0*f,(m*m+P*P).sqrt())
                if not P:
                    refs[mode,tag]=(l,u)
                elif mode!='bare':
                    l0,u0=refs[mode,tag]
                    assert abs(l-l0)<A('1e-9') and abs(u-u0)<A('1e-9')
                for label in ['old','high','fit']:
                    key=mode,tag,label
                    if not P:
                        trial,d0=solve(H,y,m)
                        c=trial if label=='fit' else known[tag,label]
                        root,r=(m,d0) if label=='fit' else pole(H,y,c)
                        if root is None:
                            print('unstable',*key);continue
                        if root>2:
                            assert solve(H,y,A(2))[0]<c
                            print('unbound',*key,*ticks(root));continue
                        assert root<2
                        refs[key]=root,r,c
                        S=(2-root)/(2-m)
                        print('rest',*key,*ticks(c,root,S,r),int(abs(S-1)<A('.01')),flush=True)
                    elif key in refs:
                        z,d0,c=refs[key]
                        root,r=pole(H,y,c)
                        T=(4+A(P)**2).sqrt()
                        S=(T-root)/(T-(z*z+P*P).sqrt())
                        R=d0/r
                        for k in [S,R]:assert abs(k-1)<A('.01') or abs(k-1)>A('.01')
                        print('score',P,*key,*ticks(root,S,R),int(abs(S-1)<A('.01')),int(abs(R-1)<A('.01')),flush=True)
if __name__=='__main__':
    n=int(sys.argv[1])
    run(n,26 if n==10 else 14,sys.argv[2])
