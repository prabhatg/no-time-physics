"""Constant-field one-loop threshold. Exact polynomial matching to F^8."""
import sympy as s
from math import factorial
import csv
Q=s.Rational
x,y,S,P,t,k,X,E,B=s.symbols('x y S P t k X E B')
def cut(f,n=8):return s.series(f,t,0,n+1).removeO().expand()
def jet(f):return cut(f.subs({x:t*x,y:t*y}))
# In units 1/(16 pi^2). x=eBs, y=eEs. Complex vector includes constraints.
K=jet(x/s.sinh(x))*jet(y/s.sin(y))
spin=-2*jet(s.cosh(x))*jet(s.cos(y))
vector=2*jet(s.cosh(2*x))+2*jet(s.cos(2*y))-1
kernels={'Dirac':spin,'complex':1,'vector':vector,'hyper':spin+2,
         'W':vector+4*spin+5}
def terms(f,degree=8):
    return sum(v*t**i for (i,),v in s.Poly(f,t).terms() if i<=degree)
assert s.expand(terms(kernels['W']-4*(jet(s.cosh(x))-jet(s.cos(y)))**2))==0
tab={}
with open('coefficients.csv','w') as out:
    wr=csv.writer(out,lineterminator='\n')
    wr.writerow(['multiplet','power_F','S_power','P_power','coefficient_in_Uj'])
    for name,op in kernels.items():
        a=s.Poly(K*op,t)
        for j in [2,3,4]:
            rhs=a.nth(2*j)*factorial(2*j-3)
            c=s.symbols('c0:'+str(j//2+1))
            ansatz=sum(co*S**(j-2*i)*P**(2*i) for i,co in enumerate(c))
            eq=s.Poly(ansatz.subs({S:(y**2-x**2)/2,P:x*y})-rhs,x,y)
            sol=s.solve(eq.coeffs(),c,dict=True)
            assert len(sol)==1 and len(sol[0])==len(c)
            values=tuple(sol[0][co] for co in c)
            tab[name,j]=values
            for i,v in enumerate(values):wr.writerow([name,2*j,j-2*i,2*i,v])
            print(name,2*j,values)
assert tab['hyper',2]==(Q(1,3),)*2 and tab['hyper',3]==(Q(2,5),)*2
assert tab['hyper',4]==(Q(34,21),Q(124,63),Q(22,63))
assert tab['W',2]==(4,4) and tab['W',3]==(0,0) and tab['W',4]==(8,16,8)
for name in ['hyper','W']:
    for j in range(2,5):
        obs=[tab[a,j] for a in ('Dirac','complex','vector')]
        w=(1,2,0) if name=='hyper' else (4,5,1)
        assert tab[name,j]==tuple(sum(a*b for a,b in zip(w,vs)) for vs in zip(*obs))
for r in [Q(1,2),1,2,s.oo]:
    p,q=[a+2*b/r**4 for a,b in zip(tab['Dirac',2],tab['complex',2])]
    assert s.simplify(q-p-Q(2,15)*(1-1/r**4))==0
    print('ms/mf',r,'quartics',p,q,'gap',q-p)

# Exact metric transformation checked against parallel E,B, then expanded by degree.
D=1-2*k*S-k**2*P**2
SG=(S+2*k*P**2-k**2*S*P**2)/D**2
PG=P/D
frame={S:(E**2-B**2)/2,P:E*B}
assert s.factor(SG.subs(frame)-(E**2/(1-k*E**2)**2-B**2/(1+k*B**2)**2)/2)==0
assert s.factor(PG.subs(frame)-E*B/((1-k*E**2)*(1+k*B**2)))==0
a,b,c,d,i,j,l=s.symbols('a b c d i j l')
pars=[a,b,c,d,i,j,l]
mons=[S**2,P**2,S**3,S*P**2,S**4,S**2*P**2,P**4]
F=sum(h*m for h,m in zip(pars,mons))
def pull(m):
    return cut((D*m.subs({S:SG,P:PG},simultaneous=True)).subs({S:S*t,P:P*t}),4).subs(t,1)
FG=sum(h*pull(m) for h,m in zip(pars,mons)).expand()
assert s.expand(FG).coeff(S,3).coeff(P,0)==c+6*k*a
assert s.expand(FG).coeff(S,1).coeff(P,2)==d+4*k*a+2*k*b
print('pullback in S,P',s.collect(FG,pars))
# Squared indices, differentiated exactly at loop weight eps=0.
u,v,h,g=s.symbols('u v h g')
eps=s.symbols('eps')
T=1/k
tree=-s.sqrt(D)/k
def magnetic(expr):return expr.subs({P:0,S:-X/2})
inputs=[magnetic(expr) for expr in (tree,tree.diff(S),tree.diff(S,2),tree.diff(P,2))]
index=[u/(u+X*v),v/(v-X*h),1+X*g/v]
def response(f):
    corrections=[magnetic(expr) for expr in (f,f.diff(S),f.diff(S,2),f.diff(P,2))]
    out=[]
    for idx in index:
        z=idx.subs(dict(zip([u,v,h,g],[q+eps*r for q,r in zip(inputs,corrections)])))
        assert s.simplify(z.subs(eps,0)-1-k*X)==0
        out.append(s.series(s.factor(z.diff(eps).subs(eps,0)),X,0,4).removeO().expand())
    return out
with open('indices.csv','w') as out:
    wr=csv.writer(out,lineterminator='\n')
    wr.writerow('metric mode X X2 X3'.split())
    for label,f in [('g',F),('G',FG)]:
        phi,Y,Z=response(f)
        gap=(Z-Y).expand()
        for name,value in [('normal',phi),('y',Y),('z',Z),('z-y',gap)]:
            wr.writerow([label,name,*[value.coeff(X,o) for o in (1,2,3)]])
        print(label,'index2 gap',s.collect(gap,X))
        assert phi.coeff(X,1)==0 and Y.coeff(X,1)==2*a and Z.coeff(X,1)==2*b
        assert s.simplify(gap.coeff(X,2).subs({b:a,d:c})-2*(c+(-2 if label=='g' else 4)*k*a))==0
# With zero tree nonlinearity, W at F^8 has a nonvanishing gap.
assert gap.coeff(X,3).subs({i:8,j:16,l:8,k:0})!=0
