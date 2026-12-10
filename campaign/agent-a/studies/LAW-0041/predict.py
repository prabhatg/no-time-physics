"""Frozen stage-to-hit transfer. Only aggregate readings enter from the apparatus."""
from fractions import Fraction as Q
from math import comb
import csv

P={1:[0,Q(3,8),Q(1,2),Q(9,16),Q(9,16)],2:[1,Q(5,8),Q(5,12),Q(5,16),Q(5,16)]}
def transfer(n,hist):
    assert sum(hist)==1 and min(hist)>=0
    return Q(2*n+1,3**n)*Q(5,16)*sum(p*q for p,q in zip(P[n],hist))/(2*n+1)**2

def from_stage(n,readings,coarse):
    assert sum(readings.values())==1
    if coarse:
        # Triple uniformity fixes every probability from P(1111).
        a=readings.get(2,Q(0))
        weights=[comb(4,i)*(a if i%2==0 else Q(1,8)-a) for i in range(5)]
    else:
        weights=[Q(0)]*5
        for mark,mass in readings.items():
            slots=[i for i in range(5) if abs(mark-(4*10+i*(13-10)))<=1]
            assert len(slots)==1
            weights[slots[0]]+=mass
    return transfer(n,weights)

if __name__=='__main__':
    with open('forecast.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('arm n ideal_from_stage actual_expected independent'.split())
        for arm in ('even','odd','fair','even_slip','odd_slip'):
            a={'even':Q(1,8),'odd':Q(0),'fair':Q(1,16)}[arm.split('_')[0]]
            for n in (1,2):
                h=from_stage(n,{0:Q(1,2)-3*a,1:Q(1,2)+2*a,2:a},True)
                actual=transfer(n,[Q(comb(3,i),8) for i in range(4)]+[0]) if 'slip' in arm else h
                w.writerow([arm,n,h,actual,transfer(n,[Q(comb(4,i),16) for i in range(5)])])
