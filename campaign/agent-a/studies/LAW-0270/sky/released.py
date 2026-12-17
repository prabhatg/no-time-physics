from score import *
from cascade import freeze
def ll(g,m):
    # relative evidence weights for a fixed rate and a list of prepared spectra
    return logsumexp(np.array([tests[name][m] for name in g]),axis=0)-log(len(g))
tests={}
print('case v deltaNsoft deltaNhard OmegaAx OmegaL OmegaLwithH zNR_harm shift N As1e9 tilt running Btop1e-8 Bsmoothed')
for line in Path('../transport/summary.log').read_text().splitlines()[1:]:
    if not line.strip():continue
    name,*v=line.split()
    n90,N,shift,V,h,a,r,y,T,g,gs,ip=list(map(float,v[:12]))
    assert y>0 and r<1e-5 and abs(V+h+a-1)<1e-5
    dn,om,s,B,b1,*P0=project(shift,V,h,ip,T,g,gs,0,1,0)
    yrel=(a*g/V)**.25
    dah=4/7*(10.75/gs)**(4/3)*yrel**4
    oah=pref*.2776566/gs*yrel**3
    ax=om+oah
    rho=(h+a)*g/(V*86.25)*(86.25/gs)**(4/3)
    improved=pl*freeze(2e-9/np.sqrt(1+rho))
    p0=2.34865e-4*(3.90909/gs)**(1/3)/(ip*T)
    B,b1=project(shift,V-1e-8,h,ip,T,g,gs,0,1,1e-8)[3:5]
    row(name,V,dn,dah,ax,y*pl,improved,a0/p0-1,s,*P0,B,b1)
    tests[name]=[]
    for o in (0,y*pl,improved):
        r=(dn+dah,ax,s,B,b1,*P0)
        tests[name].append(likelihood(r,o))
print('log10 BF by assumption L=absent, fixed, withH. columns N DM tiltRunning mag joint jointPlusPower')
sets=[(['bare','fineBare','lateBare'],['shifted','fineShift','lateShift']),
      (['bare'],['shifted']),(['hot'],['bare']),(['hot'],['blocked'])]
for p,q in sets:
    if not all(t in tests for t in p+q):continue
    for m in range(3):
        a,b=ll(p,m),ll(q,m)
        row(p[0]+'/'+q[0]+' '+str(len(p))+' L'+str(m),*((a-b)/log(10)))
        if len(p)==3:
            # 5% common ambiguity in either assignment, rather than treating ideal assignments as perfectly resolved
            row('assignment_ambiguity',np.exp(np.logaddexp(log(.95)+a[4],log(.05)+b[4])-np.logaddexp(log(.05)+a[4],log(.95)+b[4])))
