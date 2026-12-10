"""Multiplicity-space predictions only. No matrix operators or scored data."""
from fractions import Fraction as F
from math import sqrt
import csv

def row(f,k,r,labels,R):
    vals=[str(float(x)) for x in labels+[1-sum(labels)]]
    yield [f,k,r,*vals,'' if R is None else '%.15g'%R]

with open('forecast.csv','w',newline='') as h:
    w=csv.writer(h,lineterminator='\n')
    w.writerow('truth reach policy I S D abstain survival'.split())
    for a in range(3):
        truth='ISD'[a]
        for q in (F(1,2),F(3,4)):
            t=sqrt(1-4*q/3)
            c=F(1,4)
            m=c/(1-q)
            R=1-F(2,5)*(1-q)*(1-float(c*m)-sqrt((1-c*c)*(1-m*m)))/2
            for flip in (0,1):
                rates=[F(0)]*3
                if a==2:
                    rates[:2]=[4*q/15]*2
                    survival=1-q/20-F(13,300)*(1-t)**2-flip*t/12
                else:
                    rates[a]=F(2,5)*q
                    survival=R
                w.writerows(row(truth,'short',('flip' if flip else 'base')+str(4*q),rates,survival))
        for policy in ['linked','substitute']:
            rates=[F(0)]*3
            rates[a]=F(3,40)
            survival=F(79,80)
            if a==2 and policy=='substitute':
                rates=[F(9,160)]*3
                survival=None
            w.writerows(row(truth,'long',policy,rates,survival))
