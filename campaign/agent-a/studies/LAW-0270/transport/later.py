from cascade import *
b=Bath()
for mode in ('bare','shifted'):solve(b,'fine1600_'+mode,'fine1600',mode)
