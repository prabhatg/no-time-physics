"""Pulse propagation, directed path recursion and independent reversible rod counts."""
import heapq
from irregular import specimen,Graph,SOURCE,H,B
from output import save_table,axes,finish
def face(g,bidirectional):
    reached=set([SOURCE]);front={SOURCE};n=0
    while front:
        if 'E' in front:return n
        candidates={v for u in front for v in (g.out[u]+g.back[u] if bidirectional else g.out[u])}
        front=candidates-reached
        reached|=front;n+=1
    raise ValueError('No terminal signal')
def distance(g):
    bound={SOURCE:0};q=[(0,SOURCE)]
    while q:
        d,u=heapq.heappop(q)
        if u=='E':return d
        if bound[u]!=d:continue
        for v in g.out[u]+g.back[u]:
            if d+1<bound.get(v,float('inf')):
                bound[v]=d+1;heapq.heappush(q,(d+1,v))
def study(seed,d):
    rr=[]
    for orient in ('H-B','B-H'):
        gr=specimen(seed,d,orient)
        g=Graph([(u,'E' if v in (H,B) else v) for u,v in gr.edges])
        best={u:float('inf') for u in g.nodes};best[SOURCE]=0
        for u in g.order:
            for v in g.out[u]:best[v]=min(best[v],best[u]+1)
        rod=distance(g);out=face(g,False)
        rr.append(dict(seed=seed,depth=d,orientation=orient,directed_front=out,echo_ticks=2*out,
                       reversible_front=face(g,True),rod=rod,directed_recursion=best['E'],radar_minus_rod=out-rod))
    return rr
rows=[r for seed,d in [(0,0)]+[(s,n) for s in (17,41,73) for n in (1,2)] for r in study(seed,d)]
save_table('observations.csv',rows)
assert all(r['reversible_front']==r['rod'] and r['directed_recursion']==r['directed_front'] for r in rows)
assert all(r['directed_front']==4 and r['rod']==3 for r in rows if r['depth']==0 and r['orientation']=='B-H')
fig,ax=axes()
for orient in ('H-B','B-H'):
 rr=[r for r in rows if r['depth']==2 and r['orientation']==orient]
 ax.plot([r['seed'] for r in rr],[r['radar_minus_rod'] for r in rr],'o-',label=orient)
finish(fig,ax,'Changing causal orientation while keeping the mechanical rod network','Local production seed, depth 2','Directed radar minus reversible rod [links]')
