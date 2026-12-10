"""Prospective probability rules. No state vectors or apparatus imports."""
import csv
from fractions import Fraction as F
from math import sqrt
from itertools import product
zero=F(0)
p=F(3,40)
f=F(9,160)
Q=F(1,4)
def write(path,rows):
    with open(path,'w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerows(rows)

tests=[['truth','link','policy','singlet','I','S','D','W1_I','W1_S','W1_D','survival']]
for t,l,u in product('ISD',['real','spare'],['W','none','before','after']):
    damaged=t=='D'
    lost=damaged and l=='spare'
    w=Q if damaged or l=='spare' else F(1)
    flags=[f]*3 if lost else [p*int(j==t) for j in 'ISD']
    rec=F(79,80) if not lost else '%.15g'%(2353/2560+3/128*sqrt(3/5))
    joint=['']*3
    if u=='W':
        rec=F(13,16) if damaged and not lost else F(1)
        flags=['']*3
    if u=='none':w=''
    if u=='before':
        if damaged:
            joint=[w*z for z in ([f]*3 if lost else [p,zero,zero])]
            flags=[(v+a)/2 for v,a in zip(flags,[p,zero,p])]
            rec=''
        else:
            joint=[w*z for z in flags]
    if u=='after':
        w=''
        if damaged and not lost:rec=''
    tests.append([t,l,u,w,*flags,*joint,rec])
write('forecast.csv',tests)

tr=[['law','x','y','control','D_singlet','naive','actual','after','before','joint_S','issued_wrong']]
for name,x,y in [('clean',zero,zero),('fixed',Q,Q),('damage_only',zero,F(1)),('matched',Q,F(1)),('protected',Q,zero),('crossing',Q,F(2,3))]:
    c=1-3*x/4
    err=9*y/80
    tr.append([name,x,y,c,Q,3*(1-c)/20,err,err,(6+9*y)/160,9*y/640,5*err/16])
write('transfer.csv',tr)

co=[['world','I','S','D','x','y','keep','control','W_pool','I_seen','S_seen','D_seen','abstain','wrong','identified']]
for name,i,s,d,x,y,g in [
    ('clear',F(1,3),F(1,3),F(1,3),Q,zero,F(1)),
    ('masked',Q,Q,2*Q,Q,2*Q,F(16,21)),
    ('flat_clear',F(1,3),F(1,3),F(1,3),F(1),zero,F(1)),
    ('flat_masked',Q,Q,2*Q,F(1),2*Q,F(16,21)),
    ('unequal',F(1,8),F(3,8),F(1,2),Q,F(3,4),F(4,5))]:
    z=d*y
    c=1-3*x/4
    flags=[g*(p*k+f*z) for k in (i,s,d-z)]
    co.append([name,i,s,d,x,y,g,c,(1-d)*c+d/4,*flags,1-sum(flags),g*9*z/80,int(c>Q)])
write('cohorts.csv',co)
