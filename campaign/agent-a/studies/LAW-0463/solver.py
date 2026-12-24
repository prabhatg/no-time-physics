"""Exact real coefficient identities after the tensor and face decompositions."""
from z3 import Reals,Solver,sat,unsat
a,b,c,d,e,f,h,l,m,n,p,q,r,s,t,u,v,w,x,y,z=Reals("a b c d e f h l m n p q r s t u v w x y z")
counts=[0,0]
def test(name,C,expect=unsat,show=()):
    S=Solver()
    S.set(timeout=10000)
    S.add(*C)
    result=S.check()
    assert result==expect,(name,result)
    print(name,result,*(str(i)+'='+str(S.model().eval(i)) for i in show))
    counts[int(result==sat)]+=1
match=[b==0,d==h,3*f==3*e,-6*a==3*e+f,-2*e==l-d,e==-1]
for name,claim in zip(['mass','momentum','pressure','shift','stress'],[3*a==2,f==-1,b==0,d==h,l==d+2]):
    test(name,match+[~claim])
test('contact',match+[d==-1],sat,[a,d,l])
test('static_response',match+[2+d==0,d!=-2])
# positive scalar branch, face right hand minus shared face, outgoing face
G=[a-b+b-c==a-c,a==1,b==2,c==3,m>0,t>0,x>0,y>=0,q>0,w>0,m*w==t*q+y]
test('scalar_survives',G+[m==1,t==1,x==1,y==0,q==1],sat,[x,y,w])
test('massive_scalar',G+[m==1,t==1,x==1,y==1,q==1],sat,[x,y,w])
test('screen_trace',G+[x+x==0])
test('tracefree_tensor', [q>0,q*z==0,x+y+z==0,x+y!=0])
test('longitudinal', [q>0,q*z==0,z!=0])
test('plus_cross',[q==1,q*z==0,x+y+z==0,x==2,u==3],sat,[x,y,u])
test('cone_not_selected',[a-b+b-c==a-c,q==1,w==4*q],sat,[q,w])
test('improvement',[x==1,y==1+x*0,z==1+x*4],sat,[y,z])
test('two_tones',[x>0,y*x==1,y*4*x==1])
test('memory_forced_within_mixture',[x>0,a+b*x==1,a+4*b*x==1,b!=0])
test('zero_frequency',[x==0,x*b==1])
test('stationary_drift',[x!=0,u==v+x,u==v])
test('centered_nyquist',[a==b,(a-b)/2==1])
test('no_hidden_recoil',[v>0,w>0,v+w==0])
test('nonzero_spin',[w>0,2/w==1/w])
test('common_unit',[a>0,b>0,a!=b,a==1,b==3,t==a*2,u==b*2,t*b==u*a],sat,[a,b,t,u])
print('excluded',counts[0],'witnesses',counts[1])
