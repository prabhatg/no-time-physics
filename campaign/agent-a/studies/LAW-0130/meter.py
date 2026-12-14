"""Exploratory finite energy comparators and hidden response, exact arithmetic."""
from fractions import Fraction as F
from itertools import product
import csv
from observer import forecast,first
bit=[0,1]
rates={'front':(0,0),'fixed':(F(1,8),F(1,8)),
       'half':(F(1,2),F(1,8)),'full':(1,F(1,4))}
# Answer from order in which two integrated energy thresholds are reached.
with open('meter.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['heavy_width','k','rule','relative_error','port_bias','common','n','win','tie','min_lead','max_lead'])
    count=0
    for W,k,rule,noise,bias,common in product([5,8],[0,1,2],rates,[F(-2,5),0,F(2,5)],['none','fixed','energy'],[0,31]):
        leads=[]
        for left,delayF in product(bit,repeat=2):
            port='A' if left else 'B'
            # direction-indexed exits. dF describes the launched leftgoing pulse.
            pattern=[]
            for Fport in [1,0]:
                big=Fport==left
                width=W if big else 2
                j=F(1) if big else F(1,4)
                detour=delayF if Fport else 1-delayF
                meet=k*(F(5,4)-j)
                q=rates[rule][int(not big)]
                assert 0<=q<=j
                extra=2*int((bias=='fixed' and Fport) or (bias=='energy' and not big))
                arrival=12+detour+meet+common+extra+(noise if big else 0)
                edge=arrival+width*q/j
                assert (edge-arrival)*j/width==q
                pattern.append((edge,'A' if Fport else 'B'))
            a,b=pattern
            lead=(b[0]-a[0])*(2*left-1)
            leads.append(lead)
            if lead:
                latch=None
                for t,p in sorted(pattern):latch=first(latch,p)
                assert (latch==forecast(port))==(lead>0)
            count+=1
        mn=min(leads);mx=max(leads)
        win=sum(x>0 for x in leads);tie=leads.count(0)
        if bias=='none':
            assert mn==F(3*k,4)-1-noise+8*rates[rule][1]-W*rates[rule][0]
            if k==2 and rule in ('front','fixed'):assert win==4
            if k==2 and W==5 and noise==0 and rule=='full':assert win==0
        if k==0 and rule=='fixed' and bias=='energy':assert win==4
        w.writerow([W,k,rule,noise,bias,common,4,win,tie,mn,mx])
print('threshold microcases',count)
# Special width 8 equalizes the initial flux. Check all interaction corners.
for k,left,d in product([0,1,2],bit,bit):
    for a,b in product(bit,repeat=2):
        s=12+d+(8 if left else 2)*a
        r=1-d+(2 if left else 8)*b
        x=(s+k*b*(F(1,4) if left else 1)-r-k*a*(1 if left else F(1,4)))/2
        assert 0<x<12 and 1-k*k*F(1,64)>0
# Cost of testing with one common absolute threshold.
# Support impulse in unfolded guide, binding and rest masses excluded.
for j,width in [(F(1),5),(F(1),8),(F(1,4),2)]:
    q=F(1,8)
    assert q+(j-q)==j
    print('energy',j,'width',width,'threshold',q,'delay',width*q/j,'remaining',j-q)
# A lossless return section controlled by the source can reproduce even full
# arrival times. Remove the second balanced lobe pair at entry, after the write.
with open('intervention.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['cut','heavy_detour','noise','model','strong_exit','light_exit','lead','dump','total'])
    for cut,d,noise in product(bit,bit,[F(-2,5),0,F(2,5)]):
        H=1-F(cut,2);L=F(1,4)
        assert H+L+F(cut,2)==F(5,4)
        for model in ['interaction','programmed','tracking']:
            seen=1 if model=='programmed' else H
            strong=12+d+2*L+1+noise
            light=12+(1-d)+2*seen+1
            diff=light-strong
            assert (diff<0)==bool(cut and d and model!='programmed')
            w.writerow([cut,d,noise,model,strong,light,diff,F(cut,2),H+L+F(cut,2)])
print('local tail intervention, exact 5/4 energy ledger')
