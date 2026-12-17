from flint import arb as A, ctx
ctx.prec=128
def tick(v):return int((v*10**9).floor().unique_fmpz())
for f in ('star.log','sea.log'):
    active=False
    for l in open(f):
        row=l.split()
        if row[0]=='config':
            active=row[1:4]==['4','2','128'] and (f=='sea.log' or row[4]=='0')
            if active: shifts={}
        elif active:
            P=int(row[1])
            shifts[P]=A(2*int(row[5])+1,1)/(2*10**9) if f=='sea.log' else A(int(row[3])-int(row[2]),1)/10**9
            if P==3:break
    z=-shifts[2]*A(2).sqrt()/2
    print(f,z)
    for P in (1,3):
        p=A(P)/2
        off=shifts[P]+z*2*p*p/(1+p*p).sqrt()
        gap=A(4+P**2).sqrt()-(P**2+A('.199e1')**2).sqrt()
        x=off/gap
        assert abs(x)<A(1)/100 or abs(x)>A(1)/100
        print(P,x,abs(x)<A(1)/100)
