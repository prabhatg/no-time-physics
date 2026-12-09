import argparse
import csv
import json
import math
from pathlib import Path
from impulse import calibration,analytic,exact,readout,benchmark_readout,rival_value
from html import escape

def write_csv(fname,rows):
    with open(fname,'w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:(f'{v:.12g}' if isinstance(v,float) else v) for k,v in row.items()})

def gates(case, port, state):
    # The detector efficiencies and return process are separately calibrated supplied probabilities.
    # Spin quadratures and mechanical ports in the other studies are reconstructed from complete
    # calibrated ensembles; this first protocol models a biased read explicitly for the tag port.
    returned=.985**len(case["word"])
    funded=int(case["bank"]>=len(case["word"])+1)
    if port=="tag":
        contrast=math.cos(case["tag"])*state['spin_y']
        bright=(1+contrast)/2
        eff=.91*bright+.83*(1-bright)
    else:
        eff=.94
    if port in ("x","work"):
        eff*=.5 # tag in |1> with probability half, mechanical ports measured on driven arm only
    return returned, (1-returned), returned*(1-funded), returned*funded*(1-eff), returned*funded*eff

def execute(mode):
    spec=json.loads(Path('input.json').read_text())
    port=spec['port']
    k,h=calibration()
    forecasts=[]
    rows=[]
    traces=[]
    for c in spec['cases']:
        st=analytic(c,k,h)
        pred=readout(st,c,port)
        rival=rival_value(c,port,k,h)
        forecasts.append(dict(case=c['name'],role=c['role'],prediction=pred,rival=rival))
        if mode=="forecast":
            continue
        bench=exact(c,38)
        deep=exact(c,52)
        y=benchmark_readout(deep,c,port)
        chk=benchmark_readout(bench,c,port)
        ret,miss,exh,lost,pdet=gates(c,port,deep)
        rows.append(dict(case=c["name"],role=c["role"],prediction=pred,alternative=rival,
                      latent=y,funded_conditional=y if pdet else "",issued_signed_reading=pdet*y,
                      returned=ret,missed_return=miss,recorder_exhausted=exh,tag_or_read_lost=lost,
                      read_per_issued=pdet,absolute_error=abs(pred-y),alternative_error=abs(rival-y),
                      cutoff_change=abs(chk-y)))
        for j,(a,b) in enumerate(zip(st['trace'],deep['trace']),1):
            traces.append(dict(case=c['name'],step=j,drive_u=c['word'][j-1][0],drive_v=c['word'][j-1][1],
                  predicted_x=a[0],predicted_p=a[1],predicted_rad=a[2],predicted_work=a[3],
                  evaluator_x=b[0],evaluator_p=b[1],evaluator_Ramsey_x=b[2],evaluator_Ramsey_y=b[3],
                  evaluator_energy=b[4],pump_change=-b[4],frequency_cutoff_tail=b[5]))
    if mode=='forecast':
        write_csv('forecast.csv',forecasts)
        return
    write_csv('paths.csv',traces)
    write_csv('scores.csv',rows)
    held=[r for r in rows if r['role']=='held-out' and r['read_per_issued']>0]
    worst=max(held,key=lambda r:r['absolute_error'])
    alt=max(held,key=lambda r:r['alternative_error'])
    extrema=[min(held,key=lambda r:r['latent']),max(held,key=lambda r:r['latent'])]
    refinement=max(r['cutoff_change'] for r in rows)
    primary=worst['absolute_error']<=.01
    rejected=alt['alternative_error']>.03
    ww=alt['case']
    numeric=(f"Held-out funded readings spanned {extrema[0]['latent']:.6g} to {extrema[1]['latent']:.6g} {spec['unit']}. "
             f"The worst transfer error was {worst['absolute_error']:.3g}. The alternative missed {ww} by {alt['alternative_error']:.6g} {spec['unit']}.")
    stats={'id':spec['id'],'title':spec['title'],'finding':numeric,'level':spec['level'],'primary_pass':primary,
           'alternative_rejected':rejected,'cutoff_change':float(f'{refinement:.6g}')}
    Path('summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    note=(f"# {spec['id']} · {spec['title']}\n\n{numeric}\n\n"
          f"**Registered verdict.** The 0.01 per-history ensemble-expectation target {'passed' if primary else 'failed'}. "
          f"The alternative {'crossed' if rejected else 'stayed within'} the 0.03 rejection margin. Increasing the basis from 38 to 52 states changed the primary output by at most {refinement:.2g}.\n\n"
          f"For {ww} the evaluator read {alt['latent']:.8g} on funded detected runs. A read occurred with probability {alt['read_per_issued']:.6g} per launch, "
          f"giving {alt['issued_signed_reading']:.8g} as the signed contribution per issued launch. The table retains missed returns, exhausted memories and lost detector/arm selections. "
          f"An omitted read contributes zero to the issued signal. There are no simulated finite-shot sampling uncertainties in these exactly enumerated detector expectations.\n\n"
          f"{spec['meaning']} The scalar phase per mechanical action comes from the reference loop and its unambiguous branch. "
          f"The single impulse gives κ={k:.9g} p₀ per charge-drive unit; the signed calibrated area gives ℏ_eff={h:.10g} p₀L₀ per radian. "
          "Converting a phase to cycles divides by 2π. The hidden oscillator uses ℏ=0.90 p₀L₀ per radian and the prescribed harmonic trap, port phases, pulse schedule and preparation. "
          "The work exchange is with a prescribed ideal regenerative drive. Only its net work is modeled; its electromagnetic field distribution is unresolved.\n\n"
          "See [raw per-pulse evaluator and instrument predictions](paths.csv), [funding and primary scores](scores.csv), [pre-scoring predictions](forecast.csv) and [protocol](protocol.md).\n")
    Path('result.md').write_text(note)
    # Pairwise forecast and evaluator plot, including the competing forecast. Axes carry physical units.
    vals=[r[q] for r in rows for q in ('latent','prediction','alternative')]
    lo,hi=min(vals),max(vals)
    span=hi-lo or 1
    def px(y):return 140+390*(y-lo)/span
    height=90+26*len(rows)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{height}"><rect width="100%" height="100%" fill="white"/>',
         f'<text x="10" y="18" font-family="sans-serif" font-size="14">{escape(spec["id"]+" · "+spec["unit"])}</text>',
         '<text x="10" y="37" font-family="sans-serif" font-size="12">Ring = predicted; dot = evaluator; cross = alternative</text>']
    for i,r in enumerate(rows):
        y=60+i*26
        svg.append(f'<text x="10" y="{y+4}" font-size="12">{escape(r["case"])}</text><line x1="140" x2="530" y1="{y}" y2="{y}" stroke="#ddd"/>')
        x=px(r["alternative"])
        svg.append(f'<path d="M{x-4:.2f},{y-4} l8,8 m-8,0 l8,-8" fill="none" stroke="#b6482a"/>')
        svg.append(f'<circle cx="{px(r["prediction"]):.2f}" cy="{y}" r="5" fill="none" stroke="#235e81"/><circle cx="{px(r["latent"]):.2f}" cy="{y}" r="2" fill="#17212a"/>')
    svg.append(f'<text x="139" y="{height-8}">{lo:.3g}</text><text x="505" y="{height-8}">{hi:.3g}</text></svg>')
    Path('figure.svg').write_text('\n'.join(svg)+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=('forecast','score'))
    execute(parser.parse_args().command)
