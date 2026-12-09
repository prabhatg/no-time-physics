"""Recalculate the B158–B177 accounting from experiment records in a full project checkout."""
import argparse
import csv
import json
import math
from collections import Counter,defaultdict
from pathlib import Path
import sys
sys.dont_write_bytecode=True
from ideal_walk import ideal_rates

def rows(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))

def fixture(root,sid):
    path=root/'experiments'/sid
    if path.is_dir():return path
    # Also supports the six scientific work areas prior to repository assembly.
    for family in ('clock','first','quantum','nuclear','thermal','astro'):
        path=root/family/sid
        if path.is_dir():return path
    raise FileNotFoundError(sid)

def fields(items):
    result=Counter()
    for item in items:result.update(item)
    return dict(result)

def counts(rs,weight=None):
    classes={'returned':'returned','missed relay':'missed','missed physical rendezvous':'missed','unresolved phase':'missed','exhausted register':'exhausted','exhausted record':'exhausted','exhausted_record':'exhausted','missed_return':'missed','missed return':'missed','missed':'missed','exhausted':'exhausted'}
    out=Counter(issued=0,returned=0,missed=0,exhausted=0)
    for r in rs:
        w=int(r[weight]) if weight else 1
        out['issued']+=w;out[classes[r['status']]]+=w
    assert out['issued']==out['returned']+out['missed']+out['exhausted']
    return dict(out)

def accounting(root):
    studies={};batch={};ts=420;gs=483;weighted={}
    for b in range(158,178):
        nt=3 if b%2==0 else 2
        ids=[f'T{j}' for j in range(ts,ts+nt)]+[f'G{j}' for j in range(gs,gs+5-nt)];ts+=nt;gs+=5-nt
        bundle=defaultdict(list)
        for sid in ids:
            p=fixture(root,sid);score=rows(p/'scores.csv');entry={'primary_score_rows':len(score),'batch':b};studies[sid]=entry
            if b<=161 or 165<=b<=167 or b>=174:
                if sid=='G532':
                    assert len(score)==1 and score[0]['case']=='PSR J0337+1715'
                    info=json.loads(score[0]['evaluator_record'])
                    entry['external_fit']={'primary_systems':info['independent_systems'],'later_same_system_alternative_bounds':len(info['later_shared_system_bounds_ppm'])}
                    continue
                unit='simulated study-case rows'
                val=counts(score);entry.update(unit=unit,totals=val,raw_statuses=dict(Counter(r['status'] for r in score)));bundle[unit].append(val)
            elif b<=164:
                issued=rows(p/'issued.csv');entry['cohorts']=counts(issued)
                unit='enumerated issued histories'
                val=counts(issued,'issued_histories');entry.update(unit=unit,totals=val)
                bundle['case-port cohorts'].append(entry['cohorts']);bundle[unit].append(val)
            elif b<=170:
                ledger=rows(p/'trial-ledger.csv');entry['profile_rows']=len(ledger)
                val={k:sum(int(r[col]) for r in ledger) for k,col in [('issued','issued'),('returned','returned'),('missed','missed_return'),('exhausted','exhausted'),('accepted_positive','positive'),('accepted_negative','negative_accepted'),('vetoed','vetoed')]}
                assert val['issued']==val['returned']+val['missed']+val['exhausted']
                assert val['returned']==val['accepted_positive']+val['accepted_negative']+val['vetoed']
                unit='deterministic simulated detector issues';entry.update(unit=unit,totals=val);bundle[unit].append(val)
            else:
                rr=rows(p/'readings.csv');data={r['case']:{k:float(r[k]) for k in ('returned','missed','exhausted')} for r in rr};assert len(data)==len(rr)
                for r in data.values():assert abs(sum(r.values())-1)<1e-9
                val={'issued':len(data),**{k:sum(r[k] for r in data.values()) for k in ('returned','missed','exhausted')}}
                unit='study-weighted ensemble mass';entry.update(unit=unit,totals=val);bundle[unit].append(val)
                if b in weighted:
                    assert data.keys()==weighted[b].keys()
                    assert all(abs(r[k]-weighted[b][t][k])<1e-9 for t,r in data.items() for k in r)
                else:
                    weighted[b]=data
                    bundle['unique ensemble mass within batch'].append(val)
        batch[str(b)]={k:fields(v) for k,v in bundle.items()}
    assert len(studies)==100 and ts==470 and gs==533
    full=defaultdict(list)
    for b in batch.values():
        for k,v in b.items():full[k].append(v)
    combined={u:fields(ns) for u,ns in full.items()}
    phase=rows(fixture(root,'T459')/'phase'/'readings.csv');groups=defaultdict(dict)
    for r in phase: groups[r['case']][r['channel']]=float(r['observed'])
    nums={k:sum(g[k] for g in groups.values()) for k in ('returned','no_exchange','missed','exhausted')}
    assert len(groups)==10 and len(phase)==70 and all(abs(sum(x[k] for k in nums)-1)<1e-9 for x in groups.values())
    return dict(study_records=studies,by_batch=batch,totals_by_unit=combined,T459_first_event_addendum=dict(cases=len(groups),scalar_channels=len(phase),unit='new normalized ensemble mass',**nums))
def lattice(root):
    p=fixture(root,'T420');out=[]
    registered={float(r['step_scale']):r for r in rows(p/'published-ideal.csv') if float(r['velocity'])==.6}
    designs={r['label']:r for r in json.loads((p/'design.json').read_text())['cases']}
    read=rows(p/'scores.csv');raw=json.loads((p/'raw.json').read_text())
    for a,ref in registered.items():
        A,B=ideal_rates(a);item=dict(step_scale=a,archived_forecast_A=float(ref['rate_A']),archived_forecast_B=float(ref['rate_B']),archived_forecast_gap=float(ref['B_minus_A']),postscore_monochromatic_A=A,postscore_monochromatic_B=B,finite_packets=[])
        assert max(abs(A-item['archived_forecast_A']),abs(B-item['archived_forecast_B']),abs(B-A-item['archived_forecast_gap']))<2e-12
        for r in read:
            c=designs[r['trial']]
            if c['a']==a and c['v']==.6 and r['status']=='returned':
                signal=raw[r['trial']]; item['finite_packets'].append(dict(trial=r['trial'],physical_width=c['width'],normalized_A=signal['normalized_A'],normalized_B=signal['normalized_B'],measured_gap=float(r['measured']),frozen_finite_forecast=float(r['candidate']),gap_minus_ideal=float(r['measured'])-item['archived_forecast_gap']))
        assert {z['physical_width'] for z in item['finite_packets']}=={12.,24.} and len(item['finite_packets'])==2
        out.append(item)
    return out

def extras(root):
    def sub(remote,local):
        a=root/'supplements'/remote
        return a if a.is_dir() else root/local
    optical=sub('B162-optical-network','optical')
    inputs=rows(optical/'ratios.csv');closures=rows(optical/'cycles.csv')
    clock_ids=set(r['numerator'] for r in inputs)|set(r['denominator'] for r in inputs)
    assert len(inputs)==38 and len(closures)==29 and len(clock_ids)==10
    fg=sub('B177-field-gravity','field-gravity')
    branches=rows(fg/'branch-ledger.csv');cases=[r for r in branches if int(r['issued_configuration'])]
    assert len(set(r['case'] for r in cases))==len(cases)
    for case in {r['case'] for r in branches}:
        assert abs(sum(float(r['weight']) for r in branches if r['case']==case)-1)<1e-9
    return {'optical_ratio_campaign':{'published_ratios':len(inputs),'instruments':len(clock_ids),'calibration_edges':len(inputs)-len(closures),'closure_rows':len(closures),'independent_new_measurements':0},
            'field_gravity_transfer':{'configurations':counts(cases),'branch_rows':len(branches),'new_electric_link_shots':0,'input_measurement_scope':'G507','sensor_rows':len(rows(fg/'scores.csv'))}}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository',type=Path);parser.add_argument('--output',type=Path)
    args=parser.parse_args();result=accounting(args.repository);result['B158_v06_refinement']=lattice(args.repository);result['unnumbered']=extras(args.repository)
    data=json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+'\n'
    if args.output:args.output.write_text(data)
    else:print(data,end='')
