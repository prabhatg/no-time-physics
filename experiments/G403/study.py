from suiteio import *
from ring import reading
KEY=Path('kind.txt').read_text().strip()
COMP={'boundary':'boson','string':'static-string','order':'mean-phase','coherence':'dephase-first','meter':'transparent-meter'}[KEY]
# Each step is (electric g, staggered mass, hopping amplitude, seam twist, seam strength, interval).
def cases():
    # With no hopping the staggered initial occupation stays put; Ramsey can keep phase.
    stress=json.loads(Path('selection.json').read_text())['strong']
    extra=('stress_seam','1',1.,.54,.82,-.19,.84) if stress else ('perturbative_cut','0',0.,.22,.05,.11,.43)
    for name,prep,cut,phi,g,m,j in [
        ('stationary','sharp',0.,0.,0.,0.,0.),
        ('open','0',0.,0.,.24,.17,.77),
        ('seam_flat','0',1.,0.,.0,.0,.77),
        ('seam_twist','0',1.,.88,.24,.17,.77),
        ('flux_eigen','sharp',1.,-.92,.63,-.11,.68),
        ('momentum_one','1',1.,1.35,.38,.27,1.03),extra]:
        a=(g,m,j,phi,cut,1.17); b=(g,-m,.65*j,-.75*phi,cut,.81)
        yield name,[a,b],prep
def forecast():
    if KEY=='string':
        import su3_revision
        su3_revision.forecast()
    rows=[]
    for name,ports,p in cases(): rows.append([name,reading(KEY,ports,p,'exact'),reading(KEY,ports,p,COMP)])
    writecsv('forecast.csv',['case','candidate','competitor'],rows)
def score():
    if KEY=='string':
        import su3_revision
        su3_revision.score()
    regs=read_forecasts(); rr=[]; paths=[]
    for name,ports,p in cases():
        y=reading(KEY,ports,p,'exact',True)
        # A common 2π shift of each external lattice seam twist is pure periodicity.
        period=[(g,m,j,phi+2*np.pi,c,d) for g,m,j,phi,c,d in ports]
        sym=abs(y-reading(KEY,period,p,'exact',True))
        # Split the second pulse only. A meter, if present, still acts once after pulse 1.
        s=ports[-1]; split=ports[:-1]+[(*s[:-1],s[-1]/2)]*2
        ref=abs(y-reading(KEY,split,p,'exact',True)); check=abs(y-reading(KEY,ports,p,'exact'))
        a,b=regs[name]
        rr.append([name,y,a,b,a-y,b-y,ref,sym,check,.89,.11,.89*y])
        paths.extend(([name,k+1,p,*s] for k,s in enumerate(ports)))
    finish(rr,paths,['case','pulse','initial_flux','electric_scale','staggered_mass','hop','seam_phase_rad','relative_seam_hop','duration'],'electric links' if KEY=='string' else 'quadrature' if KEY=='order' else 'probability')
if __name__=='__main__': {'forecast':forecast,'score':score}[sys.argv[1]]()
