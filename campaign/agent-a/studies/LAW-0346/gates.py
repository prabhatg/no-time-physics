from z3 import *
a,b,c,d,e,f,t,u,v,w,x,y,z,p,q = Reals('a b c d e f t u v w x y z p q')
def check(name,want,*cond):
    s=Solver()
    s.set(timeout=15000)
    s.add(*cond)
    verdict=s.check()
    print(name,verdict)
    assert verdict==want
    if verdict==sat:
        m=s.model()
        assert all(is_true(m.eval(g,model_completion=True)) for g in cond)
        print(m)
# At ticks π/2 and π the 1,3,5 sine lines have folded signs +,-,+ or vanish.
check('two_commensurate_grids',sat,x==0,y==0,z==1,u>0,v>0,w==0,
      x+3*y+5*z==u+3*v+5*w,x-y+z==u-v+w,x+y+z!=u+v+w)
check('irrational_carrier',sat,a==1,2*b*b==1,b>0,c*2==1,a+b>c,b+c>a,c+a>b,
      x==a+b+c,x==(a+b-c)+(a-b+c)+(b+c-a),3*x>x)
check('two_frequencies',unsat,x!=y,a+b==c+d,a*x+b*y==c*x+d*y,a!=c)
check('PSD',unsat,a>=0,b>=0,a*c>=b*b,a>0,c<0)
check('future_flip',unsat,a>0,a<=1,b>=3,u>=0,v>=0,100*(u-v)>=45*b,a-u+v>=0)
check('symmetric_causal',unsat,a==b,b==0,a!=0)
check('incomparable',unsat,a<0,b==0,c==0,a==b+c)
check('tail',unsat,x>=12,105-147*x+48*x*x-4*x**3>=0)
check('small',unsat,x>=0,10*x<=1,105-147*x+48*x*x-4*x**3<=0)
check('calibrated_shift',unsat,a!=b,a+x==b+x)
check('noise_vs_action',sat,a>0,b>0,c>0,u==a,v==-a*b*c,u!=v)
s,n,g=Ints('s n g')
check('no_38',unsat,s-2*n+2*g==0,s+n-4*g==38)
check('939',sat,s==646,n==292,g==0,s-2*n+2*g==62,1+s+n-4*g==939)
check('hidden_species',sat,x>0,6*y==1,x*(1-6*y)==0)
check('gauge',unsat,x>0,2*x==-4*x)
check('ghost_residue',unsat,x>0,y>0,(1-y/(y+1/x))<0)
check('pressure',sat,x==1,y==1,a==1,b==-1,x==y,a!=b)
check('reversible_rival',sat,x==1,y==-1,x*x==y*y,x!=y)
check('inv_gram',unsat,w>0,z>0,x!=y,(w+z)*(w*x*x+z*y*y)==(w*x+z*y)**2)
check('density',unsat,x>0,x<=RealVal('.3'),1200*y==x*x,40000*y>3)
check('clocks',unsat,x>0,x<=RealVal('.3'),x*x+2>RealVal('2.25'))
check('Casimir',unsat,8*x==15,4*x==9)
