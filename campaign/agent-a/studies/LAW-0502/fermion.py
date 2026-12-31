"""Nakajima et al. arXiv:1507.02223v2. Figs. 2,3,4 and Eq. (1), in fermion.md.
No figure files required. Numeric results rounded consistently on Python 3.12."""
import math as m
from statistics import NormalDist
from itertools import product

R = 174/171                  # nominal mass ratio, heavy support
H = 4*R
obs = [("cRM20",.94,.07),("slide",.94,.04)]
# Retrospective contrasts, 2 Yb series, reserve two more contrasts in family 1.
N=NormalDist()
z=N.inv_cdf(1-.05/(3*4*2))
def data():
    print("Fermion pump displacements, d=532 nm, recoil in 174Yb units")
    print("working critical %.6f"%z)
    for lab,v,u in obs:
        print(lab,"nm %.3f +/- %.3f  residual(unit)/sd %.3f  sd90(ZERO v ONE) %.5f"%
              (532*v,532*u,(v-1)/u,1/(z+N.inv_cdf(.9))))
    # digitized, 1224 x 1584 pixel pages in preprint
    print("Fig3a position/d after 1..5 cycles, per-cycle from origin at 5")
    for label,rows in [('forward',[269,234,198,187,146]),('reverse',[334,357,387,422,457]),
                       ('modified',[269,234,205,180,164]),('zero',[304,305,304,312,299])]:
        values=[(296.5-y)*8/(423-170) for y in rows]
        print(label,' '.join('%.3f'%v for v in values),' endpoint/5 %.4f'%(values[-1]/5))
    print("Fig4a time scan (2 cycles), Fig4b temperature scan (5 cycles)")
    for lab,base,scale,rows in [('4a',347.,188.,[251,242,198,201.5,165.5,162,171.5,161.5,155]),
                                ('4b',347.,205.,[148,165,211.5,218,271,260.5,262])]:
        print(lab,' '.join('%.4f'%((base-y)/scale) for y in rows))
    print('author Dmin, pitchH/d, pitchH (nm), implied kinetic/gap ratio')
    for w in [1.6,2.4]:
        print('%.2f %.6f %.3f %.5f'%(w,m.sqrt(H/w),532*m.sqrt(H/w),H/w))
    print("Fig4 exploratory endpoints, conditional fixed readouts. H uses modeled gaps.")
    for lab,w,v,u in [('60ms',1.6,192/188,19/188),('33nK',2.4,199/205,15.5/205)]:
        fixed=m.sqrt(H/w)
        print(lab,'raw %.5f +/- %.5f z1 %.4f z0 %.4f zH %.4f'%(v,u,(v-1)/u,v/u,(v-fixed)/u))
        for name,h in [('zero',0.),('gap',fixed)]:
            print(name, 'conditional logL1/L_alt %.4f sd90 %.5f'%(
                  ((v-h)**2-(v-1)**2)/(2*u*u),abs(1-h)/(z+N.inv_cdf(.9))))
    # Sensitivity only: if the Landau-Zener speed scale in the paper were unchanged
    print("Landau-Zener 6ms rescaled %.5f ms, compensation factor %.4f"%(
        6*(1.6/H)**2, (5.1/6)*(H/1.6)**2))

def calc_gap(s,l,phi,n=9,r=R):
    # At the Brillouin edge, p = (2*j+1)*pi*hbar/d with j=-n,...,n-1
    diag=[r*(2*j+1)**2-(s+l)/2 for j in range(-n,n)]
    b=-l*complex(m.cos(2*phi),m.sin(2*phi))/4
    c=-s/4
    def less(E):
        # Hermitian LDL* banded elimination. Inertia = number of eigenvalues below E.
        count=0
        a=diag[0]-E
        h=b
        tail=0.
        for i in range(2*n):
            if abs(a)<1e-15: a=-1e-15
            count+=int(a<0)
            if i==2*n-1: break
            a,tail,h=(diag[i+1]-E-tail-abs(h)**2/a, c*c/a, b-c*h.conjugate()/a)
        return count
    def eig(j):
        lo,hi=-(s+l+1),10.
        assert less(lo)==0 and less(hi)>=2
        for _ in range(49):
            e=(lo+hi)/2
            if less(e)<=j: lo=e
            else: hi=e
        return (lo+hi)/2
    return eig(1)-eig(0)

def solve():
    assert abs(calc_gap(0,0,0))<1e-10
    # 2x2 truncation: gap is l/2, regardless of s.
    assert abs(calc_gap(20,30,.39,1)-15)<1e-10
    print('Gap H=%.7f'%H)
    print('Vs Vl  min(6,9,13) max(9) pitchH/d, min(equal mass), +/-10pct grid extrema')
    for s,l in [(20,30),(0,40),(30,30),(25,30)]:
        fine=[calc_gap(s,l,i*m.pi/128) for i in range(65)]
        ns=[calc_gap(s,l,m.pi/4,n) for n in (6,9,13)]
        assert abs(ns[1]-ns[2])<1e-8
        assert abs(ns[1]-min(fine))<1e-8
        assert abs(min(fine)-min(fine[::4]))<1e-8
        vals=[calc_gap(s*x,l*y,m.pi/4) for x,y in product([.9,1.,1.1],repeat=2)]
        print(s,l,*['%.7f'%v for v in (*ns,max(fine),m.sqrt(H/ns[1]),
                                        calc_gap(s,l,m.pi/4,r=1),min(vals),max(vals))])
    print('gap grid refinement 16/64 and cutoff 9/13 agree at 1e-8')
if __name__=='__main__':
    data()
    solve()
