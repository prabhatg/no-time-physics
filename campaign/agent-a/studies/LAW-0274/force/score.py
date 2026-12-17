"""Point profile at the locked wavelength, relative to Newtonian torque."""
import csv
import itertools
from flint import arb as R, ctx
ctx.prec=160
A=R(1)/3
L=R("52.324661432")
with open("lee.csv") as f:
    rows={int(r[0]):tuple(map(R,r[1:3])) for r in list(csv.reader(f))[1:] if 40<=float(r[0])<=71}

def estimate(z=L, u=50, v=56, linear=False, shifts=(0,)*6):
    h,j,*es = shifts
    low=R(u)+R(h)/2
    high=R(v)+R(j)/2
    x=(z-low)/(high-low) if linear else (z/low).log()/(high/low).log()
    assert 0<x<1
    def avg(a,b):
        return a+x*(b-a) if linear else (a.log()+x*(b/a).log()).exp()
    return tuple(avg(a+R(i)/2000,b+R(j)/2000)
                 for a,b,i,j in zip(rows[u],rows[v],es[::2],es[1::2]))

def score(h,s):
    return A*(h-A/2)/s**2

def report(label,*args):
    print(label,*(f"{float(x):.8f}" for x in args))

print("profile alpha_hat sigma lower95 upper95 logLR LR")
for linear in (False,True):
    h,s=estimate(linear=linear)
    ll=score(h,s)
    report("linear" if linear else "loglog",h,s,h-R("1.959964")*s,h+R("1.959964")*s,ll,ll.exp())
    assert ll<0
    if not linear:
        x=(L/50).log()/(R(56)/50).log()
        chi=R('273.30')+R('.19')*x
        report("inferred null chi2, fixed chi2",chi+(h/s)**2,chi+((h-A)/s)**2)
for shifts in ((0,),(1,-1)):
    vals=[score(*estimate(shifts=t)) for t in itertools.product(*([shifts]*2+[(1,-1)]*4))]
    report("ordinate rounding corners" if shifts==(0,) else "also range rounding corners",min(vals),max(vals))
print("deleted knot (um), reconstructed alpha_hat sigma, errors in sigma and fractional width")
for l,m,n in zip(sorted(rows),sorted(rows)[1:],sorted(rows)[2:]):
    h,s=estimate(R(m),l,n)
    b,q=rows[m]
    report(str(m),h,s,(h-b)/q,s/q-1)
