import csv, json, math, os, platform, sys
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
import scipy
from plaquette import propagate, reps
from flavor import amplitudes, read

KEY = Path("kind.txt").read_text().strip()
GAUGE = KEY in ('ramsey','sextet','work')

# Cases are new controlled port schedules, not B108's random carrier returns.
GAUGE_PORTS = [
    ('zero', [(0.,0.,1.)]),
    ('H1',[(.55,0.,.55),(1.2,.44,.80),(.55,-.31,.45)]),
    ('H2',[(1.2,-.67,.80),(.55,.31,.85),(1.2,-.67,.8)]),
    ('H3',[(.55,.20,1.10),(1.45,.64,1.20),(1.2,-.7,.65)]),
    ('H4',[(1.45,-.92,1.40),(.75,.84,1.05),(1.45,.67,1.40),(.75,-.84,.70)])]
FLAVOR_PORTS = [
    ('vac',[(0.,1.2),(0.,2.3)]),
    ('A',[(.10,.7),(1.45,1.2),(.65,1.6),(.10,.85)]),
    ('B',[(1.30,1.2),(.18,.45),(.92,1.8),(1.45,.65),(.10,1.35)]),
    ('C',[(.25,.8),(1.55,1.8),(.55,.65),(.25,1.7)])]
def cases():
    stress=json.loads(Path('selection.json').read_text())['strong']
    newg=('R-sensitive',[(1.35,.72,.95),(1.65,-.82,.9),(.81,.32,.75)]) if stress else ('near-reference',[(.18,.22,.44)])
    neww=('D',[(.22,.51),(1.68,1.12),(.33,.71)]) if stress else ('near-vacuum',[(.02,.88)])

    if GAUGE:
        for name,pulses in GAUGE_PORTS+[newg]:
            yield name,pulses,1.
    else:
        for name,lay in FLAVOR_PORTS+[neww]:
            for e in (.62,1.,1.64,2.2):
                yield name+f'_E{e:g}',lay,e

def gauge_k():
    # Ramsey +y-minus-minus-y in the fundamental from static electric calibration.
    probability=json.loads(Path('calibration.json').read_text())['value']
    return -math.asin(2*probability-1)/(4/3)

def predict(ports,e):
    if GAUGE:
        return propagate(4,ports,KEY,kappa=gauge_k()),propagate(0,ports,KEY,kappa=gauge_k())
    alt = 'whole-phase' if KEY=='energy' else 'same-sign'
    return read(ports,e,KEY),read(ports,e,KEY,alt)

def evaluate(ports,e):
    if GAUGE:
        y = propagate(6,ports,KEY,True)
        ref = propagate(7,ports,KEY,True)
        conj = [(b,-ph,d) for b,ph,d in ports]
        symmetry = abs(y-propagate(6,conj,KEY,True))
        check = abs(y-propagate(6,ports,KEY))
    else:
        y = read(ports,e,KEY,explicit=True)
        split = [(rho,d/2) for rho,d in ports for k in range(2)]
        ref = read(split,e,KEY,explicit=True)
        # Elementwise transposition, reversed order, and delta conjugation give reciprocal read.
        f = amplitudes(ports,e,'standard',explicit=True)
        r = amplitudes(list(reversed(ports)),e,'standard',explicit=True,delta=-1.12)
        symmetry = abs(abs(f[1,0])**2-abs(r[0,1])**2)
        check = abs(y-read(ports,e,KEY))
    return y,abs(y-ref),symmetry,check

def writecsv(name,fields,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(fields)
        for row in rows:
            w.writerow([f'{x:.12g}' if isinstance(x,(float,np.floating)) else x for x in row])

def forecast():
    vals=[]
    for name,ports,e in cases():
        a,b=predict(ports,e)
        vals.append([name,a,b])
    writecsv('forecast.csv',['case','candidate','competitor'],vals)

def score():
    registered = {r['case']:r for r in csv.DictReader(open('forecast.csv'))}
    records=[]; motions=[]
    for case,ports,e in cases():
        a=float(registered[case]['candidate']); b=float(registered[case]['competitor'])
        y,ref,sym,chk=evaluate(ports,e)
        # One funded ensemble read per completed drive, 11% independent detector loss.
        records.append([case,y,a,b,a-y,b-y,ref,sym,chk,.89,.11,.89*y])
        for i,port in enumerate(ports,1):
            motions.append([case,i,e,*port])
    heads=['case','evaluator','candidate','competitor','candidate_minus_evaluator','competitor_minus_evaluator','refinement_abs','symmetry_abs','independent_abs','funded_probability','detector_loss','signed_signal_per_issued']
    writecsv('scores.csv',heads,records)
    writecsv('paths.csv',['case','ordered_contact','E_over_E0']+(['beta','orientation_rad','exposure'] if GAUGE else ['potential','exposure']),motions)
    names=[r[0] for r in records]
    ca=[abs(r[4]) for r in records]; cb=[abs(r[5]) for r in records]
    target=.01
    summary=dict(worst_case=names[int(np.argmax(ca))],worst_candidate=max(ca),
        worst_competitor=max(cb),worst_competitor_case=names[int(np.argmax(cb))],
        candidate_fail=sum(x>target for x in ca),competitor_fail=sum(x>target for x in cb),
        cases=len(records),refinement=max(r[6] for r in records),symmetry=max(r[7] for r in records),
        independent=max(r[8] for r in records),signed_min=min(r[1] for r in records),signed_max=max(r[1] for r in records))
    Path('metrics.json').write_text(json.dumps(summary,indent=2)+'\n')
    scale=max(max(ca),max(cb),target)*1.05
    w,h=660,116+22*len(names)
    pic=['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">'%(w,h),
      '<rect width="100%" height="100%" fill="white"/>',
      '<g font-family="sans-serif" font-size="13" fill="#152637">',
      '<text x="12" y="22">Absolute reading error by preparation</text>',
      '<text x="12" y="44">Upper green bar: candidate. Lower orange bar: calibrated competitor.</text>']
    for i,name in enumerate(names):
        y=68+22*i
        pic.extend([f'<text x="12" y="{y+6}">{name}</text>',
                    f'<rect x="108" y="{y-6}" width="{465*ca[i]/scale:.3f}" height="6" fill="#107658"/>',
                    f'<rect x="108" y="{y+1}" width="{465*cb[i]/scale:.3f}" height="6" fill="#cd693b"/>'])
    x=108+465*target/scale
    unit='model energy' if KEY=='work' else 'polarization' if KEY=='ramsey' else 'probability'
    pic += [f'<path d="M{x:.3f} 54 V{h-36}" stroke="gray" stroke-dasharray="3 2"/>',
            f'<text x="12" y="{h-12}">Range 0 to {scale:.4g} {unit}. Dashed line marks 0.01.</text></g></svg>']
    Path('figure.svg').write_text('\n'.join(pic)+'\n')
if __name__=='__main__':
    if sys.argv[1:] == ['forecast']: forecast()
    elif sys.argv[1:] == ['score']: score()
    else: raise SystemExit('use forecast or score')
