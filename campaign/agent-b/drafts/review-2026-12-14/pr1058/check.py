# Agent B check of LAW-0500 (#1058): campaign differences and closures from the printed ratios
from decimal import Decimal as D, getcontext
getcontext().prec=40
r21={'AlYb':D('2.162887127516663703'),'AlSr':D('2.611701431781463025'),'YbSr':D('1.2075070393433378482')}
r25={'AlYb':D('2.1628871275166636674'),'AlSr':D('2.6117014317814627101'),'YbSr':D('1.2075070393433377230')}
for k in r21: print(f"{k}: 2025/2021 - 1 = {float(r25[k]/r21[k]-1):+.4e}")
for name,r in (('2021',r21),('2025',r25)):
    print(f"{name} closure (Al/Yb)(Yb/Sr)/(Al/Sr) - 1 = {float(r['AlYb']*r['YbSr']/r['AlSr']-1):+.3e}")
from scipy.stats import chi2
print("European network Q = 6.42 on 6 dof: p =",round(chi2.sf(6.42,6),3))
print("Yb/Sr change z =",round(103.68/7.45,2),"; Al/Yb change z =",round(16.46/6.83,2))
