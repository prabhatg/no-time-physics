"""Compare two order readers with an independent rod walking unit graph links."""
from growth import grow,reach,START,END
from output import save_table,axes,finish
rows=[]
for n in (3,4,5):
    g=grow(n)
    H=g.depth[END]
    arms=[g.outer_path(i) for i in (0,1)]
    undirected={u:g.forward[u]+g.back[u] for u in g.vertices}
    for tag,j in [('one_link',1),('quarter',H//4),('middle',H//2),('late',3*H//4),('coincident',H//2)]:
        u,v=arms[0][j],arms[0 if tag=='coincident' else 1][j]
        d=reach(undirected,u)[v]
        pu,pv=reach(g.back,u),reach(g.back,v)
        fu,fv=reach(g.forward,u),reach(g.forward,v)
        past=set(pu)&set(pv)
        future=set(fu)&set(fv)
        a=max(past,key=g.depth.__getitem__)
        b=min(future,key=g.depth.__getitem__)
        enclosure=g.depth[b]-g.depth[a]
        tips=min(pu[a]+pv[a],fu[b]+fv[b])
        inc=(v not in fu and v not in pu)
        if tag!='coincident':
            assert inc and a==START and b==END
        rows.append(dict(budget=n,case=tag,j=j,height=H,vertex_A=u,vertex_B=v,incomparable=inc,
                         common_past=len(past),common_future=len(future),lower_tip=a,upper_tip=b,
                         rod_links=d,enclosing_clock=enclosure,two_tip_ruler=tips,
                         enclosing_error_over_H=(enclosure-d)/H,two_tip_error_over_H=(tips-d)/H))
save_table('observations.csv',rows)
assert all(r['two_tip_error_over_H']==0 for r in rows)
assert all(r['enclosing_error_over_H']>=.25 for r in rows if r['j']==1 and r['budget']==5)
fig,ax=axes()
ss=[r for r in rows if r['budget']==5 and r['case']!='coincident']
for k,label,s in [('enclosing_clock','Enclosing interval','o--'),('rod_links','Shortest rod path','s-'),('two_tip_ruler','Two-tip reader','x:')]:
    ax.plot([r['j'] for r in ss],[r[k] for r in ss],s,label=label)
finish(fig,ax,'One enclosing interval contains distinct spatial rod readings','Depth of selected incomparable events [links]','Inferred separation [links]')
