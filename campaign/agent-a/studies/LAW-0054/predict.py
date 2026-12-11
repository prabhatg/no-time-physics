from fractions import Fraction
import csv
with open('forecast.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('W dX naive products bright_min_bypass bright_max_bypass extension_min extension_max'.split())
    for i in range(-9,10):
        for x in range(-5,6):
            p=Fraction(2*i-x,3)
            if p.denominator==1 and 0<=p<=6:
                w.writerow([i,x,Fraction(2*i,3),p,0,p,p,2*p])
