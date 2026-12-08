"""Carry path-tagged spin phases and launch weight over the entire grown DAG."""
import cmath
from growth import grow,START,END
from output import save_table,axes,finish

def fringe(g,omega):
    P={v:0. for v in g.vertices}
    C={v:0j for v in g.vertices}
    P[START],C[START]=1.,1.
    rotation=cmath.exp(1j*omega)
    for u in g.order:
        outgoing=g.forward[u]
        for v in outgoing:
            P[v]+=P[u]/len(outgoing)
            C[v]+=rotation*C[u]/len(outgoing)
    return P[END],C[END]

rows=[]
for delta in (0,1,2):
    for n in (0,1,2):
        g=grow(n,root=(2,2+delta))
        H=g.depth[END]
        for material,omega in [('A',.07),('B',.19),('exchange',.12)]:
            P,z=fringe(g,omega)
            L=2*2**n
            U=(2+delta)*2**n
            predicted=(cmath.exp(1j*omega*L)+cmath.exp(1j*omega*U))/2
            rival=cmath.exp(1j*omega*H)
            rows.append(dict(extra_segments=delta,refinements=n,material=material,omega=omega,
                             terminal_probability=P,short_path=L,long_path=U,height=H,
                             fringe_real=z.real,fringe_imag=z.imag,visibility=abs(z),
                             prob_plus_X=(1+z.real)/2,prob_plus_Y=(1+z.imag)/2,
                             mixture_error=abs(z-predicted),height_error=abs(z-rival)))
save_table('observations.csv',rows)
assert all(abs(r['terminal_probability']-1)<1e-12 and r['mixture_error']<1e-10 for r in rows)
assert all(r['height_error']<.01 for r in rows if r['extra_segments']==0)
assert all(r['height_error']>.1 for r in rows if r['extra_segments']==2 and r['refinements']==2)
fig,ax=axes()
for material in ('A','B','exchange'):
    ss=[r for r in rows if r['extra_segments']==2 and r['material']==material]
    ax.plot([r['height'] for r in ss],[r['height_error'] for r in ss],'o-',label=material)
finish(fig,ax,'A common exit event retains a distribution of clock phases','Longest route [links]','Complex-fringe error of height clock')
