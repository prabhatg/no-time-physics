"""Direct analytical forecasts from design parameters only. No apparatus code."""
import csv
from fractions import Fraction as F
from itertools import product

with open('settings.csv') as f:
    settings=list(csv.DictReader(f))
charges=[(5000,3000,4000),(4871,2789,4123),(5107,3167,3829)]
links=[(z,z,'none') for z in (-30,0,30)]+[(-30,30,'none'),(30,-30,'none'),
                                        (0,0,'split'),(0,0,'heat')]
inputs=[]
forecasts=[]
for i,(case,drive,link) in enumerate(product(settings,charges,links),1):
    x,n,h=drive
    z0,z1,lost=link
    a,b,u,v,d,r,p,hidden,m=[int(case[k]) for k in
        ('returned','exported','initial','final','dump','reverse','parasitic','bypass','misroute')]
    key=f'f{i:03}'
    inputs.append(dict(id=key,nx=x,ny=n,nh=h,**case,zero0=z0,zero1=z1,lost=lost))
    drift=F(z1-z0,20)
    true=n+a-b+u-v+hidden-d-2*r
    # Signed errors derived relative to the true winding. These are predictions
    # of when the instruments fail, and are not arguments to either estimator.
    original=true-(n+u-v-drift)
    gross=hidden+drift+F(-9*r+p,5)
    separate=hidden+drift+2*p+9*m
    row=dict(id=key,q=12*x+20*n+15*h,x=x,h=h,inlet=20*a,outlet=20*b,
             k0=20*u+z0,k1=20*v+z1,b=20*d+4*(r+p) if lost!='heat' else '',
             j=20*(d-m) if lost=='none' else '',y=true)
    for name,err,active in [('old',original,True),('gross',gross,lost!='heat'),
                            ('split',separate,lost=='none')]:
        row[name]=str(true-err) if active else ''
        row[name+'_err']=str(err) if active else ''
        row[name+'_in']=int(abs(err)<=3) if active else ''
    row['lo']=true-separate-3 if lost=='none' else ''
    row['hi']=true-separate+2*(r+p+5*m)+3 if lost=='none' else ''
    forecasts.append(row)
for name,rows in [('cases',inputs),('forecast',forecasts)]:
    with open(name+'.csv','w',newline='') as f:
        writer=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
