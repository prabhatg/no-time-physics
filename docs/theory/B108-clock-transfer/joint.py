"""Combine frozen B108 single-quadrature intervals on identical simulated histories."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

READERS = ('base', 'count', 'order')
TOL = 0.01
Y, Z, EMPTY, SMALL, ROD = ('T295', 'T296', 'T297', 'G358', 'G359')


def load(folder, eid, filename):
    with (folder / eid / filename).open() as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k: format(v, '.13g') if isinstance(v, float) else v for k, v in row.items()})


def trace(word, width, pattern):
    x, direction, carrier = 1, 1, 1
    sites = [((j+pattern) % 2 if pattern < 2 else int(j % 3 != 1)) for j in range(width+1)]
    route, occ = [x], []
    for digit in word:
        n = sites[x]
        occ.append(n)
        if digit == '1':
            assert carrier != n
            sites[x], carrier = carrier, n
        if x == width or digit == '1':
            direction *= -1
        x += direction
        route.append(x)
    return route, occ, carrier


def main(folder, out):
    out.mkdir(parents=True, exist_ok=True)
    scores = {(int(r['case']),r['reader']): r for r in load(folder, Y, 'scores.csv')}
    paths = {}
    for name in (Y, Z, EMPTY, SMALL, ROD):
        ps = load(folder, name, 'paths.csv')
        paths[name] = {(int(r['case']), r['swap_word']): r for r in ps}
        assert len(paths[name]) == len(ps) and paths[name].keys() == paths[Y].keys()
    bands = {}
    for name in (Y,Z):
        bands[name] = {(int(r['case']),r['reader'],r['record']): (float(r['low']),float(r['high']))
                       for r in load(folder, name, 'intervals.csv')}

    stats, aliases, matches = [], defaultdict(lambda:defaultdict(list)), {}
    for (case, reader), score in sorted(scores.items()):
        width, pattern = int(score['width']), int(score['pattern'])
        total = funded = joint = home = empty_good = small_good = sum_writes = 0.
        max_empty = max_small = max_rad = 0.
        for (pcase, word), py in paths[Y].items():
            if pcase != case:
                continue
            p = float(py['prob'])
            total += p
            home += p * int(py['home'])
            fields = {k:py[k] for k in py if k != 'latent_return'}
            for src in (Z, EMPTY, SMALL, ROD):
                assert all(paths[src][case,word][k]==v for k,v in fields.items())
            if py[reader+'_funded'] != '1':
                continue
            funded += p
            sum_writes += p * int(py[reader+'_writes'])
            rec = py[reader+'_record']
            route, occ, carrier = trace(word, width, pattern)
            rod = float(paths[ROD][case,word]['latent_return'])
            assert route[-1]==0 and rod==max(route)
            yz = []
            radii = []
            for src in (Y,Z):
                v = float(paths[src][case,word]['latent_return'])
                lo, hi = bands[src][case,reader,rec]
                assert lo-1e-9 <= v <= hi+1e-9
                yz.append(v)
                radii.append((hi-lo)/2)
            radius = max(radii)
            max_rad = max(max_rad,radius)
            joint += p * (radius <= TOL+1e-12)
            empty, small = (float(paths[src][case,word]['latent_return']) for src in (EMPTY,SMALL))
            max_empty, max_small = max(max_empty,empty),max(max_small,small)
            empty_good += p*(empty<=TOL+1e-12)
            small_good += p*(small<=TOL+1e-12)
            mark = int(rod)
            row = dict(case=case,width=width,motion=score['motion'],pattern=pattern,
                       pulse=score['pulse'],budget=score['budget'],reader=reader,record=rec,
                       rod=mark,word=word,route='/'.join(map(str,route)),
                       occupied=''.join(map(str,occ)),carrier_out=carrier,p=p,y=yz[0],z=yz[1])
            if reader == 'count':
                assert rec==f'{len(word)}.{word.count("1")}.{carrier}.{sum(occ)}'
            aliases[reader][case,rec].append(row)
            aliases[reader+'_and_rod'][case,rec,mark].append(row)
            if case==0 and reader=='count' and word in ('0011000','0000110'):
                matches[word]=row
        assert abs(total-1)<1e-9 and abs(funded-float(score['funded']))<1e-9
        stats.append(dict(case=case,reader=reader,width=width,motion=score['motion'],
                          pattern=pattern,pulse=score['pulse'],budget=score['budget'],
                          home=home,funded=funded,missed_motion=1-home,
                          missed_record=max(0.,home-funded),joint_guaranteed_issued=joint,
                          joint_guaranteed_given_funded=joint/funded if funded else '',
                          worst_joint_radius=max_rad,empty_accurate_issued=empty_good,
                          small_accurate_issued=small_good,max_funded_empty_residual=max_empty,
                          max_funded_small_residual=max_small,funded_writes_issued=sum_writes))
    write(out/'joint.csv', stats)
    witnesses = []
    for label, groups in sorted(aliases.items()):
        best = None
        for rows in groups.values():
            if len(rows)<2:
                continue
            for component in ('y','z'):
                ordered = sorted(rows,key=lambda row:(row[component],row['word']))
                a,b=ordered[0],ordered[-1]
                gap=b[component]-a[component]
                if best is None or gap>best[0]:
                    best=gap,component,a,b
        if best:
            gap,component,a,b=best
            for side,row in [('low',a),('high',b)]:
                witnesses.append(dict(test=label,extreme=side,component=component,split=gap,
                                      half_split=gap/2,**row))
    assert len(matches)==2 and matches['0011000']['record'] != matches['0000110']['record']
    a,b = matches['0011000'],matches['0000110']
    gap=abs(b['y']-a['y'])
    for side,r in [('low',a),('high',b)]:
        witnesses.append(dict(test='old_T271',extreme=side,component='y',split=gap,half_split=gap/2,**r))
    write(out/'witnesses.csv', witnesses)
    def describe(key):
        pair=[r for r in witnesses if r['test']==key]
        if not pair:
            return 'There are no distinct funded histories with this visible record on the scored grid.'
        a,b=pair
        return (f"In case {a['case']}, words `{a['word']}` and `{b['word']}` share record "
                f"`{a['record']}`. Their {a['component']} readings are {a[a['component']]:.12g} "
                f"and {b[b['component']]:.12g}. The separation {a['split']:.12g} gives a "
                f"worst-case error of at least {a['half_split']:.12g}. The rod marks are {a['rod']} "
                f"and {b['rod']}.")
    parts=['# B108 · Joint guarantees for both clock quadratures',
        'This post-scoring analysis joins the two independently registered quadrature intervals on the same preparation, funded reader and record. A prediction meets the joint individual target if both interval radii are at most 0.01. The coordinatewise midpoints attain the minimax error under the maximum of the two component errors. Summing the probability of every qualifying path gives success per issued launch. A missing return or an exhausted recorder contributes zero success.',
        '## All issued launches',
        '| Case | Width | Motion tokens | Pattern | Pulse (rad) | Recorder tokens | Baseline joint | Occupancy-count joint | Ordered-prefix joint |\n|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for case in sorted({s['case'] for s in stats}):
        by={s['reader']:s for s in stats if s['case']==case}; s=by['base']
        parts[-1]+='\n| '+' | '.join([str(s[k]) for k in ('case','width','motion','pattern','pulse','budget')]+[f"{by[d]['joint_guaranteed_issued']:.6f}" for d in READERS])+' |'
    parts.extend(['The full table records arrival probability, funded probability, motion and recording losses separately, and conditional success among funded returns. Both readers are scored on each issued history with the same recorder budget. Writes can change which readers have a terminal measurement. [Joint probabilities](joint.csv)',
                  '## Widest funded splits','**Paid occupancy counter.** '+describe('count'),
                  '**Paid counter with the independent rod mark also known.** '+describe('count_and_rod'),
                  '**Ordered prefix.** '+describe('order'),
                  'The exact routes start at site 1. Each binary word records swaps in encounter order. The probability column is per issued launch. Each pair is selected only within a fixed case and funded reader. The additional rod grouping is a diagnostic. Equal splits can recur in other preparations. [Exact witness paths](witnesses.csv)',
                  '## Calibration and controls',
                  f"The two original T271 paths are funded in case 0 and now give count records `{a['record']}` and `{b['record']}`. Their y separation is {gap:.12g}. This known pair is distinguished by the added counter.",
                  f"Across the union of funded paths the largest two-quadrature error from transferring the empty-site calibration is {max(s['max_funded_empty_residual'] for s in stats):.12g} at tilt 0.45 rad and {max(s['max_funded_small_residual'] for s in stats):.12g} at tilt 0.03 rad. The aligned control passed the registered 1e−10 pathwise assertion in both propagation implementations. The paid-record guarantee searches all compatible paths with the extra occupied-site calibration. The empty-only and small-tilt columns instead score agreement of the physical spin with the rotor on the actual funded path. [Large-tilt residual](../../../experiments/T297/result.md) · [Small tilt and aligned symmetry](../../../experiments/G358/result.md)",
                  '## Reproduce','From the repository root, regenerate both tables and this report from the individual experiment files.',
                  '```sh\npython3 docs/theory/B108-clock-transfer/joint.py\n```',
                  '[y experiment](../../../experiments/T295/result.md) · [z experiment](../../../experiments/T296/result.md) · [Independent rod](../../../experiments/G359/result.md) · [Evidence index](../../evidence.md)'])
    (out/'README.md').write_text('\n\n'.join(parts)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--experiments',type=Path,default=Path('experiments'))
    p.add_argument('--output',type=Path,default=Path(__file__).resolve().parent)
    args=p.parse_args()
    main(args.experiments,args.output)
