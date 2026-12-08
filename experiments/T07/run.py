"""T07. All frequencies and pulse parameters are dimensionless in J=ℏ=1."""
import argparse
import csv
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import block_diag, eigh, expm, solve_continuous_lyapunov

RATES = {"A": (1, 2/3), "B": (2, 1.)}
TARGET = 0.2


def save(out, name, columns, rows):
    with (out / name).open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(columns.split())
        for row in rows:
            writer.writerow([format(x, ".17g") if isinstance(x, (float, np.floating)) else x for x in row])


def calibration(out):
    rows, rates, errors = [], {}, []
    for probe, (_, g) in RATES.items():
        samples = []
        for u in (0., .25, .5):
            state = expm(-1j*u*np.array([[0.,g],[g,0.]]))[:,0]
            coherence = state[1] * state[0].conjugate()
            samples.append((u, -2*coherence.imag, 2*coherence.real, abs(state[1])**2))
        rate = np.arcsin(samples[1][1]) / (2*samples[1][0])
        rates[probe] = rate
        for u, q, x, pop in samples:
            predicted = np.sin(2*rate*u)
            errors.append(abs(q-predicted))
            rows.append((probe,u,q,x,pop,rate,predicted,q-predicted))
    save(out, "calibration.csv", "probe u Q X population fitted_rate predicted_Q residual",rows)
    return rates, max(errors)


def network(upper, lower, v):
    labels, edges = [".","."], []
    for arm_id, arm in enumerate((upper,lower)):
        previous = 0
        for k, label in enumerate(arm):
            node = len(labels)
            labels.append(label)
            edges.append((previous, node, v if (arm_id,k)==(0,0) else 1.))
            previous = node
        edges.append((previous,1,1.))
    adjacency = np.zeros((len(labels),len(labels)))
    for a,b,w in edges:
        adjacency[a,b] = adjacency[b,a] = -w
    local = []
    for label in labels:
        h = np.zeros((3,3))
        if label in RATES:
            j,g = RATES[label]
            h[0,j] = h[j,0] = g
        local.append(h)
    h = np.kron(adjacency,np.eye(3)) + block_diag(*local)
    return h


def balance(upper,lower,v):
    h = network(upper,lower,v)
    e, w = eigh(h)
    bright = []
    for ix in np.split(np.arange(len(e)), np.where(np.diff(e)>1e-10)[0]+1):
        space = w[:,ix]
        _, singular, vh = np.linalg.svd(space[3:6],full_matrices=False)
        bright.append(space @ vh[singular>1e-10].T)
    basis = np.column_stack(bright)
    port = basis[3:6]
    launch = basis[0]
    k = -1j*basis.T@h@basis - port.T@port/2
    x = solve_continuous_lyapunov(k,-np.outer(launch,launch))
    return port@x@port.T, 1.-launch@launch


def qa(upper,lower,v):
    matrix, _ = balance(upper,lower,v)
    return -2*matrix[1,0].imag/matrix.trace().real


def timed(upper,lower,v):
    # Independent full-basis construction in the generator, then integrate deposited flux.
    n = 3*(2+len(upper)+len(lower))
    k = np.zeros((n,n),complex)
    node = 2
    for arm_no,arm in enumerate((upper,lower)):
        walk = [0,*range(node,node+len(arm)),1]
        for ix,(a,b) in enumerate(zip(walk,walk[1:])):
            w = v if arm_no==0 and ix==0 else 1.
            for j in range(3):
                k[3*a+j,3*b+j] = k[3*b+j,3*a+j] = 1j*w
        for ix,label in enumerate(arm,node):
            if label in RATES:
                j,g = RATES[label]
                k[3*ix,3*ix+j] = k[3*ix+j,3*ix] = -1j*g
        node += len(arm)
    k[np.arange(3,6),np.arange(3,6)] -= .5
    matrices = np.zeros((3,3,n,n),complex)
    nodes,weights = np.polynomial.legendre.leggauss(16)
    for station,weight in zip(nodes,weights):
        p = expm(k*((1+station)/2))[3:6]
        matrices += (weight/2)*np.einsum("ia,jb->ijba",p,p.conj())
    step = expm(k)
    for _ in range(16):
        matrices += step.conj().T@matrices@step
        step = step@step
    return matrices[:,:,0,0], np.linalg.norm(step[:,0])**2


def select(out, forecast, inferred):
    words = ("AB.","A.B",".AB","BA.","B.A",".BA")
    pairs = [("AB","AB."),("AB",".BA"),("BA","BA."),("BA",".AB"),
             ("AB",".AB"),("BA",".BA"),("AB","A.B"),("BA","B.A")]
    pairs += list(product(words,("AB","BA"))) + list(product(words,words))
    logs, locks = [], []
    def observe(upper,lower,v,stage):
        q = qa(upper,lower,v)
        logs.append((upper,lower,v,stage,q,q-TARGET))
        return q-TARGET
    for upper,lower in pairs:
        grid = np.arange(6,41)/20
        vals = [observe(upper,lower,x,"grid") for x in grid]
        for lo,hi,fl,fh in zip(grid,grid[1:],vals,vals[1:]):
            if fl*fh>=0:
                continue
            wide = (lo,hi,fl,fh)
            while hi-lo>=2e-13:
                mid = (lo+hi)/2
                fm = observe(upper,lower,mid,"bisect")
                if fl*fm<=0:
                    hi,fh = mid,fm
                else:
                    lo,fl = mid,fm
                if hi-lo>=1e-9:
                    wide = (lo,hi,fl,fh)
            v = (lo+hi)/2
            if abs(v-1)>1e-4:
                locks.append((f"R{len(locks)+1}",upper,lower,v,lo,hi,fl,fh,*wide,inferred,forecast))
                break
        if len(locks)==2:
            break
    save(out,"selection_A_only.csv","upper lower v stage Q_A Q_A_minus_target",logs)
    save(out,"locked.csv","route upper lower v fine_lo fine_hi residual_lo residual_hi wide_lo wide_hi wide_residual_lo wide_residual_hi u_A B_prediction",locks)
    return locks


def continuity(upper,lower,v,radius):
    h = network(upper,lower,v)
    k = -1j*h
    k[np.arange(3,6),np.arange(3,6)] -= .5
    # Use full-space estimate only for a decaying full generator.
    abscissa = np.linalg.eigvals(k).real.max()
    if abscissa >= -1e-10:
        return (abscissa,0.,0.,0.,0.,0.,0)
    p = solve_continuous_lyapunov(k.conj().T,-np.eye(len(k)))
    p = (p+p.conj().T)/2
    res = np.linalg.norm(np.eye(len(k))+k.conj().T@p+p@k,2)
    emin,emax = np.linalg.eigvalsh(p)[[0,-1]]
    c = emax/(1-res)
    # ||X||_1 for the positive integrated launch is <S|P|S>.
    b = 2*c*radius*p[0,0].real/(1-2*c*radius)
    return (abscissa,res,emin,c,p[0,0].real,b,int(emin>0 and res<1e-8 and 2*c*radius<1))


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    rates, rest_error = calibration(out)
    u = np.arcsin(TARGET)/(2*rates["A"])
    forecast = np.sin(2*rates["B"]*u)
    locks = select(out, forecast, u)
    raw, selected, bounds, checks = [], [], [], []
    def check(name,value,rel,tol):
        ok = value<tol if rel=="lt" else value>tol
        checks.append((name,value,rel,tol,int(ok)))
    check("rest_calibration_error",rest_error,"lt",1e-9)
    check("two_routes_selected",len(locks),"gt",1)
    for lock in locks:
        route,upper,lower,v = lock[:4]
        mat,dark = balance(upper,lower,v)
        clock,surv = timed(upper,lower,v)
        mass = mat.trace().real
        rho = mat/mass
        q_a,q_b = -2*rho[1:,0].imag
        x_a,x_b = 2*rho[1:,0].real
        selected.append((route,upper,lower,v,q_a,q_b,x_a,x_b,rho[1,1].real,rho[2,2].real,mass,dark,u,forecast,q_b-forecast))
        for i,j in product(range(3),repeat=2):
            raw.append((route,i,j,mat[i,j].real,mat[i,j].imag,clock[i,j].real,clock[i,j].imag))
        rad = max(v-lock[8],lock[9]-v)
        bounds.append((route,rad,*continuity(upper,lower,v,rad)))
        blank,_ = balance("."*len(upper),"."*len(lower),v)
        blank /= blank.trace().real
        check(route+"_blank_response",np.max(np.abs(blank-np.diag([1,0,0]))),"lt",1e-9)
        check(route+"_A_match",abs(q_a-TARGET),"lt",1e-9)
        check(route+"_timed_discrepancy",np.max(np.abs(clock-mat)),"lt",1e-7)
        check(route+"_timed_residual_mass_error",abs(surv-dark),"lt",1e-7)
        check(route+"_mass_conservation",abs(mass+dark-1),"lt",1e-9)
        check(route+"_hermiticity",np.max(np.abs(mat-mat.conj().T)),"lt",1e-9)
        check(route+"_minimum_eigenvalue",np.linalg.eigvalsh(mat).min(),"gt",-1e-9)
    if len(selected)==2:
        check("B_separation",abs(selected[0][5]-selected[1][5]),"gt",.02)
        check("maximum_B_forecast_error",max(abs(row[-1]) for row in selected),"gt",.01)
    save(out,"selected.csv","route upper lower v Q_A Q_B X_A X_B p_A p_B mass trapped u_A predicted_Q_B Q_B_minus_prediction",selected)
    save(out,"density.csv","route row col balance_real balance_imag timed_real timed_imag",raw)
    save(out,"continuity.csv","route radius spectral_abscissa dual_residual min_P inverse_bound trace_X B_change_bound bound_valid",bounds)
    save(out,"checks.csv","test value relation tolerance passed",checks)
    plt.rcParams["svg.hashsalt"] = "T07"
    fig,ax=plt.subplots(figsize=(6,3.4),layout="constrained")
    xpos = np.arange(len(selected))
    ax.bar(xpos-.17,[row[4] for row in selected],.34,color="#24798a",label="A reading")
    ax.bar(xpos+.17,[row[5] for row in selected],.34,color="#ab4f23",label="B reading")
    ax.axhline(forecast,color="black",ls="--",label="B from A calibration")
    ax.set(xticks=xpos,xticklabels=[f"{r[0]}    {r[1]} / {r[2]}" for r in selected],
           ylabel="Signed source–probe quadrature",title="Two routes selected using probe A")
    ax.legend(fontsize=8)
    fig.savefig(out/"T07.svg",metadata={"Date":None})
    plt.close(fig)
    print(f"{sum(row[-1] for row in checks)}/{len(checks)} criteria passed")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path(__file__).parent)
    main(parser.parse_args().out)
