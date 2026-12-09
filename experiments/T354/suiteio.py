import csv,json,sys
from pathlib import Path
import numpy as np
def writecsv(name,fields,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(fields)
        for row in rows:
            w.writerow([f'{x:.12g}' if isinstance(x,(float,np.floating)) else x for x in row])

def read_forecasts():
    return {r['case']:(float(r['candidate']),float(r['competitor'])) for r in csv.DictReader(open('forecast.csv'))}
def finish(records,motions,fields,unit):
    heads=['case','evaluator','candidate','competitor','candidate_minus_evaluator','competitor_minus_evaluator','refinement_abs','symmetry_abs','independent_abs','funded_probability','detector_loss','signed_signal_per_issued']
    writecsv('scores.csv',heads,records)
    writecsv('paths.csv',fields,motions)
    names=[r[0] for r in records]
    ca=[abs(r[4]) for r in records]; cb=[abs(r[5]) for r in records]
    target=.01
    summary=dict(worst_case=names[int(np.argmax(ca))],worst_candidate=max(ca),
        worst_competitor=max(cb),worst_competitor_case=names[int(np.argmax(cb))],
        candidate_fail=int(sum(x>target for x in ca)),competitor_fail=int(sum(x>target for x in cb)),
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
    pic += [f'<path d="M{x:.3f} 54 V{h-36}" stroke="gray" stroke-dasharray="3 2"/>',
            f'<text x="12" y="{h-12}">Range 0 to {scale:.4g} {unit}. Dashed line marks 0.01.</text></g></svg>']
    Path('figure.svg').write_text('\n'.join(pic)+'\n')
