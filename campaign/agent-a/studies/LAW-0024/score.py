"""Score a held apparatus acquisition using only the frozen prediction file."""
import numpy as np
from scipy.stats import chi2, norm
from model import MODELS, ROUTES, read_json, write_json

def fraction(row, fields, expected):
    counts = [row[key] for key in fields]
    if (row['issued'] != expected or sum(counts) != expected or
        any(type(n) != int or n < 0 for n in counts)):
        raise ValueError(f'Invalid issued record: {row}')
    return np.asarray(counts) / expected


def measurement_vector(raw):
    if set(raw) != {'spin','mechanical','position'}:
        raise ValueError('Wrong instruments')
    values = {}
    for row in raw['spin']:
        plus, minus, miss = fraction(row, ['plus','minus','miss'], 20000)
        prefix = f"spin/{row['route']}/{row['filter']}/{row['axis']}"
        values[prefix+'/signed'] = plus-minus
        values[prefix+'/miss'] = miss
    for row in raw['mechanical']:
        a,b,_,miss = fraction(row, ['gate_I','gate_II','outside','miss'], 10000)
        prefix = 'mechanical/'+row['route']
        values[prefix+'/gate_difference'] = a-b
        values[prefix+'/miss'] = miss
    for row in raw['position']:
        low,middle,high,miss = fraction(row, ['below','in_gate','above','miss'], 10000)
        prefix = 'position/'+row['route']
        values[prefix+'/in_gate'] = middle
        values[prefix+'/above_minus_below'] = high-low
        values[prefix+'/miss'] = miss
    if [len(raw[k]) for k in ('spin','mechanical','position')] != [18,3,3]:
        raise ValueError('Unexpected number of issued samples')
    return values


def statistic(residual, covariance):
    q = float(residual @ np.linalg.solve(covariance, residual))
    cutoff = float(chi2.ppf(.99, len(residual)))
    return dict(q=q, dimensions=len(residual), cutoff_99=cutoff, inside=bool(q<=cutoff))


def main():
    data = measurement_vector(read_json('measurement.json'))
    forecasts = read_json('forecast.json')
    results = {'observed': data}
    for model in MODELS:
        table = forecasts[model]
        labels = table['labels']
        if set(data) != set(labels):
            raise ValueError('Missing or extra held coordinates')
        diff = np.array([data[k] for k in labels]) - table['expectation']
        cov = np.array(table['covariance'])
        held = [labels.index(f'spin/M/{n}/X/signed') for n in (1,2)]
        mask = [labels.index(f'spin/{route}/{n}/X/signed') for route in ROUTES for n in (1,2)]
        results[model] = dict(primary=statistic(diff[held], cov[np.ix_(held,held)]),
                              complete=statistic(diff,cov),
                              signed_x_standard_residuals={labels[j]:float(diff[j]/np.sqrt(cov[j,j])) for j in mask})
    xI,xII = [data[f'spin/{route}/1/X/signed'] for route in ('I','II')]
    mI,mII = [data[f'spin/{route}/1/X/miss'] for route in ('I','II')]
    pooled = (xI+xII)/2
    var = (1-(mI+mII)/2-pooled**2)*2/20000
    z = (xI-xII)/np.sqrt(var)
    results['equal_endpoint_only'] = dict(difference=xI-xII, z=z, cutoff_99=norm.ppf(.995),
                                           survives=bool(abs(z)<=norm.ppf(.995)))
    gates = [data['position/'+route+'/in_gate'] for route in ROUTES]
    results['ruler_control'] = dict(fractions=gates, passing=bool(min(gates)>.90 and max(gates)-min(gates)<.02))
    results['issued'] = dict(spin=360000, held_floor=30000, held_ruler=30000, commissioning_floor=20000)
    write_json('score.json',results)

if __name__ == '__main__':
    main()
