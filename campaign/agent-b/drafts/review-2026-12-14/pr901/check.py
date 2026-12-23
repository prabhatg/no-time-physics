"""Agent B replay of LAW-0424 (#901): exterior scattering of the two hidden wirings, own quantum-graph solver.
Ideal Kirchhoff (Neumann) vertices, two ports A and B, sheets p and m; crossing swaps sheets on edge 2-0."""
import numpy as np
rng=np.random.default_rng(424)
base=['01','12','20','13','30']
def network(cross):
    E=[]
    for a in 'pm':
        o='m' if a=='p' else 'p'
        for e in base:
            i,j=e
            E.append((i+a,(j+(o if (cross and e=='20') else a))))
        E+=[('A','0'+a),('B','1'+a)]
    return E
def smatrix(E,length,phase,k):
    # directed bonds (i->j); vertex scattering 2/d - delta; ports A,B are vertices with an attached lead
    arcs=E+[(j,i) for i,j in E]; idx={a:n for n,a in enumerate(arcs)}
    deg={}
    for i,j in E: deg[i]=deg.get(i,0)+1; deg[j]=deg.get(j,0)+1
    for p in 'AB': deg[p]+=1
    n=len(arcs); T=np.zeros((n,n),complex); Bin=np.zeros((n,2),complex); Cout=np.zeros((2,n),complex); D=np.zeros((2,2),complex)
    for q,(i,j) in enumerate(arcs):           # arrive at j along (i,j), leave along (j,m)
        for r,(jj,m) in enumerate(arcs):
            if jj==j: T[r,q]=2/deg[j]-(1 if m==i else 0)
    for a,p in enumerate('AB'):
        for r,(jj,m) in enumerate(arcs):
            if jj==p: Bin[r,a]=2/deg[p]
        for q,(i,j) in enumerate(arcs):
            if j==p: Cout[a,q]=2/deg[p]
        D[a,a]=2/deg[p]-1
    ph=np.array([np.exp(1j*(k*length[(min(i,j),max(i,j))]+phase.get((i,j),0))) for i,j in arcs])
    P=np.diag(ph)
    return D+Cout@P@np.linalg.solve(np.eye(n)-T@P,Bin)
def lengths(E,mismatch=0.0):
    L={}
    for i,j in E:
        key=(min(i,j),max(i,j))
        if key not in L: L[key]=None
    # equal lengths on mirror edges of the two sheets
    tmpl={e:rng.uniform(.8,1.6) for e in base+['A0','B1']}
    for (i,j) in list(L):
        e=''.join(sorted([i[0],j[0]]))
        e={'01':'01','12':'12','02':'20','13':'13','03':'30','0A':'A0','1B':'B1'}[e]
        L[(i,j)]=tmpl[e]
    return L
Es,Ec=network(False),network(True)
Ls=lengths(Es); Lc={}
for (i,j),v in Ls.items(): Lc[(i,j)]=v
# lengths are keyed by vertex pair; crossed edges 2p-0m and 2m-0p take the 2-0 template
t20=[v for (i,j),v in Ls.items() if {i[0],j[0]}=={'2','0'}][0]
for i,j in Ec:
    key=(min(i,j),max(i,j))
    if key not in Lc: Lc[key]=t20
ks=np.linspace(1,40,400)
def maxdiff(Pa,Pb,La,Lb):
    return max(abs(smatrix(Es,La,Pa,k)-smatrix(Ec,Lb,Pb,k)).max() for k in ks)
print("== 1. Passive, matched sheets: max |S_straight - S_crossed| over 400 wavenumbers = %.2e"%maxdiff({},{},Ls,Lc))
def rmsdiff(Pa,Pb,La,Lb):
    d=np.array([abs(smatrix(Es,La,Pa,k)-smatrix(Ec,Lb,Pb,k)).max() for k in ks]); return np.sqrt((d**2).mean()),np.median(d),d.max()
for dl in (8e-4,2e-3):
    Lm=dict(Ls); Lcm=dict(Lc); key=('0m','1m'); Lm[key]+=dl; Lcm[key]+=dl
    r,m,x=rmsdiff({},{},Lm,Lcm)
    print("== 2. Passive, bond 0m-1m longer by %.4f on one sheet: RMS %.2e, median %.2e, max %.2e"%(dl,r,m,x))
print("   (lossless ideal junctions: near sharp resonances a tiny mismatch leaks strongly; A's lossy loaded model gives RMS ~6e-6 at 2 ps)")
flip={('1p','2p'):np.pi,('2p','1p'):np.pi}
r,m,x=rmsdiff(flip,flip,Ls,Lc)
print("== 3. Intervention: phase pi on bond 1p-2p in both: RMS %.3f, median %.3f, max %.3f (large signal)"%(r,m,x))
both={('1p','2p'):np.pi,('2p','1p'):np.pi,('1m','2m'):np.pi,('2m','1m'):np.pi}
print("== 4. Reversing both copies of the bond: max difference = %.2e (equality restored)"%maxdiff(both,both,Ls,Lc))
