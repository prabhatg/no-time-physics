"""Independent explicit electric-link and matter occupation Hilbert space."""
from common import load,read,write,check,paired_plot
import sys,numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
def measure(L,m,t,ext):
    # Ordering is first L+1 matter bits, then L electric bits. All charge sectors are present.
    dim=1<<(2*L+1); indices=np.arange(dim); levels=np.array([(indices>>i)&1 for i in range(2*L+1)])
    matter=levels[:L+1]; efield=levels[L+1:]; residual=matter.copy()
    residual[:-1]^=efield;residual[1:]^=efield;residual[[0,-1]]^=ext
    ng=residual.sum(axis=0); e=efield.sum(axis=0); nm=matter.sum(axis=0)
    # Select the physical ground state with a positive superselection penalty; all dynamics conserve each Gauss generator.
    diagonal=e+m*nm+(10+3*L*(1+m+abs(t)))*ng
    if t:
        dest=np.concatenate([indices^(1<<j)^(1<<(j+1))^(1<<(L+1+j)) for j in range(L)])
        hop=coo_matrix((np.full(len(dest),-t),(np.tile(indices,L),dest)),shape=(dim,dim)).tocsr()
        h=diags(diagonal,format='csr')+hop
        E,v=eigsh(h,k=1,which='SA',v0=np.ones(dim)/np.sqrt(dim),tol=2e-13)
        vec=v[:,0]; energy=E[0]; kinetic=vec@(hop@vec)
    else:
        vec=np.zeros(dim); pos=np.argmin(diagonal);vec[pos]=1;energy=diagonal[pos];kinetic=0.
    weights=vec*vec
    return energy,weights@e,weights@nm,kinetic,weights@ng
def run(out):
    rows=[]; tests=[]
    for m in load()['masses']:
        for t in load()['hops']:
            for L in load()['lengths']:
                base,*_=measure(L,m,t,0); E,e,n,k,defects=measure(L,m,t,1)
                # Emit one pulse across L ideal relay edges, reflect once, stop at launch.
                site=0;direction=1;stamp=0
                while not(stamp and site==0):
                    site+=direction;stamp+=1
                    if site==L:direction=-1
                rows.append(dict(L=str(L),m=str(m),t=str(t),vacuum=base,charged=E,potential=E-base,electric=e,matter_count=n,kinetic=k,gauss_error=defects,echo=stamp))
                tests.append((f'ledger {L} {m} {t}',abs(E-e-m*n-k),'<=',1e-9))
                if t==0: tests.append((f'static screening {L} {m}',abs(E-base-min(L,2*m)),'<=',1e-10))
    def sel(L,m,t):return next(r for r in rows if r['L']==str(L) and r['m']==str(m) and r['t']==str(t))
    tests.extend([('charged sectors contain no defects',max(r['gauss_error'] for r in rows),'<=',1e-10),
                  ('unit link responds',sel(1,.9,0)['potential'],'>=',.99),
                  ('long potential versus unbroken string',5-sel(5,.9,.2)['potential'],'>=',2)])
    write(out,'observations.csv',rows)
    check(out,rows,read('forecast.csv'),['vacuum','charged','potential','electric','matter_count','kinetic','gauss_error','echo'],tests)
    paired_plot(out,'Screened force is an ambiguous ruler','Static-pair energy above the empty-source ground state in units of string tension',[(f'{L} links',sel(L,.9,.2)['potential'],L) for L in load()['lengths']],['Dynamical matter, t = 0.2','Unbroken-string prediction'])
if __name__=='__main__':run(sys.argv[1])
