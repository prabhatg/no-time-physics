"""Compare two genuine growth histories after erasing or preserving birth labels."""
import numpy as np
from irregular import specimen,stem,Graph,SOURCE,H
from meter import gaps,cfg,p,cdf,kernel,bins,reference,convolution
from output import save_table,axes,finish
def marker_target(k):
    names=[SOURCE]+[f'v{i}' for i in range(1,k)]+[H]
    return Graph(list(zip(names,names[1:])))
def rod(g):
    active={SOURCE};seen=set(active);d=0
    while active:
        if set(g.terminal)&active:return d
        active={v for u in active for v in g.out[u]+g.back[u]}-seen
        seen|=active;d+=1
    raise ValueError('disconnected specimen')
rows=[]
for seed in (17,41,73):
 for d in (1,2):
    tail=specimen(seed,d)
    twins=[]
    for i,j in ((2,3),(3,2)):
        g,marks,k=stem(tail,i,j)
        paths=g.lengths()
        mass=convolution(paths,H,0)[0].real.sum()
        pa=sum(kernel(k,0.,lo,hi)[0].real for lo,hi in zip(bins,bins[1:]))
        pb=reference(marker_target(k),0)[:,0].sum().real
        row=dict(seed=seed,depth=d,first_split=i,second_split=j,first_mark=k,num_marks=len(marks),
                 home_capture=p*mass,rod=rod(g),marked_before_trigger=pb,forecast_marker=pa)
        for mat,gap in gaps.items():
            z=convolution(paths,H,(1-cfg['lambda_travel'])*gap)[0].sum()/mass
            row[mat+'_real']=z.real;row[mat+'_imag']=z.imag
        twins.append((g,paths,row));rows.append(row)
    assert twins[0][0].edges==twins[1][0].edges and twins[0][1]==twins[1][1]
    for name in ('rod','home_capture',*[mat+'_'+p for mat in gaps for p in ['real','imag']]):
        assert abs(twins[0][2][name]-twins[1][2][name])<1e-10
    assert all(abs(row['marked_before_trigger']-row['forecast_marker'])<1e-9 for _,__,row in twins)
save_table('observations.csv',rows)
fig,ax=axes()
rr=[r for r in rows if r['seed']==41 and r['depth']==2]
ax.bar(['2 then 3','3 then 2'],[r['marked_before_trigger'] for r in rr],color=['#366c88','#af6145'])
finish(fig,ax,'A retained mark distinguishes growth histories with the same final graph','Serial productions before the same irregular tail','Probability of passing a mark by the finite trigger')
