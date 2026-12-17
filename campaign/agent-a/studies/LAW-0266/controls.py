from flint import arb as A, ctx
ctx.prec=192
H2=A('1555848.307')**4/(3*A('2.435e18')**2)
f=(A('2.435e18')*A('.938272')).sqrt()
E=A('2992.89111')
R=A('.052662')*f**2*H2/2
def show(name,*vals): print(name,*[A(x).str(9) for x in vals])
def row(name,m,d,p):
    C=d*A(m)**4/(16*A.pi()**2)
    # ΔW at µ=m, 2I, cold p1, allowances and a common positive scalar shift
    if p==0:return show(name,C,0,0,0)
    soft=(E*16*A.pi()**2/(d*m*m)).sqrt()
    # For linear squared masses after cold Taylor subtraction, r(t)<t.
    show(name,C,-3*C/2,(2*p-3)*C,2*p*C,E/(3*C/2),R/(2*p*C),soft,soft**2/(2*m))
print('name C ΔW 2I p1 E/absΔW R/absP softGeV coldSplittingUpperGeV')
row('D1',45000,3,3-2*A('2.0071e-12')*f/45000)
row('Qbare',45000,6,0)
row('D2bare',10000000,3,0)
row('Nbare',10000,A('.5'),0)
for i in [0,1,2]:row('L'+str(i),1100,2,i)
for m in [45000,300000,100000,30000]:
    row('triplet'+str(m),m,3,1)
show('ratio',E/A('.00000321'))
