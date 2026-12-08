"""Validate a simultaneous four-coordinate collision of an event-triggered receiver."""
import argparse
import csv
from fractions import Fraction as F
from itertools import combinations
import os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

from lyapunov import GUARD, raw, route_data


HERE = Path(__file__).resolve().parent
VARS = "abc"


def outward(x, side, digits=16):
    scale=10**digits
    i=-side*((-side*x.numerator*scale)//x.denominator)
    return f"{'-' if i<0 else ''}{abs(i)//scale}.{abs(i)%scale:0{digits}d}"


def inverse(columns):
    a = [list(row)+[F(i==j) for j in range(4)] for i,row in enumerate(zip(*columns))]
    for i in range(4):
        p=next((j for j in range(i,4) if a[j][i]), None)
        if p is None:
            return None
        a[i],a[p]=a[p],a[i]
        d=a[i][i]
        a[i]=[x/d for x in a[i]]
        for j in range(4):
            if j!=i:
                d=a[j][i]
                a[j]=[x-d*y for x,y in zip(a[j],a[i])]
    return [row[4:] for row in a]


def norm(mat):
    return max(sum(abs(x) for x in row) for row in mat)


def linear_system(routes, centers):
    return [route_data(r["upper"],r["lower"],center) for r,center in zip(routes,centers)]


def root_cube(data):
    residual = [x-y for x,y in zip(data[0][1],data[1][1])]
    residual_error=data[0][2]+data[1][2]
    cols=data[0][3]+[[-x for x in col] for col in data[1][3]]
    de=data[0][4]+data[1][4]
    candidates=[]
    for free in combinations(range(6),4):
        inv=inverse([cols[i] for i in free])
        if inv is not None:
            candidates.append((norm(inv),free,inv))
    if not candidates:
        raise ValueError("All trial derivative minors were singular")
    inv_norm,axes,inv=min(candidates,key=lambda z:(z[0],z[1]))
    correction=[sum(a*b for a,b in zip(row,residual)) for row in inv]
    eta=max(abs(y)+sum(abs(x) for x in row)*residual_error for y,row in zip(correction,inv))
    for exp in range(32,7,-1):
        radius=F(1,10**exp)
        # Mixed derivatives vanish between routes. For one route the bound
        # 8 c² holds for every unnormalized event effect (see the proof).
        J_error = sum(de[j]+8*data[j//3][0]**2*radius*
                      sum(i//3==j//3 for i in axes) for j in axes)
        q = inv_norm*J_error
        if q<1 and eta+q*radius<radius:
            return axes,correction,(radius,eta,q,inv_norm,residual_error)
    return axes,correction,None


def quotient(lo,hi,mlo,mhi):
    assert mlo>0
    answers=[v/m for v in (lo,hi) for m in (mlo,mhi)]
    return min(answers),max(answers)


def write(p,header,rows):
    with p.open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--routes",type=Path,default=HERE.parent/"locked.csv")
    parser.add_argument("--out",type=Path,default=HERE)
    args=parser.parse_args()
    with args.routes.open() as src:
        routes=list(csv.DictReader(src))
    assert len(routes)==2
    assert sorted([routes[0]['upper'],routes[0]['lower']]) != sorted([routes[1]['upper'],routes[1]['lower']])
    locks=[[F(r[k]) for k in VARS] for r in routes]
    centers=[v.copy() for v in locks]
    for refinement in range(4):
        data=linear_system(routes,centers)
        axes,delta,proof=root_cube(data)
        if proof:
            break
        for i,v in zip(axes,delta):
            centers[i//3][i%3] -= F(round(v*10**26),10**26)
        if max(abs(x-y) for route,base in zip(centers,locks) for x,y in zip(route,base))>F(1,10**7):
            raise ArithmeticError("Required recentering exceeds local correction limit")
    if not proof:
        raise ArithmeticError("Four-way inclusion was not established")
    radius,eta,q,inv_norm,res_err=proof
    assert radius <= GUARD
    boxrows=[]
    for i in range(6):
        center=centers[i//3][i%3]
        width=radius if i in axes else F(0)
        assert F(46,100)<=center-width<=center+width<=F(179,100)
        boxrows.append([f"R{i//3+1}.{VARS[i%3]}",str(locks[i//3][i%3]),str(center),
                        str(width),str(center-width),str(center+width)])
    receipts=[]; conditional=[]; raw_b=[]; matches=[]
    for k,(c,_,xe,_,_,x,colors) in enumerate(data):
        root_error=xe + 2*c*sum(i//3==k for i in axes)*radius
        fields=raw(x,colors,include_b=True)
        m=fields[0]; mlo,mhi=m-root_error,m+root_error
        assert mlo>=F(1,10)
        bounds=[(mlo,mhi)]+[quotient(v-root_error,v+root_error,mlo,mhi) for v in fields[1:]]
        for (lo,hi),flo,fhi in zip(bounds[1:4],(F(4,100),F(5,100),F(5,100)),(F(80,100),F(90,100),F(90,100))):
            assert flo<=lo<=hi<=fhi
        matches.append(bounds[:4]); conditional.append(bounds[4]); raw_b.append((fields[4]-root_error,fields[4]+root_error))
        receipts.append([routes[k]['route'],outward(c,1),*[v for lo,hi in bounds+[raw_b[-1]]
                                     for v in (outward(lo,-1),outward(hi,1))]])
    assert all(max(x[0],y[0])<=min(x[1],y[1]) for x,y in zip(*matches))
    def gap(b):
        a,z=sorted(b)
        return max(F(0),z[0]-a[1]),max(abs(z[1]-a[0]),abs(a[1]-z[0]))
    gl,gh=gap(conditional); rl,_=gap(raw_b)
    args.out.mkdir(exist_ok=True,parents=True)
    write(args.out/"boxes.csv","control lock center radius minimum maximum",boxrows)
    write(args.out/"bounds.csv","route inverse_lyapunov_bound F_lo F_hi Q_A_lo Q_A_hi p_A_lo p_A_hi p0_lo p0_hi Q_B_lo Q_B_hi raw_B_lo raw_B_hi",receipts)
    write(args.out/"contraction.csv","center_refinements radius inverse_derivative_bound raw_residual_error_upper displacement_upper contraction_upper slack_lower B_gap_lower B_gap_upper minimax_lower raw_gap_lower",
          [[refinement,str(radius),outward(inv_norm,1),outward(res_err,1,32),outward(eta,1,24),
            outward(q,1),outward(radius-eta-q*radius,-1,26),outward(gl,-1),outward(gh,1),outward(gl/2,-1),outward(rl,-1)]])
    print("Certified four-way first-click equality. Conditional B gap is in",
          outward(gl,-1,12),outward(gh,1,12))


if __name__=="__main__":
    main()
