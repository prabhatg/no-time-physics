"""Compare first-passage time on an undirected network with directed causal height."""
import math
from growth import grow,END
from linear import conduct,passage
from output import save_table,axes,finish
std=grow(1,2)
cal=std.depth[END]/math.sqrt(sum(passage(std))/2)
rows=[]
for b in (1,2,3,0):
    for n in (range(1,5) if b else range(3)):
        g=grow(n,b or 2,root=None if b else (2,4))
        H=g.depth[END]
        forward,back=passage(g)
        R,res=conduct(g,1.)
        E=len(g.edges)
        estimate=cal*math.sqrt((forward+back)/2)
        predicted_R=(2/b)**n if b else 4/3
        predicted_E=(2*b)**n if b else 6*4**n
        rows.append(dict(family='homogeneous' if b else 'unequal_arms',branches=b or 2,
                         budget=n,height=H,links=E,expected_forward=forward,expected_return=back,
                         R=R,forecast_R=predicted_R,forecast_links=predicted_E,calibration=cal,
                         diffusion_reading=estimate,relative_height_error=estimate/H-1,
                         relative_commute_residual=(forward+back)/(2*E*R)-1,
                         log_link_over_log_height=math.log(E)/math.log(H)))
save_table('observations.csv',rows)
assert all(abs(r['R']-r['forecast_R'])<1e-9 and r['links']==r['forecast_links']
           and abs(r['relative_commute_residual'])<1e-8 for r in rows)
assert all(abs(r['relative_height_error'])<1e-8 for r in rows if r['family']=='homogeneous')
assert all(abs(r['relative_height_error'])>.1 for r in rows if r['family']=='unequal_arms')
d={r['branches']:r['log_link_over_log_height'] for r in rows if r['family']=='homogeneous' and r['budget']==4}
assert d[3]-d[2]>.5
fig,ax=axes()
for fam,b,label in [('homogeneous',1,'Single chain'),('homogeneous',2,'2 branches'),('homogeneous',3,'3 branches'),('unequal_arms',2,'Unequal arms')]:
    ss=[r for r in rows if r['family']==fam and r['branches']==b]
    ax.plot([r['height'] for r in ss],[r['diffusion_reading']/r['height'] for r in ss],'o-',label=label)
finish(fig,ax,'Diffusion time as a clock for the generated order','Height [elementary links]','Diffusion clock / causal height')
