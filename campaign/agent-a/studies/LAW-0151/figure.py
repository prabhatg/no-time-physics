"""Use the actual replay rows. The two panels use distinct representations."""
import re,ast
from pathlib import Path
def read(name):return Path(name).read_text()
strict=read('strict/results.log')
axes=read('axes/axes.log')
charged=read('charged/run.log')
def counts(m):return tuple(a-b for a,b in zip((6,4,4),m))
p=tuple(map(int,re.findall(r'VERIFIED mode,character,blocks,pairs 1 . .* (\d+)',strict)))
s=tuple(sum(r.startswith('character,row,col,value '+str(i)) and r.endswith(('a13','a16','a17')) for r in strict.splitlines()) for i in [0,2,1])
a,b=map(ast.literal_eval,re.findall(r'pairs (\(.*?\)) conditional',axes))
C=[ast.literal_eval(m) for m in re.findall(r'charged F \((\(.*?\)), True',charged)]
print('<svg xmlns="http://www.w3.org/2000/svg" width="830" height="430" viewBox="0 0 830 430">')
print('<rect width="830" height="430" fill="#f5f7fa"/>')
def txt(x,y,t,size=16):
 print(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" fill="#132e48">{t}</text>')
def row(y,label,arr):
 txt(22,y,label)
 for i,v in enumerate(arr):
  x=295+168*i
  print(f'<rect x="{x}" y="{y-14}" width="{21*v}" height="16" fill="{["#397092","#127967","#ae592d"][i]}"/>')
  txt(x+21*v+5,y,v)
txt(22,32,"Vectorlike pairs left by neutral deformations",22)
for i,n in enumerate(['L','Q','Qc']):txt(295+168*i,62,n)
row(93,'0111 strict, maximal lift',counts(s))
row(125,'1110 axis 22',a)
row(157,'0111 axis 24',b)
row(189,'0111 repaired jet through t³',p)
txt(22,239,'Pairs left by charged deformations',22)
for i,n in enumerate(['Q','Up']):txt(295+168*i,268,n)
for i,label in enumerate(['Rival branch','Main branch','Sharp jet through t²']):
 row(300+i*32,label,[4-v for v in C[i]])
txt(22,406,'Jets show finite orders only. The lower panel omits down pairs. No absolute scale is fixed.',15)
print('</svg>')
