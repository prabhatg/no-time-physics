"""Quantifier-free exact checks on stated reductions."""
import z3 as z
a,b,c,d,r,t,x,y,v,w,e,h,m,p,q=z.Reals('a b c d r t x y v w e h m p q')
S,U=z.sat,z.unsat
results=[]
def test(name,expected,*conditions):
    solver=z.Solver()
    solver.set(timeout=12000)
    solver.add(*conditions)
    got=solver.check()
    assert got==expected,(name,got)
    if got==S:
        model=solver.model()
        assert all(z.is_true(model.eval(h,model_completion=True)) for h in conditions)
    print(got,name)
    results.append(got)
# Necessary and sufficient algebraic tests
Q=z.RealVal
test('projection square',U,d>0,(v-2*b*x+d*x*x)*d < v*d-b*b)
test('linear loading invisible',U,(v+2*a*b+a*a*d)*d-(b+a*d)**2!=v*d-b*b)
test('two slopes only',U,d>0,(b+a*d)**2==b*b,a!=0,a*d!=-2*b)
test('signed counts lift degeneracy',U,d>0,a!=0,b+a*d==b)
test('same mechanics opposite density',S,d==8,b<0,a*d==-2*b,b+a*d>0)
test('density null control',S,d>0,b<0,b+a*d==0)
test('passive cure impossible',U,x<0,d>0,x*d>=b*b)
test('uniform passes mobile fails',S,v==Q('.029628'),w==Q('.004295'),x==Q('.016'),x>w,x<v)
test('safe worst lag',U,v<Q('.030'),x>=0,Q('.04')-v+x<=0)
test('first switch brackets',U,x>=Q('.01599054'),x<=Q('.01599056'),y>=Q('.01602334'),y<=Q('.01602336'),z.Or(x>=Q('.016'),y<=Q('.016')))
test('modulus monotone',U,x>=y,a>=0,b-a*(v-x)<b-a*(v-y))
test('single density projection removed',U,x+y==1,b*(x-1)+b*y!=0)
test('finite interval positive kinetic cone',S,d==Q('.125'),h==Q('.5'),w==Q('.5'),c==Q('-.0563'),b==Q('.05'),b*d>c*c,d<h,(w-b)*(h-d)>c*c)
test('static positive bad cone',S,d==Q('.125'),h==Q('.1'),w==Q('.5'),c==Q('-.0563'),b==Q('.05'),b*d>c*c,(w-b)*(h-d)<c*c)
test('work balance',U,m==c*x+d*y,a==b*x+c*y,b*x*x+2*c*x*y+d*y*y!=a*x+m*y)
test('pilot bond charge',U,x>=a,y>=b,a>=0,b>=0,r*((x-a+b)+(y-b+a))!=r*(x+y))
test('freeze mistaken for mobile',U,a>0,v>x,b-a*(v-x)==b)
test('conditional flux',U,w>0,x*w*y!=y*w*x)
test('Poisson sufficient low',U,m>=1,t>=0,t*m<=1,0<x,x<1,y<=m+x,1+t*x-t*y<0)
test('Poisson sufficient high',U,m>=1,t>=0,t*m<=1,0<x,x<1,y>0,t*x*(1+t*x-t*y)>1+t*x)
test('small intensity obstruction',U,m>0,t>0,m*t>1,4*t*x==m*t-1,r>m+1-x,1+t*a-t*(r-1+a)>=0)
test('endpoint admitted',S,m==1,t==1,x>0,x<1,y<1,y>0,1+t*x-t*y>0)
test('PPN disformal-free algebra',U,w>0,a*a*(2*w+3)==1,(1-a*a)*(w+2)!=(w+1)*(1+a*a))
test('GR outside isolated contacts',S,a==0,x==0,y==0)
# Rounded molecular coefficients enclose local.py. Scale d in 1e-7.
outer=[d>=0,a>=Q('.08762682753730'),a<=Q('.08762682753731'),
 b>=Q('55.12005726688'),b<=Q('55.12005726689'),h>0,h*h==Q('7.54'),
 x*(1+64*d*d*Q('1e-14'))==-128*d*d*Q('1e-9'),
 y*(1+b*d*d*Q('1e-14'))==10*a*d*d,
 x>=Q('2.1')-Q('1.96')*Q('2.3'),x<=Q('2.1')+Q('1.96')*Q('2.3'),
 (y+Q('1.5'))**2<=Q('1.96')**2*Q('7.54'),
 (Q('.4')*d-1)**2<=Q('1.96')**2*Q('1.1')**2]
for i,val in enumerate(['0','0.59722447','2.1047856','2.1047857','10']):
    test('local ray '+val,[S,S,S,U,U][i],*outer,d==Q(val))
test('outer local simultaneous bound',U,*outer,d>=Q('2.1047857'))
test('universal BD survives',S,x==Q('.003'),2*x*x<=Q('.00002408')*(1+x*x))
test('universal BD upper',U,x>=Q('.003470'),2*x*x<=Q('.00002408')*(1+x*x))
test('dust abundance unidentifiable',S,m>0,a>0,b>0,m*a==1,m*b==Q('5.4'))
test('one proper rate rival',S,r>0,t>0,x==2*t,y==r/2,x*y==r*t)
test('invisible dwell',S,r>0,t>0,x==t+3,y*x==r*t,y<r)
test('range from unbiased count',U,d>0,p*d==1,p>0,d*p!=1)
test('extra station changes range',S,d==16,x==28,x>d)
test('phase erasure',U,p>=0,p<=1,a*a+b*b==1,(p+(1-p)*a)**2+((1-p)*b)**2>1)
test('unitary transport',U,a*a+b*b==1,(a*x-b*y)**2+(b*x+a*y)**2!=x*x+y*y)
test('same path gauge scalar',U,x*(a*b-b*a)!=0)
test('color interference changes',S,x+y==0,x!=0,p>0,p<1,p*x+y!=0)
print('total',len(results),'unsat',results.count(U),'sat',results.count(S))
