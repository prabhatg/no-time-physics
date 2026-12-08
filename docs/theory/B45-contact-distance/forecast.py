import math
from common import read,write
def forecast():
    ref=read('short-reference.csv')[0];hist=read('excursions.csv');out=[]
    for row in read('local-ports.csv'):
        rows=[x for x in hist if x['case']==row['case']]
        N=sum(int(x['frequency']) for x in rows)
        p=sum(int(x['frequency'])*int(x['visited']) for x in rows)/N
        h=sum(int(x['frequency'])*int(x['events']) for x in rows)/N
        y=h/p
        vy=sum(int(x['frequency'])*(int(x['events'])-y*int(x['visited']))**2 for x in rows)/N
        resistance=1/(int(row['home_degree'])*p)
        rse=math.sqrt((1-p)/(p*N))
        if row['case']=='short':base,base_rse=resistance,rse
        ratio=resistance/base
        out.append(dict(case=row['case'],marked=p,home_return=h,commute_pred=y,commute_se=math.sqrt(vy/N)/p,response_ratio=ratio,ratio_se=(ratio*math.hypot(rse,base_rse) if row['case']!='short' else 0.),V_pred=ratio*float(ref['voltage']),var_pred=ratio*float(ref['thermal']),rod_var=float(row['rod'])*float(ref['thermal'])))
    write('predictions.csv',out)
if __name__=='__main__':forecast()
