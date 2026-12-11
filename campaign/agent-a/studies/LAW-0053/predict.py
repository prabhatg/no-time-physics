import csv
from itertools import product
# Fractions of the original work deficit at the three locations.
weights = dict(bare=(2,0,0), inside=(0,2,0), split=(1,1,0), outside=(0,0,2), bias=(0,0,0))
with open('forecast.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('mode j U V Z one two three'.split())
    for m,j in product(weights,[-1200,-40,0,40,1200]):
        d=[3*j*k//2 for k in weights[m]]
        w.writerow([m,j,*[x-y for x,y in zip([10000,8000,8000],d)],
                    *[sum(d[:i])//3 for i in (1,2,3)]])
