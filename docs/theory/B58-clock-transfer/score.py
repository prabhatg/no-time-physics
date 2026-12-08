import csv
from transfer import write
def table(path):
    return {(r['world'],r['route']):r for r in csv.DictReader(open(path))}
p,y=table('predictions.csv'),table('observations.csv')
scores=[]
for key,pred in p.items():
    for name in ('normalized_clock','phase','real','imag','mean_only_real','mean_only_imag'):
        actual=float(y[key][name.replace('mean_only_','')])
        value=float(pred[name])
        scores.append(dict(world=key[0],route=key[1],reading=name,predicted=value,observed=actual,absolute_error=abs(value-actual),fractional_error=abs(value/actual-1),pass_at_0p01=int(abs(value-actual)<=.01)))
write('scores.csv',scores)
for r in csv.DictReader(open('gate-bounds.csv')):
    actual=y[r['world'],r['route']]
    a=float(actual['phase'])
    z=complex(float(actual['real']),float(actual['imag']))
    zm=complex(float(r['fringe_re']),float(r['fringe_im']))
    assert float(r['phase_lo'])-1e-10<=a<=float(r['phase_hi'])+1e-10
    assert abs(z-zm)<=float(r['fringe_radius'])+1e-10
