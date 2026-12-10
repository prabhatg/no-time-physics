"""Algebraic forecast from the prior clean G651 and LAW-0044 response terms."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt
import csv
from pathlib import Path
def dump(name,data):
    with open(name+'.csv','w',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader();w.writerows(data)
q=Q(1,4);h=Q(1,2);u=Q(1,3);v=Q(1);z=Q(0)
line=(Q(1,5),Q(1,5),Q(2,3))
cases=[
 ('clean',q,q,h,v,z,(h,h,h),'line'),
 ('biased',q,q,h,v,v,line,'line'),
 ('logical',q,q,h,v,v,line,'code'),
 ('balanced',q,q,h,v,v,(Q(1,5),Q(3,5),Q(2,5)),'line'),
 ('flat_A',u,u,u,v,z,(v,v,v),'line'),
 ('flat_B',q,q,h,v,h,(Q(16,21),)*3,'line'),
 ('unequal',Q(1,8),Q(3,8),h,q,Q(3,4),(Q(1,8),Q(3,4),h),'line'),
 ('linked_D',z,z,v,z,z,(v,v,v),'line')]
plan=[];out=[]
for m,(name,i,s,d,x,y,loss,place) in enumerate(cases):
    plan.append(dict(world=name,I=i,S=s,D=d,x=x,y=y,gI=loss[0],gS=loss[1],gD=loss[2],gate=place))
    orig=d*(1-y);sub=d*y
    r=(1-d)*79/80+orig*(1959/2560+3*sqrt(.6)/128)+sub*(2353/2560+3*sqrt(.6)/128)
    for wire,V in product(('direct','keyed'),(v,h,q,z)):
        a,b,c=(sum(loss)/3,)*3 if wire=='keyed' and place=='line' else loss
        I=a*(12*i+9*sub)/160
        S=b*(12*s+9*sub)/160
        D=c*(12*orig+9*sub)/160
        H=D
        J=c*V*(6*orig+9*sub)/1280+(1-V)*H/4
        F=(a+b)*9*sub/160
        est=var=''
        if V:
            est=c*18*sub/160
            var=((24+6*V)**2*J+(8-6*V)**2*(H-J))/V**2-est**2
        out.append(dict(world=name,wiring=wire,v=V,cal=(1+3*V)/4,I=I,S=S,H=H,J=J,
                   wrong=F,abstain=1-I-S-H,estimated=est,variance=var,
                   recovery='%.15f'%r,issued_wrong=F*5/16))
dump('worlds',plan);dump('forecast',out)
