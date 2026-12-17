from fractions import Fraction as Q
from math import prod
nodes=[8**j for j in range(5)]
weights=[4*prod(Q(b,b-a) for b in nodes if a!=b) for a in nodes]
assert sum(weights)==4 and min(weights)>-1
for j in range(1,5):assert sum(x*b**j for x,b in zip(weights,nodes))==0
assert sum(x*b**5 for x,b in zip(weights,nodes))>0
if __name__=='__main__':
 for a,w in zip(nodes,weights):print(a,w)
