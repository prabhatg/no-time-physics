"""Preselected spin axes using the two single clock energies at k=0."""
from bath import *
def spin(ang):
    return np.array([[0,np.exp(-1j*ang)],[np.exp(1j*ang),0]])
def settings(env):
    E=np.array([geo(*env,0,i)[0] for i in bits])
    a,b=-(E[[2,1]]-E[0])*T/h
    c=np.sin(pi/4)
    Z=np.diag([1.,-1.])
    return spin(a),-spin(a+pi/2),(spin(b)+c*Z)/np.sqrt(1+c*c),(spin(b)-c*Z)/np.sqrt(1+c*c)
def values(r,A,B,P,Q):
    parts=np.array([np.trace(r@np.kron(x,y)).real for x in (A,B) for y in (P,Q)])
    return [*parts,parts@[1,1,1,-1]]
def run():
    from itertools import product
    env=(.02/128,10,.75,1.)
    axes=settings(env)
    assert max(abs(x*(p+q)+y*(p-q)) for x,y,p,q in product([-1,1],repeat=4))==2
    print('axes',axes)
    E=np.array([geo(*env,0,i)[0] for i in bits])
    E[3]=E[1]+E[2]-E[0]
    ideal=np.exp(-1j*E*T/h+1j*pi/8*np.array([1,-1,-1,1]))/2
    idealS=values(np.outer(ideal,ideal.conj()),*axes)
    print('ideal',idealS)
    assert abs(idealS[-1]-np.sqrt(6))<1e-10
    out,put=table('witness','law support theta width rule neg common E00 E01 E10 E11 S')
    f,wr=table('joint','law support theta width rule '+' '.join('r'+str(j)+u for j in range(16) for u in ['re','im']))
    for K in (None,10,100,1000):
        L=1024
        data,_=modes(L,None if K is None else (.05,.05),None if K is None else (K,K))
        field.line=lambda n:data
        p=(1+control(env,1))/2
        for law in ('fixed','gap'):
            with coupling(env,law):
                packets={r:packet(env,r,L) for r in ('active','plus','minus')}
                for theta in (0,80):
                    res={r:score(theta,a,L) for r,a in packets.items()}
                    for j,width in enumerate([np.inf,.1,.01,.001,.0001]):
                        blind=tuple(p*x+(1-p)*y for x,y in zip(res['plus'][j],res['minus'][j]))
                        for rule,(rho,c,en) in [('active',res['active'][j]),('blind',blind)]:
                            g=[law,K or 'pinned',theta,width,rule]
                            put([*g,neg(rho),c,*values(rho,*axes)])
                            wr([*g,*rho.flatten().view(float)])
    out.close();f.close()
if __name__=='__main__':run()
