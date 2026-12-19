"""Spacelike placements and two independent obstructions to using height as a gate schedule."""
from covers import *
from collections import defaultdict
from itertools import combinations
def routes(edges,i,j):
    frontier=[(i,)]
    while frontier:
        reached=[p for p in frontier if p[-1]==j]
        if reached:return reached
        frontier=[p+(a+b-p[-1],) for p in frontier for a,b in edges if p[-1] in (a,b) and a+b-p[-1] not in p]
def placement(host,i,j,a):
    P=routes(host[1],i,j)
    z=ground(generate(host,a,0)[0])[0]
    results=[]
    for sign in [1,-1]:
        row=[]
        for p in P:
            H,e,m,_,_=generate(host,a,sign,p)
            y,x=ground(H)
            row.append([y-z,sign*e@(x*x),m@(x*x)])
        results.append(np.array(row))
    pathspread=max(np.ptp(x[:,0]) for x in results)
    signs=abs(results[0][:,0]-results[1][:,0]).max()
    return len(P[0])-1,len(P),*np.mean(results,axis=(0,1)),pathspread,signs
def test():
    for a in [1,2,3]:
        data=defaultdict(list)
        for r in permutations(range(1,5)):
            v=(0,*r,5)
            h=build(v)
            for i,j in combinations(range(1,5),2):
                if v[i]<v[j]:continue
                k,n,*stats=placement(h,i,j,a)
                l2=8*a*a*(j-i)*(v[i]-v[j])/25
                data[k].append([l2,*stats])
                log('space',a,''.join(map(str,r)),i,j,k,n,l2,*stats)
        for k,items in sorted(data.items()):
            w=np.array(items)
            log('group a hops count rmsLength E residual walls Emin Emax pathmax signmax',a,k,len(w),np.sqrt(w[:,0].mean()),*w[:,1:4].mean(0),min(w[:,1]),max(w[:,1]),max(w[:,4]),max(w[:,5]))
        for c in [1,2,3]:
            log('diamond',a,c,*placement(build((0,2,1,3),c),1,2,a))
def dynamics(v,a):
    host=build(v)
    h,edges,path,N,L,sea,gates,vac=host
    H,e,m,V,F=generate(host,a,1)
    H=H.toarray()
    order=sorted(range(len(edges)),key=lambda i:(h[edges[i][1]],edges[i]))
    other=sorted(order,key=lambda i:(h[edges[i][1]],-i))
    init=np.eye(len(H))[:,vac]
    exact=expm(-1j*H)
    def evolve(indices,k):
        U=np.diag(np.exp(-.5j*V/k));G=U.copy()
        for i in indices+indices[::-1]:
            G=expm(.25j*gates[i].toarray()/(k*a))@G
        return np.linalg.matrix_power(U@G,k)
    for k in [1,2,4,8,16,32]:
        U=evolve(order,k);W=evolve(other,k)
        assert np.linalg.norm(U.conj().T@U-np.eye(len(H)))<1e-8
        err=np.linalg.norm(U-exact)
        log('split',len(v),a,k,err,np.linalg.norm(U-W),np.linalg.norm(H@U-U@H),np.vdot(U@init,H@(U@init)).real-V[vac])
    assert np.linalg.norm(H@exact-exact@H)<1e-8
    A=gates[0].toarray()
    Y=exact.conj().T@np.diag(e)@exact
    u=A@init-(init@A@init)*init
    z=Y@init-(init@Y@init)*init
    t=np.vdot(u,z)
    budget=np.linalg.norm(u)**2*np.linalg.norm(z)**2-t.real**2
    assert budget+1e-10>=t.imag**2
    log('uncertainty n a gain-squared-over-four budget slack',len(v),a,t.imag**2,budget,budget-t.imag**2)
    if len(v)==2 and a==4:
        U=expm(-1j*H*np.pi*a)
        y=abs(U@init)**2
        assert abs(y@m-2)<1e-10 and abs(y@e)<1e-10
        log('resonance time field matter total',np.pi*a,y@e,y@m,y@V)
if __name__=="__main__":
    test()
    for a in [1,4]:
        for v in [(0,1),(0,2,1,3),(0,2,3,1,4)]:dynamics(v,a)
