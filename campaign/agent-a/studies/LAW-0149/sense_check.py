"""Project the 13 B4 columns on the D basis, including the factor two."""
from sympy import Matrix, Rational, zeros, symbols
from pathlib import Path

records = [list(map(int,row.split())) for row in Path("mixed.dat").read_text().splitlines()]
assert records and not any(t in (0,1) and j==1 for t,j,*_ in records)
A=zeros(26,13)
cols=[{0:1},{2:1},{4:1},{6:1},{8:1,10:-1},{9:-1,11:1},{12:1},
      {14:1},{16:1},{7:Rational(5,2),17:1},{18:1},{20:1},{21:3,24:1}]
for j,col in enumerate(cols):
    for i,n in col.items(): A[i,j]=n
v=zeros(26,13)
dirs=[]
for line in Path("sense.log").read_text().splitlines():
    if line.startswith("direction"):
        dirs.append(int(line.split()[1]))
    if line.startswith("trace"):
        n,i,r,q,s=map(int,line.split()[1:])
        assert dirs and n==4 and not q and not s
        j=dirs[-1]
        v[i,j]+=Rational(r,12**4*(2 if j==9 else 1))
assert dirs==list(range(13)) and line=="all directions checked"
G=A.T*v
assert G.todok()=={(9,9):Rational(-2,3)}
print("X1 on H1 and the two-input X1 mixed tensor vanish")
print("B4 projected matrix",G.todok())
