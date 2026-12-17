from cascade import *
b=Bath()
for mode in ('bare','shifted'):solve(b,'fine4800_'+mode,'fine4800',mode)
