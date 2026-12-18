from band import A,bounds,H
for r in [2,4,8,16]:
    for i in range(1,12):
        x=A(i)/10;y=x+A('.2')
        print(r,i,(bounds(x,r)[1]+bounds(y,r)[1]-2*(H(y,r)-H(x,r))/(y-x)).str(6))
