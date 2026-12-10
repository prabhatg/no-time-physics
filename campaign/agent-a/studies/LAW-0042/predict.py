"""Analytic forecasts only. No matrix evaluator, outcome input or fitted parameter."""
from fractions import Fraction as Q
from itertools import product
import csv

faults=['intact','slip','damage']
q=Q(1,4)
held={'none':[1]*3,'W':[1,Q(13,16),Q(13,16)],'V':[Q(13,16),1,Q(13,16)],
      'WV':[Q(13,16),Q(13,16),Q(23,32)],'VW':[Q(13,16),Q(13,16),Q(23,32)],
      'WD':[Q(13,16),Q(13,16),Q(2,3)]}
def write(path,fields,rows):
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)
def predictions():
    for index,d in enumerate(faults):
        p={'W':q*(d!='intact'),'V':q*(d!='slip'),'D':q*(d!='slip')}
        for policy,survival in held.items():
            a=p.get(policy[0],0) if policy!='none' else 0
            b=p[policy[1]] if len(policy)==2 else 0
            joint=a*b
            if policy in ('WV','VW'):
                b=(b+q)/2
                joint=a*q
            yield [d,policy,a,b,joint,survival[index],1]
def ports():
    weights={1:[0,Q(3,8),Q(1,2),Q(9,16),Q(9,16)],2:[1,Q(5,8),Q(5,12),Q(5,16),Q(5,16)]}
    for d,n,i in product(faults,(1,2),range(16)):
        h=i.bit_count()
        a=Q(2*n+1,3**n)*Q(5,16)
        yield [d,n,format(i,'04b'),40+3*h,a,a*weights[n][h]/(2*n+1)**2]
if __name__=='__main__':
    write('forecast.csv','fault policy first second both recovered unwrite',predictions())
    write('ports.csv','fault n mask span arrived hit',ports())
