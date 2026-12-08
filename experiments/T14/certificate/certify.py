"""Prove a simultaneous finite-receiver A-record collision by rational contraction."""
import argparse
import csv
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from propagate import GATE, integer_network, propagate
from distance import lock_marginal, root_distances

HERE = Path(__file__).resolve().parent
HESSIAN = 4 * GATE**2
STEP = F(1, 10**12)
AXES = ("a", "b", "c")


def outward(value, side, digits=20):
    scale = 10**digits
    k = -side * ((-side * value.numerator * scale) // value.denominator)
    whole, frac = divmod(abs(k), scale)
    return f"{'-' if k<0 else ''}{whole}.{frac:0{digits}d}"


def inf_norm(matrix):
    return max(sum(abs(v) for v in row) for row in matrix)


def inverse(matrix):
    n = len(matrix)
    aug = [row.copy()+[F(int(i == j)) for j in range(n)] for i,row in enumerate(matrix)]
    for i in range(n):
        nonzero = next((k for k in range(i,n) if aug[k][i]),None)
        if nonzero is None:
            return None
        aug[i], aug[nonzero] = aug[nonzero], aug[i]
        diag = aug[i][i]
        aug[i] = [v/diag for v in aug[i]]
        for k in range(n):
            if k != i:
                factor = aug[k][i]
                aug[k] = [a-factor*b for a,b in zip(aug[k],aug[i])]
    return [row[n:] for row in aug]


def observable_error(state_error):
    return (2+state_error)*state_error


def parity_check(arms, controls):
    # Color the exact nonzero-Hamiltonian graph from the localized real launch.
    neighbours, _, _ = integer_network(*arms, controls)
    colors = {0: 1}
    stack = [0]
    while stack:
        a = stack.pop()
        for b, weight in neighbours[a]:
            assert weight != 0
            if b in colors:
                assert colors[a] == -colors[b]
            else:
                colors[b] = -colors[a]
                stack.append(b)
    assert len(colors) == len(neighbours)
    assert all(colors[i] == -colors[i+1] == -colors[i+2]
               for i in range(0,len(neighbours),3))
    return len(colors)


def jacobian(geometries, controls):
    columns, errors = [], []
    for route, arms in enumerate(geometries):
        for i in range(3):
            lo, hi = controls[route].copy(), controls[route].copy()
            lo[i] -= STEP
            hi[i] += STEP
            lv, le = propagate(*arms, lo)
            hv, he = propagate(*arms, hi)
            sign = 1 if route==0 else -1
            columns.append([sign*(y-x)/(2*STEP) for x,y in zip(lv,hv)])
            # A symmetric secant samples the mean derivative on [-h,h].
            # Its deviation from the central derivative is <= M*h/2.
            errors.append(HESSIAN*STEP/2 + (observable_error(le)+observable_error(he))/(2*STEP))
    return columns, errors


def select_axes(columns):
    candidates=[]
    for axes in combinations(range(6),4):
        matrix=[list(row) for row in zip(*(columns[i] for i in axes))]
        inv=inverse(matrix)
        if inv is not None:
            candidates.append((inf_norm(inv),axes,inv))
    if not candidates:
        raise ValueError("No nonsingular rational secant minor.")
    return min(candidates,key=lambda item:(item[0],item[1]))


def contraction(axes, inv, columns_error, residual, residual_err):
    # Compute ||C F(center)||∞ including all errors in BOTH route propagations.
    eta = max(abs(sum(a*b for a,b in zip(row,residual)))
              + sum(abs(a) for a in row)*residual_err for row in inv)
    for exponent in range(24,1,-1):
        radius=F(1,10**exponent)
        row_distance=0
        for i in axes:
            # Every cross-route mixed derivative of the difference is zero.
            count=sum(j//3==i//3 for j in axes)
            row_distance += columns_error[i] + count*HESSIAN*radius
        q=inf_norm(inv)*row_distance
        if q < 1 and eta+q*radius < radius:
            return radius,eta,q
    raise ValueError("Contraction or inclusion failed on all attempted boxes.")


def enclosure(center, error):
    return center-error,center+error


def ratio(numer, denom):
    assert denom[0] > 0
    r = [a/b for a in numer for b in denom]
    return min(r),max(r)


def write(path,header,rows):
    with path.open("w") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--routes",type=Path,default=HERE.parent/"locked.csv")
    ap.add_argument("--out",type=Path,default=HERE)
    args=ap.parse_args()
    with args.routes.open() as inp:
        rows=list(csv.DictReader(inp))
    assert len(rows)==2
    arms=[(r["upper"],r["lower"]) for r in rows]
    assert all(sorted(word)==sorted("AB.") for pair in arms for word in pair)
    assert tuple(sorted(arms[0])) != tuple(sorted(arms[1]))
    controls=[[F(row[s]) for s in AXES] for row in rows]
    for a,c in zip(arms,controls):
        parity_check(a,c)
    columns,col_err=jacobian(arms,controls)
    inv_norm,axes,inv=select_axes(columns)
    central=[propagate(*geom,vals) for geom,vals in zip(arms,controls)]
    resid=[a-b for a,b in zip(central[0][0],central[1][0])]
    center_err=sum(observable_error(e) for _,e in central)
    rad,eta,q=contraction(axes,inv,col_err,resid,center_err)
    for i in range(6):
        base = controls[i//3][i%3]
        half = rad if i in axes else 0
        assert F(46,100) <= base-half <= base+half <= F(179,100)
    # Only after proving root existence do we evaluate SIGNED B. It never
    # enters difference derivatives, coordinate choice, or contraction checks.
    scores, b_ranges, raw_b_ranges, marginals=[], [], [], []
    cross_ranges, lock_raw, lock_distance_error=[], [], F(0)
    for ir,(geom,ctrl) in enumerate(zip(arms,controls)):
        raw,prop_error=propagate(*geom,ctrl,include_b=True,include_ab=True)
        variable_count=sum(i//3==ir for i in axes)
        delta=observable_error(prop_error+GATE*variable_count*rad)
        mass=enclosure(raw[0],delta)
        assert mass[0] >= F(1,10)
        intervals=[mass]+[ratio(enclosure(x,delta),mass) for x in raw[1:]]
        _,qa,pa,pzero,qb,xab=intervals
        assert F(4,100) <= qa[0] <= qa[1] <= F(80,100)
        assert F(5,100) <= pa[0] <= pa[1] <= F(90,100)
        assert F(5,100) <= pzero[0] <= pzero[1] <= F(90,100)
        raw_b=enclosure(raw[4],delta)
        raw_b_ranges.append(raw_b)
        scores.append([rows[ir]["route"],*geom,*[v for bounds in [*intervals,raw_b] for v in
                       (outward(bounds[0],-1),outward(bounds[1],1))]])
        b_ranges.append(qb)
        cross_ranges.append(xab)
        lock_raw.append(raw)
        # For normalized marginals the trace-distance error is <= delta/m_min.
        lock_delta=observable_error(prop_error)
        lock_distance_error += lock_delta/(raw[0]-lock_delta)
        # At exact equality these entries determine the S+A two-mode marginal.
        # m−n_A−n_B evaluates the raw S population projector on the same trial state.
        source=ratio(enclosure(raw[0]-raw[2]-raw[3],delta),mass)
        im_as=(-qa[1]/2,-qa[0]/2)
        fail=(1-mass[1],1-mass[0])
        marginals.append([rows[ir]["route"],*[v for box in (pzero,pa,source,im_as,fail)
            for v in (outward(box[0],-1),outward(box[1],1))],0,0])
    for i in range(4):
        # The independent per-route enclosures must contain a common root reading.
        assert max(F(row[3+2*i]) for row in scores) <= min(F(row[4+2*i]) for row in scores)
    local_lock=lock_marginal(*lock_raw,lock_distance_error)
    sb_root, joint_root=root_distances(*b_ranges,*cross_ranges)
    b_ranges.sort()
    gap=max(F(0),b_ranges[1][0]-b_ranges[0][1])
    raw_b_ranges.sort()
    raw_b_gap=max(F(0),raw_b_ranges[1][0]-raw_b_ranges[0][1])
    axes_labels=[f"{rows[i//3]['route']}.{AXES[i%3]}" for i in range(6)]
    args.out.mkdir(exist_ok=True,parents=True)
    write(args.out/"center_jacobian.csv","control residual secant_lo secant_hi derivative_error_upper",
          [[axes_labels[i],name,outward(columns[i][j],-1),outward(columns[i][j],1),outward(col_err[i],1)]
           for i in range(6) for j,name in enumerate(("mass","Q_A_numerator","p_A_numerator","A_analyzer_zero_numerator"))])
    write(args.out/"boxes.csv","control free center radius lo hi",
          [[axes_labels[i],int(i in axes),str(controls[i//3][i%3]),
            str(rad if i in axes else 0),str(controls[i//3][i%3]-(rad if i in axes else 0)),
            str(controls[i//3][i%3]+(rad if i in axes else 0))] for i in range(6)])
    write(args.out/"bounds.csv","route upper lower mass_lo mass_hi Q_A_lo Q_A_hi p_A_lo p_A_hi p_zero_lo p_zero_hi Q_B_lo Q_B_hi X_AB_lo X_AB_hi s_B_lo s_B_hi",scores)
    write(args.out/"distance.csv","settings accepted_state_or_measurement metric lo hi",
          [[key,who,metric,outward(v[0],-1,26),outward(v[1],1,26)] for key,who,metric,v in (
              ("decimal_lock","S+A","trace_distance",local_lock),
              ("exact_root","S+A","trace_distance",(F(0),F(0))),
              ("exact_root","S+B","trace_distance",sb_root),
              ("exact_root","signed_B_analyzer","total_variation",sb_root),
              ("exact_root","S+A+B","trace_distance",joint_root))])
    write(args.out/"marginal.csv","route P_vac_lo P_vac_hi P_A_lo P_A_hi P_S_lo P_S_hi Im_rho_AS_lo Im_rho_AS_hi reject_mass_lo reject_mass_hi Re_rho_AS P_S_and_A",marginals)
    write(args.out/"contraction.csv","free_1 free_2 free_3 free_4 inverse_norm_upper residual_max_upper eta_upper q_upper radius inclusion_slack_lower B_gap_lower minimax_lower raw_B_gap_lower",
          [[*(axes_labels[i] for i in axes),outward(inv_norm,1),
            outward(max(map(abs,resid))+center_err,1),outward(eta,1),outward(q,1),str(rad),
            outward(rad-eta-q*rad,-1,25),outward(gap,-1),outward(gap/2,-1),outward(raw_b_gap,-1)]])
    print("Certified collision of mass and the position-traced, accepted S+A marginal. Lower bound on B gap:",outward(gap,-1,12))


if __name__=="__main__":
    main()
