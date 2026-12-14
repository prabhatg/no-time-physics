import sympy as s
import json,settings as cfg
I=s.I
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
def read(case,g,w):
    geo,j,mode=case
    x,y,k=cfg.phases[j][g-1]
    v=0
    for sign in [-1,1]:
        axes=[X,Y,Z if geo=='space' else X]
        if g==2 and mode=='Disorder':axes[1]=(3*sign*X+4*Y)/5
        U=s.eye(2)
        for c in w:
            h='ABC'.index(c.upper())
            a,d=cfg.angles[j][h]
            G=(a*s.eye(2)-I*s.sqrt(d*d-a*a)*axes[h])/d
            if g==2:
                G=G*G
                if mode=='Opposite':G=G.H
            if c.islower():G=G.H*(-1 if g==2 and mode=='ReverseTag' else 1)
            U=(U*G).expand()
        v+=U.trace()/4
    return [str(s.expand((1+s.re(z*(x+I*y)*v/k))/2)) for z in [1,I,-1,-I]]
if __name__=='__main__':
    print(json.dumps([[{w:read(case,g,w) for w in ['']+sum(cfg.steps[:g*2],[])}
                       for g in (1,2)] for case in cfg.cases]))
