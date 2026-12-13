import csv,math
import numpy as np
from numpy import pi,sqrt,sin,cos,exp
from math import comb
h=.0001
leg=8.960803557981318
a=4*(1-sqrt(.525))+.006
s=lambda a:sqrt(1-(a-a*a/8)/5)
N=np.array([sqrt(.525)*sqrt(.74/.81),sqrt(.74)])
delta=pi*h/(9.5*N)
angle=lambda x:-7.55*(s(a+x)-s(a))*delta[1]/h
m=np.arange(-64,65)
p=np.array([comb(128,i)/2**128 for i in range(129)])
def table(name,labels):
    f=open(name+'.csv','w',newline='')
    w=csv.writer(f,lineterminator='\n')
    w.writerow(labels.split())
    return f,lambda *x:w.writerow(x)
def data(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
