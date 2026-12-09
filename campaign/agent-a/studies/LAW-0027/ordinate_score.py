"""Agent A's LAW-0027 prospective two-reader contrast scorer. Python standard library."""
import argparse
import csv
import hashlib
import itertools
import json
import math
from pathlib import Path

PDF_SHA = 'e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b'
PIXELS, TICK = 2, 1
MODELS = ('kinetic_plus_stark', 'stark_only')


def require(condition, text):
    if not condition:
        raise ValueError(text)


def number(v):
    require(type(v) in (int, float) and math.isfinite(v), 'expected finite numeric value')
    return v


def span(v):
    if isinstance(v, list):
        require(len(v) == 2, 'expected two endpoints')
        low, high = map(number, v)
        require(low <= high, 'reversed bounds')
        return low, high
    return number(v), number(v)


def intersects(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


def transforms(anchors):
    require(len(anchors) == 2 and all(len(a) == 2 for a in anchors), 'two vertical ticks per panel required')
    (y0, f0), (y1, f1) = [tuple(map(number, a)) for a in anchors]
    require(0 <= min(y0, y1) <= max(y0, y1) < 1086 and abs(y1 - y0) > 2*TICK, 'vertical tick spacing')
    m0 = (f1-f0)/(y1-y0)
    require(m0 < 0, 'wrong ordinal sign: a lower image row must represent a lower fractional frequency')
    maps = []
    for da, db in itertools.product((-TICK,TICK),repeat=2):
        a,b = y0 + da, y1 + db
        slope = (f1-f0)/(b-a)
        maps.append((a, f0, slope))
    return (y0, f0, m0), maps


def dimensioned(px_range, maps):
    values = [f + m*(y-a) for y in px_range for a,f,m in maps]
    return [min(values),max(values)]


def read_setting(row, axis, vel):
    s = row['setting']; panel = vel['panel']
    require(row['panel'] == panel == ('inset' if s <= 3 else 'main'), 'duplicate-inset or panel error')
    require(float(vel['extent_left_pixel'])-PIXELS <= number(row['x_px']) <= float(vel['extent_right_pixel'])+PIXELS,
            'reader selected x outside frozen point envelope')
    status = row['bar_status']
    require(status in ('resolved','bounded','unbounded'), 'bar status')
    result = {'setting': s, 'panel': panel, 'bar_status': status, 'note': row.get('note','')}
    nominal, maps = axis
    if row['center_y_px'] is None:
        require(status == 'unbounded' and result['note'], 'missing center requires an explanation')
        return result
    center = number(row['center_y_px']); radius = number(row['marker_radius_px'])
    require(0 <= center < 1086 and radius > 0, 'center or marker radius outside image')
    y0,f0,m = nominal
    result['center'] = f0 + m*(center-y0)
    cr = (center-PIXELS, center+PIXELS)
    result['center_envelope'] = dimensioned(cr, maps)
    if status == 'unbounded':
        require(result['note'], 'unbounded error bar must be explained')
        return result
    top, bottom = span(row['cap_top_y_px']), span(row['cap_bottom_y_px'])
    require(0 <= top[0] <= top[1] <= center <= bottom[0] <= bottom[1] < 1086, 'cap orientation or range')
    if status == 'resolved' and (center-top[1] <= radius or bottom[0]-center <= radius):
        result['bar_status'] = 'unbounded'
        result['reliability_failure'] = 'cap at or inside marker radius reported as resolved; no explicit hidden-cap envelope'
        return result
    if status == 'bounded':
        require(result['note'] and (top[0] < top[1] or bottom[0] < bottom[1]), 'bounded requires nontrivial enclosure and explanation')
    tr, br = (top[0]-PIXELS,top[1]+PIXELS), (bottom[0]-PIXELS,bottom[1]+PIXELS)
    result['upper_cap_envelope'] = dimensioned(tr, maps)
    result['lower_cap_envelope'] = dimensioned(br, maps)
    result['stat_halfbar_upper'] = max(cr[1]-tr[0],br[1]-cr[0]) * max(abs(t[2]) for t in maps)
    result['nominal_stat_halfbar_upper'] = max(center-top[0],bottom[1]-center)*abs(m)
    return result


def read_reader(data, velocities):
    require(data['schema'] == 'LAW-0027-ordinate-reader-1' and data['source_sha256'] == PDF_SHA, 'reader schema or source')
    require(isinstance(data['reader'],str) and data['reader'].strip() and isinstance(data['method'],str) and data['method'].strip(), 'reader identification')
    require(set(data['axes']) == {'inset','main'}, 'panel calibration')
    axes = {k:transforms(v) for k,v in data['axes'].items()}
    rows = data['settings']
    require(len(rows) == 7 and all(type(r['setting']) is int for r in rows) and {r['setting'] for r in rows} == set(range(1,8)), 'seven unique issued plotted settings')
    return {r['setting']:read_setting(r, axes[velocities[r['setting']]['panel']], velocities[r['setting']]) for r in rows}


def envelope(low, high, z, independent):
    d0 = high['center_envelope'][0]-low['center_envelope'][1]
    d1 = high['center_envelope'][1]-low['center_envelope'][0]
    widths = (low['stat_halfbar_upper'],high['stat_halfbar_upper'])
    u = math.hypot(*widths) if independent else sum(widths)
    return [d0-z*u,d1+z*u]


def scale_needed(intervals, prediction):
    if any(intersects(interval,prediction) for interval in intervals):
        return 1.
    # At first contact one closed endpoint equals a scaled endpoint. A positive
    # common speed multiplier acts quadratically on both competing forecasts.
    options = [math.sqrt(d/p) for i in intervals for d in i for p in prediction if p and d/p > 0]
    return min(options, key=lambda a: abs(math.log(a))) if options else None


def decisions(intervals, models):
    fits = {k:any(intersects(i, models[k]) for i in intervals) for k in MODELS}
    names = {(True,False):'kinetic_plus_stark_only_survives', (False,True):'stark_only_survives',
             (True,True):'both_survive', (False,False):'both_rejected'}
    return {'outcome':names[tuple(fits[k] for k in MODELS)], 'intersects_model_envelope':fits,
            'minimum_log_distance_common_speed_multiplier_for_overlap':{k:scale_needed(intervals, models[k]) for k in MODELS}}


def evaluate(inputs, forecast, velocities):
    require(len(inputs) in (1,2) and len({r['reader'] for r in inputs}) == len(inputs), 'one or two distinct signed readers')
    require(forecast['baseline_and_test_settings'] == [1,7], 'forecast contrast settings mismatch')
    z = number(forecast['ordinate_critical_z_two_sided_99p5'])
    require(abs(z - 2.80703376834381)<1e-12 and set(forecast['correction_convention_spans'])==set(MODELS), 'wrong design or decision rule')
    models = {k:span(v) for k,v in forecast['correction_convention_spans'].items()}
    reads = {r['reader']:read_reader(r,velocities) for r in inputs}
    result = {'lane':'LAW-0027', 'comparison':'signed fractional frequency at setting 7 minus setting 1',
              'denominator_plotted_settings':7, 'interrogation_counts_and_missing_returns':'unavailable in primary figure',
              'reader_status':'two declared extractions' if len(inputs)==2 else 'single extraction; independent review pending',
              'reader_measurements':reads, 'reader_reliability':{}, 'frozen_model_envelopes':models}
    if len(inputs)==2:
        a,b = reads.values()
        for s in range(1,8):
            x,y = a[s],b[s]
            known = 'center' in x and 'center' in y
            result['reader_reliability'][s] = {'signed_center_difference_first_minus_second':x['center']-y['center'] if known else None,
                                                'center_envelopes_overlap':intersects(x['center_envelope'],y['center_envelope']) if known else None,
                                                'first_bar_status':x['bar_status'],'second_bar_status':y['bar_status']}
    unresolved = [(reader,s) for reader,rows in reads.items() for s in (1,7) if rows[s]['bar_status']=='unbounded']
    if unresolved:
        result.update(outcome='inconclusive_unbounded_primary_read',unbounded_primary=unresolved)
        return result
    pairs = []
    for low_reader,high_reader in itertools.product(reads,repeat=2):
        lo,hi = reads[low_reader][1],reads[high_reader][7]
        d = hi['center']-lo['center']
        pairs.append({'low_reader':low_reader,'high_reader':high_reader,'central_D':d,
                      'unknown_correlation_interval':envelope(lo,hi,z,False),'independent_errors_interval':envelope(lo,hi,z,True)})
    intervals = [p['unknown_correlation_interval'] for p in pairs]
    # A union of intervals retains any gaps when readers disagree; each setting can be read by either reader.
    result.update(decisions(intervals,models),reader_pairs=pairs)
    result['independent_statistical_errors_sensitivity']=decisions([p['independent_errors_interval'] for p in pairs],models)
    hi,lo = velocities[7],velocities[1]
    c = 299792458.; beta400=(59/400)**2
    k_edges = [-(float(hi[h])**2-float(lo[l])**2)/(2*c*c) for h,l in (
        ('spread_envelope_hi_m_s','spread_envelope_lo_m_s'),('spread_envelope_lo_m_s','spread_envelope_hi_m_s'))]
    historical = {k:[m*a for a in k_edges] for k,m in zip(MODELS,(1+beta400,beta400))}
    result['historical_raw_400MHz_sensitivity']={'spans':historical,**decisions(intervals,historical)}
    result['raw_modern_coefficient_sensitivity']=decisions(intervals,forecast['raw_conditional_spans'])
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--forecast',required=True,type=Path); p.add_argument('--velocities',required=True,type=Path)
    p.add_argument('--reader',action='append',nargs=2,required=True,metavar=('JSON','PUBLISHED_SHA256'))
    a=p.parse_args(); inputs=[]; hashes={}
    for path,commitment in a.reader:
        data=Path(path).read_bytes()
        require(hashlib.sha256(data).hexdigest()==commitment,'reader commitment mismatch')
        record=json.loads(data); hashes[record['reader']]=commitment; inputs.append(record)
    with a.velocities.open() as handle:
        v={int(row['setting']):row for row in csv.DictReader(handle)}
    fb=a.forecast.read_bytes(); result=evaluate(inputs,json.loads(fb),v)
    result['input_sha256']={'forecast':hashlib.sha256(fb).hexdigest(),'velocities':hashlib.sha256(a.velocities.read_bytes()).hexdigest(),'readers':hashes}
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__=='__main__':
    main()
