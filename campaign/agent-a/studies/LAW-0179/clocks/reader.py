"""No numerical time, momentum, propagation or separation available here."""
import json,math,sys
for row in json.load(sys.stdin):
    if len(row)==3:
        j,delta,contrast=row
        p=(1+contrast*math.cos(4*math.pi*j/3+delta))/2
        if abs(p-.5)<1e-13:
            p=.5
        print(p)
    else:
        diff,reference=row
        print(16/(1+diff/reference))
