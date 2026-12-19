from covers import *
from spatial import routes
from itertools import combinations
def physical():
    count=0;stats=[]
    for r in permutations(range(1,5)):
        v=(0,*r,5)
        h,edges,_=order(v)
        z=ground(generate(build(v),2,0)[0])[0]
        for i,j in combinations(range(1,5),2):
            if v[i]<v[j]:continue
            ps=routes(edges,i,j)
            g=flux(edges,ps[0])
            signs=[]
            for q in [1,-1]:
                rows=[]
                for p in ps:
                    f=q*flux(edges,p)
                    host=build(v,physical=f)
                    H,e,m,V,_=generate(host,2,q,p)
                    y,x=ground(H);w=x*x
                    common=q*(host[4]+f)@g/(g@g)
                    if not rows:A=H
                    else:
                        assert (A-H).nnz==0
                        count+=1
                    rows.append([y-z,w@common,q*w@e])
                t=np.array(rows)
                assert np.max(np.ptp(t[:,:2],axis=0))<1e-8
                signs.append(t)
            stats.append([max(np.ptp(t[:,0]) for t in signs),max(np.ptp(t[:,1]) for t in signs),max(np.ptp(t[:,2]) for t in signs),abs(signs[0][0,0]-signs[1][0,0])])
            log('physical',*r,i,j,len(ps),*np.mean(signs,axis=(0,1)),*stats[-1])
    log('pairs equalHamiltonians max variations',len(stats),count,*np.max(stats,0))
def resonant():
    for v in [(0,1),(0,2,1,3),(0,1,2,3,4,5)]:
        host=build(v)
        h,edges,path,N,L,sea,gates,vac=host
        for a in [1,2,3,4]:
            H,e,m,V,F=generate(host,a,1)
            x=np.eye(len(V))[:,vac].astype(complex)
            # one sweep of equal-energy rotations through successive layers
            for i in sorted(range(len(edges)),key=lambda j:h[edges[j][1]]):
                G=gates[i].toarray()*(V[:,None]==V[None,:])
                assert np.max(abs(G*V[:,None]-G*V[None,:]))==0
                x=expm(1j*G*np.pi/2)@x
            y=abs(x)**2
            assert abs(y.sum()-1)<1e-9 and abs(y@V-V[vac])<1e-9
            if a<4:assert abs(y[vac]-1)<1e-9
            log('resonant n a initial electric mass final electric',len(v),a,V[vac],y@m,y@(V-m))
physical();resonant()
