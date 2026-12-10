"""Predictions from conditional first moments in the previous theory. No event generator."""
from csv import DictWriter
from math import sqrt

p=5/16
a=1959/2560+3/128*sqrt(3/5)
b=129/160
r=(a+b)/2
predictions=[]
# Effective weights of common source and common bank. In tag the bank knows origin.
for world,s,d in [('independent',0,0),('source',1,0),('bank',0,1),('mixed',.25,.5),('tag',1,0)]:
    for route in ('straight','crossed'):
        for group in ('source','bank'):
            w=(s+d if route=='straight' else (s if group=='source' else d))
            predictions.append(dict(world=world,route=route,group=group,control=5/8,
                both_control=25/64+w*9/64,both=p*p,left_only=p*(1-p),
                right_only=p*(1-p),neither=(1-p)**2,call=3/40,silent=37/40,
                wrong=0,mean=0,variance=40.5,cov=w*81/400,returned=r,
                both_return=r*r+w*(a-b)**2/4,joint_calls=(3/40)**2,
                both_return_issued=p*p*(r*r+w*(a-b)**2/4)))
with open('forecast.csv','w',newline='') as f:
    w=DictWriter(f,fieldnames=predictions[0],lineterminator='\n')
    w.writeheader()
    w.writerows(predictions)
