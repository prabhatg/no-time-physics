from transfer import *
def oldcase(n,N):
    M=2
    D,V,W,f=build(n,N,M,0)
    _,rad,*_=decomposition(D,V,W,f,n,M,None)
    C=kernel(D,f,M,n,0)+shell(n,N,M)
    g=f+rad*s
    for mode,U in [('prior',W),('extended',W+C)]:
        H=D+V*s+U*(s*s)
        old=solve(D+V+U,f+rad,A(199)/100)[0]
        for row in open('transfer.log'):
            a=row.split()
            if a[:4]==['rest',mode,'199','fixed']:
                fixed=A(int(a[4])).union(A(int(a[5])))/10**9
                break
        else:raise ValueError
        for strategy,c in [('own',old),('raw10',fixed)]:
            E=pole_energy(H,g,c.mid(),True)
            # Uniform endpoints over rounded 10-node calibration
            eps=A('5e-8')
            assert solve(H,g,E-eps)[0]<c<solve(H,g,E+eps)[0]
            if E-eps>2:
                assert solve(H,g,A(2))[0]<c
                print('unbound',n,N,mode,strategy,*ticks(c))
            else:
                r=E+A(0,eps)
                assert r<2
                print('bound',n,N,mode,strategy,*ticks(c,r,100*(2-r)),flush=True)
oldcase(6,14)
oldcase(14,26)
