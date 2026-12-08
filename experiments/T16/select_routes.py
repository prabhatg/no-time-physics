"""A-only T16 route selection; no signed-B or A-B coherence measurement."""
import os
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"
from pathlib import Path
from itertools import combinations
from functools import lru_cache
import argparse
import csv
import hashlib
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares
from receiver import Receiver, Evaluation

ROOT = Path(__file__).resolve().parent
FAMILIES = [('AB.','A.B'),('.BA','B.A'),('BA.','.AB'),('A.B','.AB'),('AB.','BA.'),('.AB','B.A'),
            ('.BA','A.B'),('B.A','AB.'),('AB.','.AB'),('BA.','B.A'),('.AB','.BA'),('A.B','B.A')]
STARTS = [(.85,1.15,.90,1.15,.85,1.10),(1.2,.7,1.3,.75,1.3,.8),(1.05,.95,1.1,.95,1.05,.9)]
NAMES = ('Q_A','p_A','F','p0')


def csvtable(path, rows, fields=None):
    fields = fields or list(rows[0])
    with path.open('w', newline='') as fh:
        wr = csv.DictWriter(fh, fields, lineterminator='\n')
        wr.writeheader()
        for row in rows:
            wr.writerow({k: format(v, '.17g') if isinstance(v, (float, np.floating)) else v
                         for k, v in row.items()})


def calibration(out):
    rows, rates = [], []
    for j, g in [('A',2/3), ('B',1.)]:
        values = []
        for u in (0., .25, .5):
            state = expm(-1j*u*np.array([[0.,g],[g,0.]]))[:,0]
            values.append(-2*(state[1]*state[0].conj()).imag)
        rate = np.arcsin(values[1])/.5
        rates.append(rate)
        for u, q in zip((0.,.25,.5), values):
            rows.append(dict(probe=j,u=u,Q_measured=q,g_fit=rate,Q_pred=np.sin(2*rate*u)))
    csvtable(out/'calibration.csv', rows)
    return rates


def eligible(x, y1, y2):
    return (np.all((x >= .46) & (x <= 1.79)) and np.max(abs(y1-y2)) <= 1e-10
            and all(.04 <= q <= .80 and .05 <= pa <= .90 and f >= .10 and .05 <= p0 <= .90
                    for q,pa,f,p0 in (y1, y2)))


def independent_cols(jac):
    return list(max(combinations(range(6),4), key=lambda inds: abs(np.linalg.det(jac[:,inds]))))


def run(out, predecessor):
    out.mkdir(parents=True, exist_ok=True)
    rates = calibration(out)
    with predecessor.open(newline='') as fh:
        old = list(csv.DictReader(fh))
    if len(old) != 2:
        raise ValueError('The frozen predecessor must identify both T15 families.')
    omit = {tuple(sorted((row['upper'], row['lower']))) for row in old}
    bank = []
    for family in FAMILIES:
        key = tuple(sorted(family))
        if key not in omit:
            bank.append(family)
            omit.add(key)
    attempts, trace = [], []
    for f1, f2 in combinations(bank, 2):
        models = [Receiver(*f1), Receiver(*f2)]
        @lru_cache(maxsize=6)
        def solve_pair(x):
            return [Evaluation(m,np.array(v)) for m,v in zip(models,(x[:3],x[3:]))]
        def evaluate(x):
            pair = solve_pair(tuple(x))
            return pair, pair[0].coords-pair[1].coords
        def residual(x):
            pair, diff = evaluate(x)
            r = dict(attempt=attempt,stage=stage)
            r.update({f'{p}{i}':v for i,values in enumerate((x[:3],x[3:]),1) for p,v in zip('abc',values)})
            r.update({f'{key}{i}':val for i,ev in enumerate(pair,1) for key,val in zip(NAMES,ev.coords)})
            trace.append(r)
            return diff
        def derivative(x):
            ev = solve_pair(tuple(x))
            return np.hstack((ev[0].jacobian(),-ev[1].jacobian()))
        for start in STARTS:
            attempt = len(attempts)+1
            stage = 'fit'
            header = dict(attempt=attempt,upper1=f1[0],lower1=f1[1],upper2=f2[0],lower2=f2[1],
                          start=' '.join(map(str,start)))
            try:
                fit = least_squares(residual, start, jac=derivative, bounds=(.45,1.8), max_nfev=120,
                                    method='trf', tr_solver='exact', x_scale=1.,
                                    ftol=1e-13,gtol=1e-13,xtol=1e-13)
                x = fit.x.copy()
                pair,diff = evaluate(x)
                if eligible(x, *[q.coords for q in pair]):
                    stage = 'refine'
                    for _ in range(4):
                        if np.max(abs(diff)) <= 3e-15:
                            break
                        jac = derivative(x)
                        cols = independent_cols(jac)
                        nxt = x.copy()
                        nxt[cols] -= np.linalg.solve(jac[:,cols],diff)
                        if np.any(nxt < .46) or np.any(nxt > 1.79):
                            break
                        newdiff = residual(nxt)
                        if np.max(abs(newdiff)) >= np.max(abs(diff)):
                            break
                        x, diff = nxt, newdiff
                    pair,diff = evaluate(x)
                passed = eligible(x, *[q.coords for q in pair])
                summary = dict(**header,nfev=fit.nfev,status=fit.status,maxdiff=np.max(abs(diff)),
                               passed=int(passed),message=fit.message)
            except (ArithmeticError, np.linalg.LinAlgError) as e:
                passed = False
                summary = dict(**header,nfev='',status='numerical',maxdiff='',passed=0,message=str(e))
            attempts.append(summary)
            csvtable(out/'attempts.csv', attempts)
            if trace:
                csvtable(out/'selection_A_only.csv',trace)
            print(f"attempt {attempt} {f1}/{f2}: {summary['maxdiff']} accepted={passed}", flush=True)
            if passed:
                locks = []
                for i,(f,control,ev) in enumerate(zip((f1,f2),(x[:3],x[3:]),pair),1):
                    row = dict(route=f'R{i}',upper=f[0],lower=f[1],**dict(zip('abc',control)),
                               **dict(zip(NAMES,ev.coords)))
                    row['predicted_Q_B'] = np.sin(rates[1]/rates[0] * np.arcsin(ev.coords[0]))
                    locks.append(row)
                csvtable(out/'locked.csv',locks)
                jac = derivative(x)
                csvtable(out/'jacobian.csv',[dict(coordinate=k,**dict(zip(('a1','b1','c1','a2','b2','c2'),j)))
                                             for k,j in zip(NAMES,jac)])
                h = hashlib.sha256((out/'locked.csv').read_bytes()).hexdigest()
                (out/'lock.sha256').write_text(f'{h}  locked.csv\n')
                return
    raise SystemExit('No matched four-coordinate pair in the frozen bank.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--predecessor',type=Path,default=ROOT/'predecessor.csv')
    args=p.parse_args()
    run(args.out,args.predecessor)
