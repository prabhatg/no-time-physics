from fractions import Fraction as Q
import csv
data={}
for file in ['scores.csv','fscores.csv']:
 for r in csv.DictReader(open(file)):
  if r['P']=='2' and r['common']=='1' and int(r['L'])==48*int(r['W']):
   data[int(r['g']),int(r['W'])]=[Q(int(r[t]),10**7) for t in ('Slo','Shi')]
for g in (1,2):
 for widths in [(8,12,16),(12,16)]:
  lo=hi=Q(0)
  for w in widths:
   t=Q(1)
   for v in widths:
    if v!=w:t*=Q(w*w,w*w-v*v)
   a,b=sorted(t*x for x in data[g,w])
   lo+=a;hi+=b
  print(g,widths,lo*10**7//1,-((-hi)*10**7//1))
