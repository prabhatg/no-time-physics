"""Respond to a conserved scalar pair on locally marked graph motifs."""
from growth import grow,END
from linear import conduct
from output import save_table,axes,finish
rows=[]
for n in (0,1,2,3):
    for kind,production in [('baseline',(2,)),('serial',(3,)),('split',(2,2))]:
        g=grow(n,root=(2,3),marker=production)
        Rmark=1/sum(1/L for L in production)
        R=1/(1/(1+Rmark)+1/3)
        for q in (-1.,0.,1.):
            V,residual=conduct(g,q)
            shift=V-1.5*q
            rows.append(dict(marker=kind,refinements=n,source=q,sink=-q,interior_events=len(g.vertices)-2,
                             links=len(g.edges),height=g.depth[END],terminal_drop=V,reference_drop=1.5*q,
                             signed_shift=shift,series_parallel_forecast=R*q,max_source_residual=residual))
save_table('observations.csv',rows)
assert all(abs(r['terminal_drop']-r['series_parallel_forecast'])<1e-9 and r['max_source_residual']<1e-9 for r in rows)
assert all(r['signed_shift']>.1 for r in rows if r['marker']=='serial' and r['source']==1)
assert all(r['signed_shift']<-.1 for r in rows if r['marker']=='split' and r['source']==1)
assert len({r['interior_events'] for r in rows if r['refinements']==0 and r['marker']!='baseline'})==1
fig,ax=axes()
for kind in ('baseline','serial','split'):
    ss=[r for r in rows if r['source']==1 and r['marker']==kind]
    ax.plot([r['refinements'] for r in ss],[r['signed_shift'] for r in ss],'o-',label=kind)
finish(fig,ax,'A material rewrite changes the signed scalar reading','Uniform refinements after the local rewrite','Terminal potential minus baseline [unit current × resistance]')
