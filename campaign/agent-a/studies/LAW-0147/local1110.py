"""Full-gradient local dimension test. Do not impose the closed-set equation."""
import os,subprocess,re,csv
from sympy import symbols,Rational,expand,Matrix,diff
X=symbols("x0:24")
q,r,s,t=X[15],X[16],X[20],X[21]
p,h=X[23],X[22]
u=[X[i] for i in (2,3,4,5,14)]
v=[X[i] for i in (8,9,10,11,19)]
b=[q,r,p]; d=[s,t,h]; U=u+b; V=v+d
W=sum(Rational(c)*X[int(i)]*X[int(j)]*X[int(k)]*X[int(l)]
      for i,j,k,l,c in csv.reader(open('quartic1110.csv')))
def S(expr):return re.sub(r'\*\*(\d+)',r'^(\1)',str(expr))
def zero(a):return {x:0 for x in a}
F=Matrix([[diff(W,x,y)for y in U+V]for x in U+V])
for pivot in [{q:1,r:2,p:1},{q:1,r:2,p:0}]:
 pivot.update({x:j+1 for j,x in enumerate(u)})
 vv=v[:4] if pivot[p] else v
 av=Matrix([[diff(W,x,y).subs(pivot) for y in vv]for x in d])
 nv=sum(av.nullspace(),Matrix.zeros(len(vv),1));point={**pivot,**zero(V),**dict(zip(vv,nv))}
 print(point)
 assert all(g==0 for g in [diff(W,x).subs(point)for x in U+V])
 print(F.subs(point).rank());assert F.subs(point).rank()==7
a=Rational(7,9)
mix={q:1,r:2,p:0,s:1,t:Rational(-1,2),h:0,X[2]:a,X[9]:1/(2*a),X[14]:3,X[19]:4}
mix.update({X[10]:2*mix[X[9]]+1,X[11]:-4-mix[X[9]],X[3]:2*a,X[4]:-3-a,X[5]:Rational(3,4)-2*a,X[8]:-2*mix[X[9]]})
assert all(g==0 for g in [diff(W,x).subs(mix)for x in U+V])
print('mix',F.subs(mix).rank())
for k in F.subs(mix).nullspace():print('ph',k[7],k[15])
fixed=[q,s,r,X[14],X[19]]
vars=[x for x in U+V if x not in fixed]
shift={x:mix[x]+(0 if x in fixed else x) for x in U+V}
body='ring R=0,('+','.join(map(str,vars))+'),ds;\nideal I='+','.join(S(expand(diff(W,x).xreplace(shift)))for x in U+V)+';\nideal G=std(I);print(dim(G));print(vdim(G));print(G);quit;'
pr=subprocess.run([os.environ.get('SINGULAR_BIN','Singular'),'-q'],input=body+'\n',text=True,capture_output=True,check=True)
assert '?' not in pr.stdout,pr.stdout
out=[int(l) for l in pr.stdout.splitlines() if re.fullmatch('-?[0-9]+',l)]
print("mixed local slice dimension and multiplicity",out[:2])
assert out[:2]==[0,3]
