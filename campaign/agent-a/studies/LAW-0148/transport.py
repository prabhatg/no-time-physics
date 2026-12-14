from data148 import *
r=s.zeros(26,1)
for line in Path("raw.log").read_text().splitlines():
    if line.startswith("trace 6"):
        _,n,k,u,v,w=line.split()
        assert int(v)==int(w)==0
        r[int(k)]=s.Rational(u,12**6)
e=L*r
print("sixth",r.todok(),"delta4",e.todok())
assert J*e==r
Path('transport.txt').write_text(' '.join(str(s.Integer(i*12**4)) for i in e)+'\n')
assert all(s.denom(i*12**4)==1 for i in e)
