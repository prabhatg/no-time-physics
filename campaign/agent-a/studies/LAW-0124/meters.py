"""Read two internal dials including dispersive backaction on the closed reader."""
from dynamics import *
C=np.cos(np.pi/5)*.36
levels=list(product([1,-1],repeat=2))
@lru_cache(None)
def branch(value,adj):return Modes(pair(1,offset=value),adj)

def meter(beta,s,coupled,adj):
    return [branch(beta+s*(.5+coupled*(a+3*b)/8),adj) for a,b in levels]

def evaluate(ms,t):
    if t=='pinch':
        p=np.mean([m.pinched() for m in ms])
        close(p,np.mean([m.pinched(1e-8) for m in ms]),1e-7)
        return p,['']*4
    V=np.array([m.right(t) for m in ms])/2
    for m in ms:
        # check energy incl. interaction in each arm
        u=m.vec(t);close(u.conj()@m.H@u,m.init@m.H@m.init)
    p=np.vdot(V,V).real
    if t==0:return p,['']*4
    signals=[]
    for bit in (2,1):
        r=sum(np.vdot(V[j],V[j^bit]) for j in range(4) if not j&bit)*2/p
        assert abs(r)<1+1e-9
        signals.extend([r.real,r.imag])
    return p,signals

def run():
    rows=[];dial=[];residual=[];att=[]
    for adj,coupled,beta,t in product([False,True],[0,1],[0,.5,-.5],[*GRID,'pinch']):
        ps=[]
        for s in (1,-1):
            p,(x1,y1,x2,y2)=evaluate(meter(beta,s,coupled,adj),t)
            ps.append(p)
            dial.append(dict(adj=adj,coupled=coupled,beta=beta,t=t,s=s,R=p,X1=x1,Y1=y1,X2=x2,Y2=y2))
        P,Q=ps
        good=(1+C)*P/2;bad=(1-C)*Q/2;R=good+bad
        if not adj:
            T=evaluate(meter(-beta,-1,coupled,adj),t)[0]
            U=evaluate(meter(-beta,1,coupled,adj),t)[0]
            residual.extend([close(P,T),close(Q,U),close((1+C)*(P+U)-(1-C)*(Q+T),C*(P+U+Q+T))])
        elif beta==0 and t!='pinch':att.append(abs(P-Q))
        rows.append(dict(adj=adj,coupled=coupled,beta=beta,t=t,Rplus=P,Rminus=Q,correct=good,
            incorrect=bad,unsettled=1-R,gain=good-bad,conditionalGain=(good-bad)/R if t!=0 else ''))
        if t=='pinch' and not adj:print('dephased',coupled,beta,P,Q,(good-bad)/R)
    table('meters',rows);table('dials',dial)
    print('symmetry residual',max(residual),'coherent input violation',max(att))
    # Isolated phase ramp held at R: analytic limit if bridge is disconnected.
    for s,t in product((1,-1),GRID):
        for l in (.125,.375):
            y=np.exp(-1j*s*l*t*np.array([1,-1]))/np.sqrt(2)
            close(2*y[0].conj()*y[1],np.exp(2j*s*l*t))
if __name__=='__main__':run()
