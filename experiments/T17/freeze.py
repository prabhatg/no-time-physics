"""Fit training labels once and predict held-out B from permitted local readings only."""
import os
for var in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[var]='1'
import argparse
from pathlib import Path
from design import METHODS,routes,write,fit,predict,digest
from marker import route_model,read_local,read_B


def characterize(route):
    return route_model(route['upper'],route['lower'],[route[k] for k in 'abc'])


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    rows=[]; recorded={}
    for route in routes(True):
        model=characterize(route)
        for active in (True,False):
            local=read_local(model,active)
            row=dict(**route,active=int(active),**local,Q_B_training=read_B(model,active))
            rows.append(row)
    write(out/'training.csv',rows)
    fits=[]; weights={}
    for method,(active,cols) in METHODS.items():
        m=fit([r for r in rows if r['active']==int(active)],cols)
        weights[method]=m
        for i,k in enumerate(cols):
            fits.append(dict(method=method,feature=k,mean=m['mean'][i],std=m['std'][i],
                             coefficient=m['coef'][i],intercept=m['intercept']))
    write(out/'fit.csv',fits)
    forecasts=[]; inputs=[]
    for route in routes(False):
        model=characterize(route)
        sides={active:read_local(model,active) for active in (True,False)}
        if abs(1+sides[False]['dW'])>1e-9:
            raise ValueError('Disabled mark produced a nonzero bit-one probability.')
        for active,side in sides.items():
            inputs.append(dict(**route,active=int(active),**side))
        forecasts.append(dict(**route,**{method:predict(sides[active],cols,weights[method])
                                         for method,(active,cols) in METHODS.items()}))
    write(out/'heldout_inputs.csv',inputs)
    write(out/'predictions.csv',forecasts)
    files=('training.csv','fit.csv','heldout_inputs.csv','predictions.csv')
    (out/'forecast_lock.sha256').write_text(''.join(f'{digest(out/name)}  {name}\n' for name in files))
    print(f'{len(rows)//2} training and {len(forecasts)} held-out routes; forecast lock {digest(out/"forecast_lock.sha256")}')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True)
    main(p.parse_args().out)
