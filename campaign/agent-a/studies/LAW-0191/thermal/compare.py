import sys,re,math,pathlib
for name in ('box.log','screen.log','slopes.log','cost.log','thermal.csv','slopes.csv'):
    a,b=[re.split('[,\\s]+',(pathlib.Path(folder)/name).read_text()) for folder in ('.',sys.argv[1])]
    assert len(a)==len(b)
    for x,y in zip(a,b):
        if x!=y:
            assert math.isclose(float(x),float(y),rel_tol=1.e-5,abs_tol=1.e-9),(name,x,y)
    print(name,'checked')
