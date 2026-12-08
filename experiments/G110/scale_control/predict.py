"""Infinite-chain binding energy in units J and local overlap calibration."""
import csv,math,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def load(name):
    with (ROOT.parent/name).open() as f:return list(csv.DictReader(f))
def params():
    pulse=load('G101_calibration.csv')[0]; j=math.atan2(float(pulse['sin']),float(pulse['cos']))
    contacts={}
    for row in load('contact_bench.csv'):
        if row['label'] in ('A','B'):
            contacts[row['label']]=math.atan2(2*float(row['p_y'])-1,2*float(row['p_x'])-1)/float(row['exposure'])/j
    return contacts['A'],contacts['B']
def forecast(out):
    a,b=params()
    norm=lambda u:math.hypot(4,u)
    delta=norm(b)-norm(a)
    gp=lambda x:format(x,'.15g')
    rows=[]
    for mult in [.5,.75,1.,1.25,1.5]: rows.append(('common',mult,a*mult,b*mult))
    for mult in [.75,1.25]:
        av=mult*a; bv=math.sqrt((norm(av)+delta)**2-16);rows.append(('separate',mult,av,bv))
    with (Path(out)/'forecast.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['family','A_multiplier','A_over_J','B_over_J','binding_gap_over_J','A_contact_probability'])
        for name,m,u,v in rows:w.writerow([name,*map(gp,(m,u,v,norm(v)-norm(u),u/norm(u)))])
if __name__=='__main__':forecast(sys.argv[1])
