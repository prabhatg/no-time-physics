"""Exploratory after the score. Central values and independent standard errors."""
from math import hypot
def show(label,x,u):
    print(f'{label:18} {1e9*x:+13.7f} ± {1e9*u:12.7f} ppb  z={x/u:+.6f}')

show('2003 residual',-278/512671443186,915/512671443186)
lo,hi=546466918577,546466918493
R=(hi/lo)**2
show('2007 fast/slow',(hi-lo)*(hi+lo)/lo**2,2*R*hypot(98/hi,108/lo))
for label,a,p,r,t in [('2009 product',(384228270,48),(777204676,200),(546455144.8,.4),(546474962.7,.4)),
                      ('2014 product',(384225534.98,1.6),(777210326.98,1.25),(546455143,.43),(546474960.7,.43))]:
    R=a[0]*p[0]/(r[0]*t[0])
    show(label,R-1,R*hypot(*(s/x for x,s in (a,p,r,t))))
