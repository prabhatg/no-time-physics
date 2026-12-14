import sympy as s,csv
U=s.symbols('u:26')
W=sum(s.Rational(c)*s.prod(U[int(i)] for i in r) for *r,c in csv.reader(open('quartic0111.csv')))
point={x:0 for x in U}
point.update({U[3]:s.Rational(1,2),U[5]:s.Rational(1,2),U[7]:2,U[21]:6})
point.update({U[i]:1 for i in [12,16,17,18,19,24]})
assert all(W.diff(x).subs(point)==0 for x in U)
assert s.hessian(W,U).subs(point).rank()==11
F=U[15]*U[24]-2*U[16]*U[23]+U[17]*U[22]+U[21]*U[25]-U[24]*U[25]
assert F.subs(point)==0
M=[s.zeros(14,23) for _ in range(3)]
for r in csv.DictReader(open('couplings.csv')):
    if r['f']=='0111':
        M[int(r['sector'])][int(r['row']),int(r['col'])]+=int(r['entry'])*point[U[int(r['eta'])]]
assert [m.rank() for m in M]==[3,2,2]
print('0111',[(str(x),str(c)) for x,c in point.items() if c])
print('cubic zero, F_s quadratic zero, Hessian rank 11, linear mass ranks 3,2,2')
