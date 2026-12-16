import sys
sys.path.insert(0,'../recoil')
import dressed,model,dynamics
from trial import *
# Replace both the constituent and edge calls in this fresh process.
model.pole=dynamics.pole=dressed.dressed
dynamics.width=A('2e-6')
dynamics.bracket=A('2e-9')
row('n,N,k,P,cloud,m,c0,c1,T0,T1,E0,E1,S0,S1,R0,R1,v0,v1,gap,res,speed')
trial(10,26,128,[2,1,3])
