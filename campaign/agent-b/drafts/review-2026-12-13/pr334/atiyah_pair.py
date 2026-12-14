# Agent B: pair every stored Atiyah/bundle correction column (A's response7.log, shared data) with the
# tangent a = e16 + 3 e21 + e24, coefficients in Q(theta) basis (1, th, th^2); compare a.R7 = -162 th^2.
from fractions import Fraction as F
cols={};key=None
for line in open('response7.log'):
    p=line.split()
    if p[0]=='col': key=(p[1],int(p[2])); cols[key]=[[F(0)]*3 for _ in range(26)]; den=int(p[3])
    else: cols[key][int(p[2])]=[F(int(q),12**7*den) for q in p[3:]]
a={16:1,21:3,24:1}
bad=[(k,[sum(a.get(i,0)*c[i][j] for i in range(26)) for j in range(3)]) for k,c in cols.items()]
bad=[(k,v) for k,v in bad if any(v)]
print(len(cols),'columns; columns with a.col != 0:',bad)
