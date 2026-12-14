"""Analytic registration. Does not import the quantum evaluator."""
import json, cmath, math, random
from itertools import product
def E(a): return cmath.rect(1,a)
w=E(2*math.pi/3)
def expected(z):
    a,b,d,h,l,law,o,i,j,p,chi=z
    t=a+b
    s=math.sqrt(1-d*d)
    cells=[(i,j,1)] if i>=0 else [(1,1,p),(2,2,1-p)]
    A=C=S=R=K=B=J=flag=0j
    sign={'+':1,'-':-1,'G':0,'L':0}[law]*o
    for x,y,v in cells:
        u=E(a)*w**x
        g=E(b)*w**y
        k=d*E(t)*w**(x-y+int(law=='G' and x*y!=0))
        A+=v*h*u
        C+=v*h*g
        S+=v*h*h*u*g
        R+=v*h*h*u*g.conjugate()
        K+=v*k
        B+=v*h*h*u*g*k
        if sign and x==y and x:
            J+=v*s*s*(3-2*x)
        else:flag+=v*s*s
    if i<0:
        v=sign*s*chi*math.sqrt(p*(1-p))
        J+=2*d*v
        B+=v*h*h*E(2*t)*(w-w*w)
    return dict(A=A,C=C,S=S,Dopp=R,K=K,B=B,J=J.real,flag=flag.real,
      divert=(1-h**4)/2,realPort=(1-K.real)/2,imagPort=(1-(l-1)/l*K.imag)/2,
      fidelity=((l-1)/l)**2)
def cases():
    axes=[];other=[]
    for f,law,o in product([(.22,-.39,.6,.8,3),(-.57,.81,12/13,1.,7)],'LG+-',[1,-1]):
        for i,j in product(range(3),repeat=2):
            (axes if i*j==0 else other).append([*f,law,o,i,j,0,0])
        for p,chi in product([.2,.5,.8],[0,-1,1]):
            other.append([*f,law,o,-1,-1,p,chi])
    for law,o,p in product('+-',[1,-1],[.2,.5,.8]):
        other.append([.15,.28,0.,.8,4,law,o,-1,-1,p,1])
    random.Random(8101).shuffle(other)
    return axes+other
if __name__=='__main__':
    print(json.dumps([dict(case=z,predicted=expected(z)) for z in cases()],
                     default=lambda x:[x.real,x.imag],separators=(',',':')))
