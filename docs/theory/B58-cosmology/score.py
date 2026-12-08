import csv
from common import table
held={(r['lens'],r['world'],r['observable']):float(r['observed']) for r in csv.DictReader(open('held.csv'))}
scores=[]
for row in csv.DictReader(open('forecasts.csv')):
    name=row['observable']
    y=held[row['lens'],row['world'],name]
    signed=float(row['predicted'])-y
    absolute=name.startswith('delay')
    err=abs(signed if absolute else signed/y)
    threshold=0.1 if absolute else 0.02
    scores.append(dict(**row,observed=y,signed_residual=signed,test_error=err,limit=threshold,passed=int(err<=threshold)))
table('scores.csv',scores)
